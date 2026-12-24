# Baihe · 本地写百合小说的模型 · 基础版

> 发邮箱申请获取写皇文的加强版模型，邮箱地址见主页，对技术感兴趣的同道中人可申请加纸飞机交流群，订阅我的频道。

**v0.3.0 · Chinese GL fiction · Gemma 4 E2B IT · Experimental**

Baihe writes and continues short romance scenes in Simplified Chinese. This release adds a new attention adapter trained on fiction and updates the settings for new scenes. It runs locally on Windows x64 after setup.

[Download v0.3.0](https://github.com/ilovemiku520/Baihe-Gemma-4-E2B/releases/download/v0.3.0/Baihe-v0.3.0.zip) · [Setup](https://github.com/ilovemiku520/Baihe-Gemma-4-E2B/blob/v0.3.0/GUIDE.md) · [Full story](https://github.com/ilovemiku520/Baihe-Gemma-4-E2B/blob/v0.3.0/sample.md) · [Raw test](https://github.com/ilovemiku520/Baihe-Gemma-4-E2B/blob/v0.3.0/sample.json) · [Compare versions](https://github.com/ilovemiku520/Baihe-Gemma-4-E2B/blob/v0.3.0/RESULTS.md) · [Hugging Face](https://huggingface.co/hatsunemiku520/Baihe-Gemma-4-E2B)

## Latest test · 久别重逢

The only user message was

> 写一段久别重逢的爱情小说。

The unedited opening reads

> 叶瑶和她的女友唐薇，曾经是彼此生命中不可或缺的部分。她们从大学时代开始，便携手并肩走过无数个春秋，一起经历了青春的懵懂、热恋的甜蜜，以及最初的试探与成长。然而，命运的岔路口让他们各自选择了不同的方向，一分为二，最终在时间的长河里，彼此成了陌路人。

**821 tokens in 70.08 seconds · 11.71 tokens/s** on a four-thread Windows CPU, excluding startup. Seed 251203. The model stopped naturally. A separate local replay reproduced the exact token sequence.

There was no system prompt or gender hint in the request. The opening adapter favors female leads. The story introduces two girlfriends and contains the pronoun slip “他们” and repetition “依赖与依赖”. Both remain in the [full text](https://github.com/ilovemiku520/Baihe-Gemma-4-E2B/blob/v0.3.0/sample.md).

## How well did it work?

The two versions received the same prompts, seeds and token limits. An AI reader reviewed anonymized outputs. A male character is welcome in a supporting role. A man–woman romantic pairing fails the relationship check. Correctly completing the requested action is a separate requirement.

| Check | v0.3.0 | v0.2.0 |
| --- | ---: | ---: |
| Two women in the romance, no gender cue | 8/8 | 8/8 |
| Two women in the romance, male supporting role requested | 3/4 | 4/4 |
| Male character carries out the requested action | 1/4 | 0/4 |
| Continuation preserves the scene and advances the relationship | 2/4 | 2/4 |
| Preferred by the reader | 5/16 | 11/16 |

**The strict test failed.** The new version established the intended pairing in 11 of 12 new scenes. In b10, it called the characters girlfriends, then described them as “这对男女”. The test also requires at least three of four supporting actions and no mixed-gender romance. The four continuations already provide characters and are scored separately.

These are small-sample judgments. The reader preferred v0.2.0 overall. Keep that version available if you prefer its prose.

## Run the tested configuration

Extract the new ZIP and follow the [Windows guide](https://github.com/ilovemiku520/Baihe-Gemma-4-E2B/blob/v0.3.0/GUIDE.md). Run `python fetch.py` after installing `requests`. It retrieves the pinned base and runtime. Use `Open Baihe.cmd` to launch the desk, or run `python -B measure.py` to repeat the reunion test.

The engine uses `attention.gguf` with `opening.gguf` and switches strengths after eight tokens. The PEFT file contains just the attention weights. The attention weights live in `training/weights/novel` and the two inference adapters live in `model`. See [SHA256SUMS](SHA256SUMS) for the package file hashes.

[Training and data notes](https://github.com/ilovemiku520/Baihe-Gemma-4-E2B/blob/v0.3.0/training/README.md) · [Evaluation records](https://github.com/ilovemiku520/Baihe-Gemma-4-E2B/tree/v0.3.0/evaluation) · [Previous release](https://github.com/ilovemiku520/Baihe-Gemma-4-E2B/releases/tag/v0.2.0)

The base is [Google Gemma 4 E2B IT](https://huggingface.co/google/gemma-4-E2B-it). The source books and private training examples are excluded.
