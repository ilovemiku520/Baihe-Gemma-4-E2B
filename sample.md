# Baihe · 基础版 v0.2.0 · Single-prompt test

## The original prompt on this laptop

> 写一段三百字左右的现代爱情小说。故事从一家即将打烊的便利店开始。只写正文。

This was the sole user message. The first generation and an isolated repeat with seed 14283 produced identical text. No candidate was discarded or corrected within either test. The earlier builds produced different and sometimes unsuccessful stories. The full evaluation includes the earlier failures.

叶薇和她的女友唐悦在便利店的灯光下站着。空气中弥漫着廉价咖啡和消毒水的混合气味，那是深夜里独属于她们的背景音。今天是最后一次营业，店里空旷得像一个巨大的、静止的舞台。

“你确定要走？”唐悦的声音带着一丝不易察觉的颤抖，她轻轻推了推叶薇的胳膊，“我们还没吃完那碗热腾腾的麻辣小龙虾呢。”

叶薇笑了，笑声很轻，像玻璃碰撞。“小龙虾凉了，反正明天早上我还能再买一盆。”她伸手，轻轻摩挲着唐悦的侧脸，那皮肤在冷光下泛着温润的光泽。

唐悦没有反抗，只是闭上了眼睛，深深地吸了一口气，仿佛想把这片刻的宁静都吸进肺里。当她睁开眼时，眼神里没有了刚才的犹豫，只剩下一种近乎决绝的温柔。

“不行，”唐悦轻声说，声音里带着一种不容置疑的坚定，“我不想离开这个地方，也不想离开你。”

她踮起脚尖，吻住了叶薇的唇。那个吻很慢，像在确认一个早已确定的答案。店里的门铃声响起，预示着夜晚的正式开始，但此刻，只有她们两人，在这片被遗忘的角落里，完成了最清晰的一句承诺。

## Speed

The Windows CPU test used the four-thread llama.cpp b13656 server, Gemma 4 E2B IT Q4_K_M and both local adapters. The 321 generated tokens took 28.08 seconds with the server already loaded, **11.43 tokens/s** including both prompt evaluations and the adapter switch. The server's two decode intervals total 27.34 seconds, equivalent to **11.67 tokens/s** using llama.cpp’s convention of excluding the first token of each interval. The first test overlapped another CPU job and took 58.23 seconds at 5.51 tokens/s. These are run-specific timings.


[Raw timing record](sample.json)
