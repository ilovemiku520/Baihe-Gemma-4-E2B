# Run Baihe v0.3.0 · 基础版

Use Windows x64 with 64-bit Python 3.11 or newer, including Tk. Extract [Baihe-v0.3.0.zip](https://github.com/ilovemiku520/Baihe-Gemma-4-E2B/releases/download/v0.3.0/Baihe-v0.3.0.zip) into a new writable folder. Open PowerShell there. Keep the older installation separate.

```powershell
python -m pip install requests
python fetch.py
python -B desk.py
```

The first setup downloads [llama.cpp b13656](https://github.com/ggml-org/llama.cpp/releases/tag/b13656) and [Gemma 4 E2B IT Q4_K_M](https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF/tree/0314792d7f1f7e229411f620751375812bb9faf2), verifies the files and creates `model/separate.gguf`. Allow space for both the original and prepared models. The base model and runtime are separate downloads. Later, double-click **Open Baihe.cmd** to write offline.

For a new scene, replace the example with your brief. For a continuation, open or write a scene and enter the direction for the next passage. The desk uses up to the final 1,250 characters for context. Save drafts to a separate folder.

## Repeat the test

Close the desk before testing. From the package folder run

```powershell
python -B measure.py
```

The input and seed are in `reunion.json`. Compare the timestamped `tmp/run-*-reunion.json` with [sample.json](sample.json). Check the single user message, adapter hashes, request settings, token IDs, text and stop reason. Runtime and sampling can vary with the machine. The first request generates the opening. The second continues the same text with reduced adapter strengths.

For an optional tensor audit and desktop smoke test run

```powershell
python -m pip install numpy safetensors
python -B audit_gguf.py
python -B smoke_app.py
```

## Inference profile

`separate.py` exposes a copy of the tied projection so its adjustment can affect the output independently of the input embeddings. Keep both GGUF adapters and the included engine.

| Phase | opening.gguf | attention.gguf |
| --- | ---: | ---: |
| First 8 generated tokens | 0.90 | 0.49 |
| Rest of a new scene | 0.19 | 0.45 |
| Continuation | 0 | 0.45 |

Temperature 0.68, top-p 0.92, top-k 48, repeat penalty 1.075, DRY multiplier 1.10, allowed length 4. See [engine.py](engine.py) for all settings. The PEFT checkpoint contains only the learned attention component. The output adapter and switching logic are essential to this test.
