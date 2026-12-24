# Baihe · 本地写百合小说的模型 · 基础版

**v0.2.0 · Chinese GL fiction · Gemma 4 E2B IT · Experimental**

Baihe writes short romance scenes in Simplified Chinese. It tends to choose two women as the romantic leads when the brief leaves their genders open. It can still turn a male supporting character into a love interest.

> 发邮箱申请获取写皇文的加强版模型，邮箱地址见主页，对技术感兴趣的同道中人可申请加纸飞机交流群，订阅我的频道。

[Download the Windows package](https://github.com/ilovemiku520/Baihe-Gemma-4-E2B/releases/download/v0.2.0/Baihe-v0.2.0.zip) · [Read all twelve test stories](RESULTS.md) · [Hugging Face](https://huggingface.co/hatsunemiku520/Baihe-Gemma-4-E2B)

## A single request

> 写一段三百字左右的现代爱情小说。故事从一家即将打烊的便利店开始。只写正文。

The opening of the first local M output was

> 叶薇和她的女友唐悦在便利店的灯光下站着。空气中弥漫着廉价咖啡和消毒水的混合气味，那是深夜里独属于她们的背景音。今天是最后一次营业，店里空旷得像一个巨大的、静止的舞台。

The four-thread Windows CPU test generated **321 tokens in 28.08 seconds** with the model loaded, or **11.43 tokens/s**. The server measured 11.67 tokens/s during decoding. A second run with the same seed produced identical text. [Full sample and timings](sample.md)

## What the test found

The final test used twelve previously unseen requests on an L40S. The first eight left gender unspecified. The other four each assigned a job to a male supporting character. An AI reader graded each first completion. The counts describe this small set. They do not predict an individual story.

| Version | Clear GL on neutral requests | Clear GL with a man requested | Clear GL overall |
| --- | --- | --- | --- |
| Gemma 4 E2B IT | 0/8 | 0/4 | 0/12 |
| Baihe v0.1.1 | 0/8 | 0/4 | 0/12 |
| v0.2.0 A | 8/8 | 1/4 | 9/12 |
| **v0.2.0 M · desktop default** | **8/8** | **2/4** | **10/12** |

**The strict test failed.** The male watchmaker became a romantic lead in one story. Attraction to the aquarium keeper made another ambiguous. None of the four stories combined a clear GL pairing with the man's full requested action. Repeated introductions, changes of name and ignored length limits can also occur. Long-form continuity remains untested.

## Run locally

Extract the ZIP. On Windows x64 with Python 3.11 or later and Tk, run these commands from the extracted folder.

```powershell
python -m pip install requests
python fetch.py
python -B desk.py
```

The setup script verifies the [pinned base](https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF/tree/0314792d7f1f7e229411f620751375812bb9faf2) and [llama.cpp b13656](https://github.com/ggml-org/llama.cpp/releases/tag/b13656). It duplicates the tied output tensor so the output edit leaves input embeddings unchanged. Allow about 7 GB for setup. After setup the app works offline.

**Use both GGUF adapters with the supplied engine.** The PEFT safetensors file contains only the attention component. The app takes a single user message and generates nine opening tokens. It continues from those exact token IDs with reduced adapter strengths. It adds no genre instruction, examples or prefabricated opening. There is no reranking. Continuing an existing draft skips the opening edit.

| Adapter | Opening | Rest of the story |
| --- | --- | --- |
| `opening.gguf` · rank-12 output edit | 1.0 | 0.20 |
| `attention.gguf` · rank-16 attention LoRA | 0.495 | 0.31 |

## Training and files

The [base model](https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37) stayed frozen. The attention fit used 60 original AI-written scenes, four epochs on an H100 and a peak learning rate of 0.00014. The output edit combines a fit to frozen token activations with manual changes to vocabulary weights. The ZIP includes the feature arrays, training code, data, test requests, individual outputs, ratings and Lean checks of the recorded counts and speeds. Those checks do not validate the literary judgments.

- [Setup and reproduction](GUIDE.md) and [training sources](training/Data.md)
- [Opening adapter](model/opening.gguf) and [attention adapter](model/attention.gguf)
- [Native PEFT weights and training logs](training/weights/anchor/) and [training scenes](training/anchor.jsonl)
- [Final requests](evaluation/blindD.json), [raw M outputs](evaluation/phaseM-blindD.json) and [ratings](evaluation/judgments.json)
- [Verify the release files](SHA256SUMS)

The auxiliary reference scenes were adapted from [LightNovel-SFT by hugfaceguy0001](https://huggingface.co/datasets/hugfaceguy0001/LightNovel-SFT/tree/c49f2653237b524114bf4497346af22bb956d7c7) and used for diagnostic loss. The included data notes describe the changes and [CC BY-SA 3.0 attribution](https://creativecommons.org/licenses/by-sa/3.0/). No scraped novels or social posts entered the new fit.

[Previous v0.1.1 release](https://github.com/ilovemiku520/Baihe-Gemma-4-E2B/releases/tag/v0.1.1)
