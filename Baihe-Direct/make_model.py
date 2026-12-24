"""Build model/baihe-output.gguf locally with Python and NumPy.

Inputs live beside this script: head.npz and the pinned model/separate.gguf.
If supplied, baihe-output.sha256 must start with the expected SHA-256.
Only the final output.weight tensor and its type field change.
"""
import hashlib
import os
from pathlib import Path
import re
import struct
import tempfile

import numpy as np

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "model" / "separate.gguf"
if not SOURCE.is_file() and (ROOT.parent / "model" / "separate.gguf").is_file():
    SOURCE = ROOT.parent / "model" / "separate.gguf"
TARGET = ROOT / "model" / "baihe-output.gguf"
PATCH = ROOT / "head.npz"
CHECKSUM = ROOT / "baihe-output.sha256"
SOURCE_SHA256 = "a48b4240852cafdc0876246480b0cb1d93bd717d98c674273a3393726534a824"
ROWS, WIDTH = 262144, 1536
QROW = WIDTH // 256 * 144
# Fixed layout of the SHA-256 pinned v0.3.0 GGUF, verified by separate.header.
HEADER_END = 15_819_812
DATA_START = (HEADER_END + 31) // 32 * 32
OUTPUT_START = DATA_START + 3_090_918_496
SOURCE_SIZE = OUTPUT_START + ROWS * QROW
TARGET_SIZE = OUTPUT_START + ROWS * WIDTH * 2
TYPE_POS = HEADER_END - 12


def decode(raw: bytes) -> np.ndarray:
    """Decode whole Q4_K rows exactly as ggml dequantize_row_q4_K (float32)."""
    if len(raw) % QROW:
        raise ValueError("Partial Q4_K row")
    blocks = np.frombuffer(raw, dtype=np.uint8).reshape(-1, 144)
    factors = blocks[:, :4].view("<f2").astype(np.float32)
    # Eight 6-bit scales and eight 6-bit minima share twelve bytes.
    a, b, c = blocks[:, 4:8], blocks[:, 8:12], blocks[:, 12:16]
    scales = np.concatenate((a & 63, (c & 15) | ((a >> 6) << 4)), axis=1)
    mins = np.concatenate((b & 63, (c >> 4) | ((b >> 6) << 4)), axis=1)
    q = blocks[:, 16:].reshape(-1, 4, 32)
    x = np.empty((len(blocks), 8, 32), dtype=np.float32)
    x[:, 0::2] = q & 15
    x[:, 1::2] = q >> 4
    x *= (factors[:, 0:1] * scales)[:, :, None]
    x -= (factors[:, 1:2] * mins)[:, :, None]
    return x.reshape(-1, WIDTH)


def load_rows(path):
    with np.load(path, allow_pickle=False) as z:
        ids, weights = z["ids"], z["weights"]
    if ids.ndim != 1 or ids.dtype != np.dtype("<i8") or not len(ids):
        raise ValueError("Expected a nonempty int64 vector of token ids")
    if np.any((ids < 0) | (ids >= ROWS)) or len(np.unique(ids)) != len(ids):
        raise ValueError("Out-of-range or duplicate token ids")
    if weights.shape != (len(ids), WIDTH) or weights.dtype != np.dtype("<f2"):
        raise ValueError("Expected one float16 row of width 1536 per token id")
    if not np.isfinite(weights).all():
        raise ValueError("Invalid non-finite output weights")
    order = np.argsort(ids)
    return ids[order], weights[order]


def patched_header(header):
    # The last tensor descriptor extends to HEADER_END. Its relative offset stays
    # fixed, since the extra storage comes after all the other tensors.
    desc = struct.pack("<Q13sIQQIQ", 13, b"output.weight", 2, WIDTH, ROWS,
                       12, OUTPUT_START - DATA_START)
    if (len(header) != HEADER_END or header[:8] != b"GGUF\x03\0\0\0"
            or not header.endswith(desc)):
        raise ValueError("Unexpected GGUF header or output.weight descriptor")
    patched = bytearray(header)
    struct.pack_into("<I", patched, TYPE_POS, 1)  # GGML_TYPE_F16
    return patched


def convert_chunk(raw, start, ids, weights):
    rows = decode(raw).astype("<f2")
    lo, hi = np.searchsorted(ids, [start, start + len(rows)])
    rows[ids[lo:hi] - start] = weights[lo:hi]
    return rows.tobytes()


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(8 << 20), b""):
            h.update(block)
    return h.hexdigest()


def expected_hash(path):
    if not path.exists():
        return None
    fields = path.read_text(encoding="utf-8-sig").split()
    if not fields or not re.fullmatch("[a-fA-F0-9]{64}", fields[0]):
        raise ValueError("Invalid SHA-256 file: " + str(path))
    return fields[0].lower()


def build():
    expected = expected_hash(CHECKSUM)
    if TARGET.is_symlink() or (TARGET.exists() and TARGET.samefile(SOURCE)):
        raise ValueError("Output path must be independent of the base")
    if expected and TARGET.is_file() and TARGET.stat().st_size == TARGET_SIZE:
        if digest(TARGET) == expected:
            print("Already verified:", TARGET, expected)
            return expected
    ids, weights = load_rows(PATCH)
    if SOURCE.stat().st_size != SOURCE_SIZE or digest(SOURCE) != SOURCE_SHA256:
        raise ValueError("Expected the original Baihe v0.3.0 model/separate.gguf")
    print("Verified base. Applying", len(ids), "replacement rows.", flush=True)
    tmp = None
    try:
        with SOURCE.open("rb") as reader, tempfile.NamedTemporaryFile(
            dir=TARGET.parent, prefix="baihe-output-", suffix=".partial", delete=False
        ) as writer:
            tmp = Path(writer.name)
            writer.write(patched_header(reader.read(HEADER_END)))
            remaining = OUTPUT_START - HEADER_END
            while remaining:
                block = reader.read(min(remaining, 8 << 20))
                if not block:
                    raise EOFError("Truncated base")
                writer.write(block)
                remaining -= len(block)
            step = 1024
            for start in range(0, ROWS, step):
                count = min(ROWS - start, step)
                raw = reader.read(count * QROW)
                if len(raw) != count * QROW:
                    raise EOFError("Truncated output.weight")
                writer.write(convert_chunk(raw, start, ids, weights))
            if writer.tell() != TARGET_SIZE or reader.read(1):
                raise ValueError("Unexpected tensor end")
        actual = digest(tmp)
        if expected and actual != expected:
            raise ValueError("Final GGUF checksum mismatch: " + actual)
        os.replace(tmp, TARGET)
        tmp = None
        print("Created:", TARGET, actual)
        return actual
    finally:
        if tmp is not None:
            tmp.unlink(missing_ok=True)


if __name__ == "__main__":
    build()
