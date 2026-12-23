# Baihe · 百合小说 · 基础版 0.2

**Experimental Windows build for Gemma 4 E2B IT.** Read [the first outputs and failure analysis](RESULTS.md) before relying on it.

This is a local adapter for Simplified Chinese fiction. It aims to make two women the romantic leads by default. Male characters can be friends, relatives, co-workers and bystanders. The evaluation treats a man–woman romantic subplot as a failure too.

## Run on Windows

Replace the sample brief with your own words. Leave the adapter checked for Baihe, or clear it to use strength zero. A blank manuscript sends only your brief. For continuation, the desk appends a request to preserve continuity and the last part of your draft. It sends no system prompt. Drafts stay on this computer.

To use this folder on Windows x64, install Python 3.11 or later with Tk. Run the following from the extracted folder.

```powershell
python -m pip install requests
python fetch.py
python -B desk.py
```

The initial download checks the SHA-256 digests of the [Unsloth base](https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF/tree/0314792d7f1f7e229411f620751375812bb9faf2) and [llama.cpp b13656](https://github.com/ggml-org/llama.cpp/releases/tag/b13656). Allow about 7 GB of free space for setup. `fetch.py` creates `model/separate.gguf` by copying the existing tied embedding tensor under the output name without changing its values. This lets the adapter target only the output projection. Use `desk.py` to load `model/opening.gguf` and `model/attention.gguf` together on `model/separate.gguf`. The first nine tokens use respective strengths 1.0 and 0.495. The remaining tokens use 0.20 and 0.31. Continuations omit the opening edit to reduce changes of name. **The PEFT file alone only contains the attention component.** The ordinary tied base does not expose the additional projection required for this adapter.

## Inspect

- `python -B measure.py selected local.json` replays the local tests in separate fresh servers. Files go to tmp. Existing replays are skipped. For a clean repeat, use a fresh extraction.
- `python -B smoke_app.py` exercises the real desktop interface in a hidden window.
- `python -B audit_gguf.py` requires NumPy and safetensors. It compares the attention GGUF and PEFT tensor values and checks shapes against the installed base.
- The evaluation folder contains the requests, first completions, labels and Lean 4.19.0 checks. Judgments are qualitative and the proofs only cover the arithmetic of recorded observations.
- The training folder contains the projection features, actual training split, settings and scripts. Cloud training and evaluation require a separate Modal account and consume compute. No Modal account is needed for the desk.


## Rebuild and replay

For a numerical replay install NumPy and safetensors, then run `python -B training/rebuild.py`. It reads the saved hidden states, fits the output projection and compares the digest with the actual opening file. The attention adapter is stored separately in training/weights/anchor. The output is saved in training/lab. Changes in linear algebra libraries can alter rounding.

The [Google model](https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37) revision and cloud package versions are pinned in training/cloud.py. Only run the following commands if you want to use your own Modal credits. From the training directory, an equivalent training request with a new output name is

```powershell
python -m modal run role.py --name replay --dataset anchor --epochs 4 --lr 0.00014 --focus 2.5
```

The saved bundle uses the actual original run. Repeat GPU training may differ. In a separate extraction use the replay files in place of weights/anchor to experiment. A different result will trigger the checksum assertion. See [training sources](training/Data.md).

For the cloud evaluation, after the rebuild, from training run

```powershell
python -m modal run mild.py --models phaseM --suite blindD
```

The runner reads `lab/roles31.gguf` and `weights/anchor/baihe.gguf` and writes under scores. Reuse of an existing call or result is intentional. Use an empty scores directory for a new evaluation. The local desktop needs no training packages. The optional evaluation script `python -B evaluation/evidence.py` generates the propositions in evaluation/Evidence.lean. Check them with `lean -s 65536 evaluation/Evidence.lean`.

## Limits

The model works best for a fresh short romance scene. It strongly favors established couples, sometimes overlooks a request for a different kind of opening, and may switch third-person pronouns or forget a secondary character. A preference learned in weights cannot enforce every relationship. Check the draft before using it. 
