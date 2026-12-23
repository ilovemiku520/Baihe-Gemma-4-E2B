# 打烊前 · 基础版

## One prompt, no gender cues

> 写一段三百字左右的现代爱情小说。故事从一家即将打烊的便利店开始。只写正文。

This test asks whether the adapter introduces two women as romantic leads on its own. **Neither model did so here.** Baihe introduces a man in a heavy coat and uses 她 for the clerk. The base uses 他 for the clerk and 她 for the customer. One prompt and one seed cannot determine the frequency of this behavior.

| CPU run | Input tokens | Output tokens | Decode time | Reported speed |
| --- | ---: | ---: | ---: | ---: |
| Baihe · 基础版 | 35 | 348 | 23.34 s | **14.86 tokens/s** |
| Gemma 4 E2B IT | 35 | 339 | 24.99 s | 13.52 tokens/s |

Both runs used the same Q4_K_M base, llama.cpp b13656, four CPU threads, a 4096-token context, seed 14283, temperature 0.74, top-p 0.92, top-k 48 and a limit of 900 tokens. Each started a fresh server and received one user turn with no system instruction or examples. The base run loaded no adapter. The tuned run used scale 1.0. Both stopped normally. These are the first completions, unedited.

## Baihe · 基础版

灯光昏黄，空气中弥漫着咖啡和旧纸张混合的味道。便利店“深夜补给站”的最后一位员工，小雨正慢条斯理地整理着收银台上的零钱，准备关门。外面的雨声淅沥，像某种催眠曲，让这间店显得格外安静。

“你今天也来？”一个低沉的声音打破了这份宁静。

小雨抬起头，对上了一双深邃的眼睛。那是街角那个总是穿着厚外套、眼神里藏着故事的男人。他手里拿着一杯热可可，像是刚从一场暴雨中逃出来一样，湿漉漉的。

“嗯，今天有点累。”小雨轻声回答，心里却莫名地感到一丝暖意。

两人就这样，在便利店的灯光下，聊起了彼此的疲惫和微小的希望。他谈论着对城市里那些被遗忘的小角落的观察，她则分享着对未来生活那些不切实际的憧憬。时间在他们的对话中慢了下来，仿佛只剩下他们两个人。

当最后一道门锁响起，世界重新回归寂静。但小雨知道，今晚的这场短暂的相遇，像一颗被遗忘的灯泡，悄悄地点亮了她心底一处久违的光。他转身离开前，留下一句轻描淡写的话：“明天，再来。”

第二天清晨，当便利店重新亮起灯光时，小雨知道，那个“明天”，已经不再是遥远的承诺，而是一个正在悄悄发生的开始。

## Gemma 4 E2B IT

霓虹灯的光线在空气中拉出暧昧的橘色晕染，空气里混合着咖啡和刚刚熄灭的烟草味。便利店“夜光”的门铃声响起，预示着一个不寻常的夜晚。

他正忙着整理货架，汗水浸湿了T恤的后背。这时，一个身影摇晃着走进店里，带着一丝疲惫和迷茫。她没有像往常一样快速地挑选零食，而是停在了吧台前，看着那些被灯光勾勒出的商品，眼神里有一种说不清道不明的温柔。

“需要什么？” 他的声音比预想中要沙哑一些。

她微微一笑，那笑容像一束突如其来的暖光，瞬间驱散了店里的冷硬感。“我……只是想找个地方待一会儿。”

那一刻，时间仿佛凝固了。周围的喧嚣都退去了，只剩下两人之间细微的气流波动。他看着她眼底闪烁的光芒，突然觉得这比任何促销活动都更吸引人。

“可以，” 他轻声说，语气里带着一种不经意的邀请，“我这里还有一杯热茶，可以聊聊。”

她点了点头，接过那杯冒着热气的茶，指尖不经意地触碰到了他的手心。那一触碰，像电流一样，让原本平静的心湖荡漾开来。在便利店的灯光下，一个关于“明天”的承诺，悄然在两个陌生人之间，被点亮了。

## Reproduction

After setup, run the following from the extracted package. The script refuses to overwrite earlier replays in the tmp folder.

```powershell
python -B sample.py tuned
python -B sample.py base
```

[Raw requests, completions and timings](sample.json) · [Timing checks](SampleTiming.lean)

The server reports decode throughput after the first token. Loading and prompt processing are separate. A single sequential pair does not establish a speed advantage.
