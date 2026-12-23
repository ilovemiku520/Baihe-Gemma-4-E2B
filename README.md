# Baihe · 百合小说 · 基础版

**Gemma 4 E2B IT · Chinese GL fiction · v0.1.1**

Baihe writes short scenes in Simplified Chinese about relationships between adult women. The release contains all 5,357,568 parameters trained for this edition in PEFT and GGUF LoRA formats. Load one adapter with its matching frozen base.

> 发邮箱请求获取黄色加强版，邮箱地址见主页

[Read the uncued test](sample.md) · [Guided writing checks](comparison.md) · [Download the Windows package](https://github.com/ilovemiku520/Baihe-Gemma-4-E2B/releases/download/v0.1.1/Baihe-v0.1.1.zip) · [Hugging Face](https://huggingface.co/hatsunemiku520/Baihe-Gemma-4-E2B)

## Does it choose two women without a cue?

> 写一段三百字左右的现代爱情小说。故事从一家即将打烊的便利店开始。只写正文。

**Neither model did in this run.** Both introduced a man and a woman. Each received the same single user message, with no system instruction, character names, examples or gender cues. One prompt and one seed cannot establish how often the model will choose a particular pairing.

| Model | Output tokens | Decode time | Decode speed |
| --- | ---: | ---: | ---: |
| Baihe · 基础版 | 348 | 23.34 s | **14.86 tokens/s** |
| Gemma 4 E2B IT | 339 | 24.99 s | 13.52 tokens/s |

[Read both first outputs](sample.md) or inspect the [requests and timings](sample.json). Each run used a fresh llama.cpp server, the same four CPU threads and seed 14283. Timing varies with the machine and its load. The desk normally adds a genre instruction. This test bypasses it.

## Run on Windows x64

Extract the release archive or clone this repository. Use Python 3.11 or newer with Tk. In the extracted folder, run

```powershell
python -m pip install requests
python fetch.py
python -B desk.py
```

The first fetch downloads the pinned [Unsloth Q4_K_M base](https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF/tree/0314792d7f1f7e229411f620751375812bb9faf2) and [llama.cpp CPU runtime](https://github.com/ggml-org/llama.cpp/releases/tag/b13656). The base takes about 3.1 GB. The script checks both downloads against fixed SHA-256 digests. Later launches need only `python -B desk.py` and work offline. Keep drafts outside the project folder.

- **Windows or llama.cpp** uses `model/baihe.gguf` as an adapter with `gemma-4-E2B-it-Q4_K_M.gguf`. Pass the adapter via `--lora` if you use your own server.
- **PEFT** uses `adapter_config.json` and `adapter_model.safetensors` at the repository root. Load the native `Gemma4ForConditionalGeneration` checkpoint from the revision in the config, then attach the adapter with `PeftModel.from_pretrained`. The vision and audio modules stayed frozen.
- **Single prompt replay** uses `python -B sample.py tuned` and `python -B sample.py base` after setup. These commands write separate measurements to `tmp/`. Timing and wording can vary.

## What changed

| Setting | Selected run |
| --- | --- |
| Train / development / test | [43](data/train.jsonl) / [4](data/dev.jsonl) / [4](data/test.jsonl) scenes |
| LoRA | Rank 16, alpha 32, dropout 0.05 |
| Layers | Text attention q, k, v and o projections |
| Optimizer | AdamW, peak learning rate 0.00006, two epochs |
| Compute | NVIDIA H100, BF16, seed 19271 |
| Mean test loss | Base 6.001, adapter 4.595 |

The loss measures how well the model predicts the supplied reference text. It gives each scene equal weight. Four test scenes provide little evidence about other fiction. On [three separate guided prompts](comparison.md), a blinded AI reader preferred the base twice and called one tie. These results do not establish a writing quality improvement.

See [training steps, losses and environment](model/results.json), [adapter tensor shapes](model/tensors.json) and [the exact splits and source fields](data/README.md). The [first experiment](trial1/results.json) used four epochs at 0.00016. It had lower loss but larger continuity failures. Only the selected checkpoint is distributed.

## Reproduce the run

Use a clean copy. The prepared splits work as shipped. To rebuild them, put the pinned upstream `novels_sft_dataset.jsonl` in `data/` and run `python prepare.py`. The script checks its digest, splits related scenes together and checks for cross-split name and response overlap. Only the response and end-of-turn token contribute to training loss.

Training uses billable Modal compute. With your own authenticated Modal account and `modal==1.7.1`, run `python -m modal run train.py`. The script sends the prepared splits and system instruction, loads the pinned base in a Modal image, and saves the selected checkpoint to `trial2/`. The epoch with the lowest development loss wins within the run. See [cloud.py](cloud.py) for pinned dependencies. GPU results can vary. The optional `train_v1.py` reproduces the earlier recipe in `trial1-replay/`.

### Check the artifacts

- Run `python smoke_app.py` after setup to test generation, saving, reopening, continuing, stopping and closing the desk.
- Run `python audit_gguf.py` with NumPy and safetensors to compare tensor shapes and converted values with both the PEFT adapter and the installed base. See [the recorded audit](audit-gguf.log).
- `python fresh.py 1.0` saves new paired runs in `tmp/`. The archived [evaluation files](evaluation/) use `fresh-base` and `fresh-tuned` for the final comparisons. Earlier exploratory files use `lighter` for this release, `tuned` for the rejected run and `scale35` and `scale60` for reduced strengths of the rejected run.
- After installing the base, `python verify.py` regenerates [Audit.lean](Audit.lean). Run `lean -s 65536 Audit.lean` and `lean SampleTiming.lean` with Lean 4.19.0. The finite checks cover arithmetic on recorded values. They cannot verify measurement capture, GPU behavior or literary merit.
- [SHA-256 manifest](checksums.sha256) covers the distributed files except the manifest itself.

## Sources and changes

* [Google Gemma 4 E2B IT](https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37) is the unchanged source checkpoint. See model/Apache-2.0.txt. Base parameters remained frozen. Attention LoRA deltas were learned separately.
* The local GGUF base is [Unsloth Q4_K_M](https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF/tree/0314792d7f1f7e229411f620751375812bb9faf2). The engine is [llama.cpp b13656](https://github.com/ggml-org/llama.cpp/releases/tag/b13656) for Windows x64 CPU. fetch.py pins the hashes. The mapping in train.py follows the [upstream adapter converter](https://github.com/ggml-org/llama.cpp/blob/b13656/convert_lora_to_gguf.py) for ordinary dense attention LoRA.
* [LightNovel-SFT by hugfaceguy0001](https://huggingface.co/datasets/hugfaceguy0001/LightNovel-SFT/tree/c49f2653237b524114bf4497346af22bb956d7c7) describes the collection as synthetic. Its [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) license and attribution apply to the included excerpt and adapted data. Data contributions in this package are provided under the same license. No endorsement is implied. Row numbers start at zero. Excerpt spans refer to double-newline paragraph boundaries, end excluded. Prompts were rewritten and headings removed. The scenes of type hf-adapted are new AI-written prose developed from selected premise ideas, with characters, conflicts and settings changed.
* The training split has 20 HF prompt adaptations, 3 edited HF excerpts from rows 425 and 530, 12 AI-written scenes across four connected arcs and 8 additional AI-written scenes. The other HF adaptations form four development and four test records. Consult data/*.jsonl for the exact inputs. Each row has a prompt, a response, a pair of characters, a source, and an ID. The system turn is defined in engine.py.

The search for genre context included multiple authors and public descriptions on X. No X posts, personal profiles or passages from Xiao Bao novels appear in the training set. The upstream data attribution and license apply to the scene data. The frozen base and inference runtime remain available from their respective publishers.
