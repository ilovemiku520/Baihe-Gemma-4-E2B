# Baihe v0.3.0 · 基础版 · Training record

The attention adapter was fitted on 2,000 examples. Thirteen privately supplied Chinese novels contributed 1,880 examples, including 807 new-scene tasks and 1,073 continuations. Some character names were changed. The rest were 60 earlier AI-written examples and 60 name variants. Development and test references came from two held-out books. The public paired prompts are separate, original evaluation cases.

The private books, derived passages, training rows and held-out reference text are excluded. This release provides model weights, training code, recorded losses, lengths, hyperparameters, evaluation prompts and model responses. The original fit cannot be rebuilt from the public files alone. Model output can contain memorized fragments. Review it before reuse.

## Training run

- Base checkpoint [google/gemma-4-E2B-it](https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37) with `Gemma4ForConditionalGeneration`.
- Modal H100, BF16, LoRA on language-model self-attention Q, K, V and O. Rank 16, alpha 32, dropout 0.05 and 5,357,568 trainable parameters.
- One fixed epoch, 500 optimizer steps, batch size 4, seed 19271, learning rate 0.000115 and prefix weight 1.8. Prompt tokens are masked. Recorded target count 707,732.
- The separately fitted output projection is carried forward from [v0.2.0](https://github.com/ilovemiku520/Baihe-Gemma-4-E2B/tree/v0.2.0). The inference profile changes its strength during generation. The [setup guide](https://github.com/ilovemiku520/Baihe-Gemma-4-E2B/blob/v0.3.0/GUIDE.md) gives the exact settings.

## Using your own material

The [training directory](https://github.com/ilovemiku520/Baihe-Gemma-4-E2B/tree/v0.3.0/training) contains the Modal entry point and pinned environment. Only use text you may process on that service. For a new run, install and authenticate Modal, then supply UTF-8 `mix.jsonl`, `refdev.jsonl` and `reftest.jsonl` in that directory. Each row needs a unique string `id`, a `prompt` and a `response`. Flag truncated openings with `opening` set to true. Keep the entire templated example within 2,048 tokens.

From that directory, `python -m modal run train.py` sends the supplied rows to Modal and starts a billed job. Use a fresh `--name` for a different run. The default output is `weights/replay`. Inference and the desktop tests run locally without Modal.
