"""First-time setup for Windows x64. Run from the extracted Baihe-Direct folder."""
from pathlib import Path
import importlib
import importlib.util
import os
import subprocess
import sys


ROOT = Path(__file__).resolve().parent
DEPS = ROOT / ".setup-packages"
BASE = Path("model") / "separate.gguf"
SERVER = Path("runtime") / "llama-server.exe"


def check_python():
    if sys.version_info < (3, 11) or sys.maxsize <= 2**32:
        raise RuntimeError("请安装 Windows 64 位 Python 3.11 或更新版本。")
    if sys.platform != "win32":
        raise RuntimeError("此安装程序适用于 Windows x64。")
    try:
        import tkinter
        from tkinter import ttk, filedialog, messagebox  # noqa: F401
        window = tkinter.Tk()
        window.withdraw()
        window.destroy()
    except Exception as exc:
        raise RuntimeError("请用 Python 安装程序的 Modify 功能添加 Tcl/Tk 和 IDLE。") from exc


def child_env():
    # Nothing from the writing interface is an input to the downloader.
    return {k: v for k, v in os.environ.items()
            if not k.upper().startswith(("HF_", "HUGGINGFACE_", "MODAL_", "LLAMA_"))}


def ensure_packages(download):
    sys.path.insert(0, str(DEPS))
    requested = {"numpy": "numpy>=1.26,<3"}
    if download:
        requested["requests"] = "requests>=2.32,<3"
    missing = [spec for name, spec in requested.items() if importlib.util.find_spec(name) is None]
    if missing:
        print("需要联网下载以下安装依赖，仅存入本目录。", ", ".join(missing), flush=True)
        if importlib.util.find_spec("pip") is None:
            raise RuntimeError("缺少 pip，请先用 Python 安装程序添加 pip。")
        subprocess.run([sys.executable, "-B", "-m", "pip", "--disable-pip-version-check",
                        "install", "--only-binary=:all:", "--no-input", "--target", str(DEPS),
                        *missing], cwd=ROOT, env=child_env(), check=True)
        importlib.invalidate_caches()
    for name in requested:
        importlib.import_module(name)


def has_local_files(root):
    # A fresh folder may be unpacked inside a complete v0.3.0 installation.
    return all(any((folder / path).is_file() for folder in (root, root.parent))
               for path in (BASE, SERVER))


def main():
    check_python()
    for required in ["make_model.py", "head.npz", "model/baihe-direct.gguf"]:
        if not (ROOT / required).is_file():
            raise FileNotFoundError(f"请先完整解压 Baihe-Direct，缺少 {required}")
    download = not has_local_files(ROOT)
    if download:
        print("即将联网从 Hugging Face 和 GitHub 下载公开基模及 Windows 运行时。"
              "独立安装请预留约 11 GB 空间。", flush=True)
    else:
        print("已找到现有基模与运行时，将直接复用。请预留约 4 GB 空间。", flush=True)
    ensure_packages(download)
    if download:
        env = child_env()
        env["PYTHONPATH"] = str(DEPS)
        subprocess.run([sys.executable, "-B", "-X", "utf8", str(ROOT / "fetch.py")],
                       cwd=ROOT, env=env, check=True)
        if not has_local_files(ROOT):
            raise RuntimeError("未找到安装完成的基模或运行时，请检查下载。")
    # Only this local step reads the replacement rows. It performs no downloads.
    import make_model
    print("正在本机校验并生成专用模型，请保持窗口打开。", flush=True)
    make_model.build()
    print("安装完成。请双击「启动写作.bat」开始离线写作。")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print("安装未完成。", exc, file=sys.stderr)
        raise SystemExit(1)
