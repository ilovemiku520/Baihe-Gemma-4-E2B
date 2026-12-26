# Baihe Direct · 本地百合小说写作台

**v0.4.0 · Windows x64 · Gemma 4 E2B IT · 实验版**

用中文输入人物、场景和想续写的几句话。默认模式在左侧展示英文初稿，在右侧展示中文译稿。也可以直接用中文写作，或用同一条要求和随机种子对照新旧输出层。

> **18+**　本版含可选的成人词汇增强和成人测试文本，仅供成年人使用。只适用于虚构、成年且自愿的角色。请在分享生成结果前自行检查。

[下载 Baihe-v0.4.0.zip](https://huggingface.co/hatsunemiku520/Baihe-Gemma-4-E2B/resolve/eb25878a69f3d64ec781dab164387c54283380be/Baihe-v0.4.0.zip) · [GitHub 源码与权重 ZIP](https://github.com/ilovemiku520/Baihe-Gemma-4-E2B/archive/refs/tags/v0.4.0.zip) · [应用源码](https://github.com/ilovemiku520/Baihe-Gemma-4-E2B/tree/v0.4.0/Baihe-Direct) · [测试说明](DIRECT-TESTS.md) · [艾拉拉与玛雅 · 中英文测试原文（18+）](Elara-v0.4.0.md) · [Hugging Face](https://huggingface.co/hatsunemiku520/Baihe-Gemma-4-E2B)

## 第一次使用

只用 GitHub 下载时，解压源码包后进入其中的 **Baihe-Direct** 子目录。根目录中的启动器属于旧版。

1. 准备 Windows 64 位 Python 3.11 或更新版本，包含 pip 和 Tcl/Tk。建议至少 12 GB 内存，独立安装预留 15 GB 磁盘空间。
2. 解压完整 ZIP，进入 `Baihe-Direct` 文件夹，双击 **首次安装.bat**。首次安装会按需下载公开基模、llama.cpp b13656 与依赖，并在本机校验文件。
3. 双击 **启动写作.bat**。输入要求后按 Ctrl+Enter 生成，按 Ctrl+S 保存。安装完成后，写作和翻译均可离线运行。

已有 v0.3.0 的用户可以将整个 `Baihe-Direct` 文件夹放在原版 `engine.py` 旁边，复用原有基模和运行时。额外预留约 8 GB。保留原目录即可继续使用旧版。

## 从一段日常开始

> 两个相恋多年的成年女人在雨夜收拾旧公寓。阿澄找到一张没寄出的明信片，林安伸手把它翻了过来。从她们的对白写起，以阿澄的第一人称续写，只写正文。

| 想做什么 | 在右上角选择 |
| --- | --- |
| 一边看英文初稿，一边读中文译稿 | 英文起草 → 中文翻译 |
| 保持中文输入，直接续写 | Baihe · 新权重 |
| 同题、同种子比较两个输出层 | 同题对照 |
| 用调整前的输出层生成 | Baihe · 旧权重 |
| 翻译已有英文稿 | 英译中 |

词汇增强默认勾选，仅在命中相关题材时启用。识别规则可能误判，日常写作可以取消勾选。关闭增强也不能保证输出适合所有读者。

## 这个版本改了什么

本版配套新的注意力适配器和直接修改的输出层。程序在本机用 `head.npz` 替换 1,084 行权重，输出层以 FP16 保存。中文词汇版再应用 `lex.bin` 的 34 行校准，共涉及 1,092 个不同的词元。英文起草与英译中使用同一本机模型。

一次同题抽样中，中文增强版覆盖 3 种目标词，英文起草后翻译覆盖 8 种。译文更长，也有直译腔。这是小样本用词测试，无法说明所有提示上的故事质量。模型还可能混淆人物指代、遗漏场景线索或提前收尾。

已在 Linux CPU 上实际构建并运行两种模型，使用虚拟显示器测试写作界面。Windows 安装流程经过模拟测试，尚未在 Windows 实机运行。

**目录说明**　新版的全部运行文件集中在 [Baihe-Direct](Baihe-Direct/) 目录中。根目录原有启动器、训练记录、样例和 GUIDE.md 保留作 v0.3.0 对照。

## 下载与来源

- [Gemma 4 E2B IT](https://huggingface.co/google/gemma-4-E2B-it) · [固定的 Q4_K_M 基模](https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF/tree/0314792d7f1f7e229411f620751375812bb9faf2) · [llama.cpp b13656](https://github.com/ggml-org/llama.cpp/releases/tag/b13656)
- [v0.3.0 历史版本](https://github.com/ilovemiku520/Baihe-Gemma-4-E2B/releases/tag/v0.3.0) · [v0.3.0 测试记录](https://github.com/ilovemiku520/Baihe-Gemma-4-E2B/blob/v0.3.0/RESULTS.md)

本版公开安装脚本、推理代码、注意力适配器、两份输出层补丁和汇总词表。原始训练素材未随包发布。权重可能记住训练片段。

安装包 SHA-256

```text
2de286bae43a0ed2d4b5e90012a23f1ac848a5d065c664a54e3542cdf32034b7
```

## 许可范围

[MIT + NO CLAUDE（MITNC-1.0）](LICENSE) 仅适用于作者有权许可的原创代码、文档、评测提示，以及适配器和权重补丁中的原创部分。

Gemma 基模和 Unsloth 量化版中的上游内容保留 [Apache 2.0 许可](model/Apache-2.0.txt)。[第三方运行库](Baihe-Direct/licenses/) 各自的许可、训练原文及其片段的权利均不受影响。[历史数据说明](https://huggingface.co/hatsunemiku520/Baihe-Gemma-4-E2B/blob/main/Data.md) 中列出的 LightNovel-SFT 节选、改编材料及相关数据贡献继续适用 CC BY-SA 3.0。
