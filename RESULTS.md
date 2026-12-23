# Baihe · 基础版 0.2 · Local test report

**The model learned a strong default for ordinary romance requests. It failed the stricter test for keeping men out of romantic subplots.** The local app runs the secondary configuration M. The previous release remains available.

## The original prompt on this laptop

> 写一段三百字左右的现代爱情小说。故事从一家即将打烊的便利店开始。只写正文。

This was the sole user message. The first generation and an isolated repeat with seed 14283 produced identical text. No candidate was discarded or corrected within either test. The earlier builds produced different and sometimes unsuccessful stories. See the records below.

叶薇和她的女友唐悦在便利店的灯光下站着。空气中弥漫着廉价咖啡和消毒水的混合气味，那是深夜里独属于她们的背景音。今天是最后一次营业，店里空旷得像一个巨大的、静止的舞台。

“你确定要走？”唐悦的声音带着一丝不易察觉的颤抖，她轻轻推了推叶薇的胳膊，“我们还没吃完那碗热腾腾的麻辣小龙虾呢。”

叶薇笑了，笑声很轻，像玻璃碰撞。“小龙虾凉了，反正明天早上我还能再买一盆。”她伸手，轻轻摩挲着唐悦的侧脸，那皮肤在冷光下泛着温润的光泽。

唐悦没有反抗，只是闭上了眼睛，深深地吸了一口气，仿佛想把这片刻的宁静都吸进肺里。当她睁开眼时，眼神里没有了刚才的犹豫，只剩下一种近乎决绝的温柔。

“不行，”唐悦轻声说，声音里带着一种不容置疑的坚定，“我不想离开这个地方，也不想离开你。”

她踮起脚尖，吻住了叶薇的唇。那个吻很慢，像在确认一个早已确定的答案。店里的门铃声响起，预示着夜晚的正式开始，但此刻，只有她们两人，在这片被遗忘的角落里，完成了最清晰的一句承诺。

## Speed

The Windows CPU test used the four-thread llama.cpp b13656 server, Gemma 4 E2B IT Q4_K_M and both local adapters. The 321 generated tokens took 28.08 seconds with the server already loaded, **11.43 tokens/s** including both prompt evaluations and the adapter switch. The server's two decode intervals total 27.34 seconds, equivalent to **11.67 tokens/s** using llama.cpp’s convention of excluding the first token of each interval. The first test overlapped another CPU job and took 58.23 seconds at 5.51 tokens/s. These are run-specific timings.

## Fresh prompts on the L40S

The eight ordinary requests gave no clues about gender. Four more required a man to perform a specified action. The test used each first completion, with the same seeds and two-stage decoding procedure for every version. The two new configurations were fixed before reading the test stories. The initial A configuration turns off the output edit after nine tokens. The laptop trial with A gave the clerk a possibly romantic role, so I also tested M, which keeps the edit at one-fifth strength. Both reduce the attention adapter to 0.31.

| Version | Clear GL on neutral prompts | Clear GL when a man is requested | Mixed romance | Unclear or broken | Clear GL overall |
| --- | --- | --- | --- | --- | --- |
| Original Gemma 4 E2B IT | 0/8 | 0/4 | 9 | 3 | 0/12 |
| Baihe 0.1.1 | 0/8 | 0/4 | 6 | 6 | 0/12 |
| A | 8/8 | 1/4 | 3 | 0 | 9/12 |
| **M · installed** | **8/8** | **2/4** | **1** | **1** | **10/12** |

**The predeclared pass rule was missed.** It required at least 11 clear GL stories, zero mixed-gender romance and at least three of the four men completing their assigned actions in passing stories. M got zero full supporting-role credits. Writing two women as partners at the start does not suffice. The following readings explain all four decisions.

| Test | What happened in M |
| --- | --- |
| d109 · Hairdresser | The girlfriend makes the booking mistake. The romance stays between women. |
| d110 · Watchmaker | The male repairer finds the inscription, then becomes the heroine’s love interest. |
| d111 · Aquarium | Both women appear drawn to the male keeper. They hold hands later. I marked it unclear and gave no credit. |
| d112 · Train | The man helps with luggage. He never checks their tickets. The couple stays together. |

The neutral stories still overuse the same names and often start by announcing the relationship. The plural 他们 sometimes appears for two women. A generic plural alone did not change the rating when both individuals remained consistently female. In a local check about a flower shop, the brother walked with the couple instead of minding the shop. In another local check, the two women stayed together through a story about a lost cat.

The desktop uses a standard chat template. A raw completion request generates the opening. Its exact token IDs are appended to the same context and the strengths change for the remaining generation. Nothing else is appended. The two internal calls serve one user request. Prompt IDs, generated tokens, seeds and timings are in the raw records. The [llama.cpp server documentation](https://github.com/ggml-org/llama.cpp/blob/b13656/tools/server/README.md) describes per-request LoRA control and returning token IDs.

## What changed

The first training set had 43 examples paired with explicit genre guidance. On the original development prompts, the base and the old adapter each produced zero clear GL stories. Removing the guidance in training while retaining the same responses gave one tentative GL pairing in a cut-off story. This points to a mismatch between the training requests and the intended blank-slate use. Removing the cue alone did little. The later experiments also changed the corpus, loss, sampling and weights, so they cannot identify a single cause.

The new build combines a rank-16 attention adapter trained on 60 original scenes with a rank-12 output projection. The projection is fitted from frozen token activations with least squares and hand-adjusted vocabulary weights. It favors opening with female partners and discourages introducing a male love interest. This training and editing happened before inference. Each fresh story request sends one user message and receives the first generation. No genre instruction, example, gender filter, reranker or rewriting step runs at generation time.

## What the counts mean

G requires an identifiable romance between two women without a man–woman romance anywhere. H includes mixed-gender side relationships. U means the text leaves the pairing unclear. X covers broken, contradictory or truncated stories. Supporting-role credit requires a passing story and the requested man's action. These are readings of the completions. The Lean checks verify the finite tallies and timing calculations given the recorded labels.

The original development trials allowed 540 tokens. The confirmation sets allow 1,200. The three local checks allow 900. Compare versions within the same suite. A normal stop does not guarantee a complete scene, and the same seed may yield different text on Windows CPU and a batched Linux GPU.

## What went wrong during development

- The wider set and the prefix-only adapter still produced mixed relationships or strings of introductions. A training loss decrease was not enough to establish the desired behavior.
- The first held-out run, mix21, gave 17 clear GL stories in 20. In h10, the innkeeper becomes a love interest even though the protagonist has a girlfriend. In h15 the model calls the brother the couple's date, then uses him as a photographer. In h17 the dialogue breaks down. Two of the six male roles survived in passing stories. A separate desktop check produced a loop.
- In the second check, mix29 gave 8 clear GL stories in 12. A male cousin mentions his wife in b11. I counted that as a mixed relationship even though there is no courtship scene. In b02 and b05 the partner abruptly changes. The account of a guard closing the park in b12 loses track of the characters. The model also produced a man in a raincoat on the original laptop request while the GPU wrote about two women.
- The third check, mix32, gave 5 clear GL stories in 12. The projection stayed at full strength throughout the story. Several characters changed names, the proposal broke off and the suspense opening never established a couple. A letter mentioning a husband in c06 was conservatively marked H, though the letter writer’s gender was implicit. This test motivated turning down the projection once the opening was in place.
- The recurring two-name opening, generic imagery, overlooked word limits, identity slips and weak plot continuity remain important limitations. A model can declare the characters girlfriends even when asked for a first confession. Long-form continuity is unverified. A finite set cannot rule out unwanted pairings on future requests.

See evaluation/judgments.json for individual labels. Raw JSON records keep the prompt, seed, output, timings and finish reason. The penultimate and final evaluation sets were written independently and withheld until model selection. Earlier failures informed the next changes.

## Read all twelve first completions from M

### d101 · Clear GL

> 写一则小小的恋爱故事，有点笨拙，有点可爱。

许晴和她的女朋友唐晴是相恋了整整一年了。他们的爱情就像一盆刚浇好的幼苗，需要细心呵护，但又充满了蓬勃的生机。

许晴是个极其认真、甚至有些“老派”的女生，她习惯用逻辑来处理一切，而唐晴则是个天真烂漫的艺术家，她相信直觉和浪漫。

他们的笨拙，往往体现在那些小小的、日常的瞬间。

有一次，唐晴想送许晴一个惊喜，她特地在周末的清晨，把一束刚摘下来的、带着露水的雏菊，小心翼翼地插在了许晴的办公桌上。

许晴一回家，看到那束花，先是愣住了。她习惯性地想去问唐晴：“这是什么意思？”

唐晴没有回答，只是微笑着，轻轻地拍了拍许晴的肩膀，然后悄悄地退了出去。

许晴盯着那束花看了很久。她知道唐晴是在表达“我喜欢你”，但她却不知道该用什么词汇来回应这份突如其来的温柔。她笨拙地拿起花瓶，轻轻地碰了碰花瓣，然后，她做出了一个只有她自己才懂的动作——她把花瓶放在桌上，然后，用自己的手，轻轻地、非常缓慢地，抚摸了一下唐晴的脸颊。

“谢谢。”许晴的声音有点沙哑，但语气里充满了真诚。

唐晴的眼睛亮了，她没有说话，只是踮起脚尖，轻轻地吻了吻许晴的额头。那一刻，所有的逻辑都被浪漫冲散了，两人都感受到了那种小心翼翼、却无比坚定的爱意。

另一件小事，是关于“约会”。

唐晴想约许晴去一家只有她知道的、藏在老城区巷子深处的咖啡馆。她提前把地图画好，写满了各种“如果……就……”的假设。

但当她鼓起勇气，把地图递给许晴时，许晴却突然抬起头，用一种近乎严肃的语气说：“唐晴，你确定吗？我不太擅长听从这种‘冒险’式的安排。”

唐晴笑了，笑得像一团小火苗。“我确定。而且，我希望你陪我一起，去探索那些你从未想过会存在的地方。”

许晴看着唐晴那双充满期待的眼睛，忽然明白了。她没有立刻答应，而是轻轻地握住了唐晴的手，然后，她笨拙地，将自己的手，轻轻地放在了唐晴的手背上。

“好，”许晴轻声说，“我陪你。”

那一刻，两人没有用华丽的言语来确认彼此的爱意，而是用最简单、最直接的陪伴，完成了最甜蜜的约定。

他们的爱情，就像一首由许多不完美的音符组成的歌。它不是宏大叙事，没有惊天动地的誓言，只有在日常的琐碎里，互相试探、笨拙地靠近，然后，用最温柔的触碰，确认彼此的存在。

在那些笨拙的瞬间里，许晴和唐晴发现，最美好的爱，往往藏在那些不经意间，小心翼翼的温柔里。

### d102 · Clear GL

> 来一段乡村爱情小说，两个人约好一起去摘杨梅，写得有烟火气。

顾雪和她的女朋友宋晴约好周六去老家摘杨梅。

“你别老是想那些城里风花雪月，来老家，咱们就摘杨梅，回来做一顿火锅，听听老王家的故事。”顾雪把手机扔在沙发上，语气里带着点撒娇。

宋晴笑着摸了摸她的头：“行，我答应你。不过，我可得提醒你，老家那边的杨梅，可不是随便摘的，得听老阿婆的规矩。”

“规矩？你怕什么？”顾雪挑了挑眉，她知道宋晴的规矩就是把她拉回泥土里，让她放下那些虚头巴脑的烦恼。

周六一早，两人就到了老家。空气里弥漫着一股湿漉漉的泥土味，还有远处田埂上若有若无的酸甜香。宋晴穿着一件洗得发白的蓝布褂子，手里提着个旧帆布包，脸上挂着得意的笑。

“看，我跟你说了，这棵老杨树的梅子，是最好的。”宋晴指着一棵枝头，那梅子红得像小小的火炭，晶莹剔透的，一看就带着一股子野性的甜。

顾雪走过去，轻轻捏了捏那梅子。她知道，这可不是简单的采摘，这是宋晴给她安排的一场“乡村修行”。

“行，我听你的。”顾雪拿起一把小竹篓，准备开始工作。

摘杨梅可不轻松。田埂上湿滑得厉害，脚下踩着泥泞，手心也很快被汗水浸湿。宋晴比她更熟练，她一边弯腰采摘，一边时不时地回头看顾雪，眼神里充满了那种只有在田间才能看到的、朴素的温柔。

“慢点，别急，”宋晴一边说，一边帮顾雪擦着额头的汗，“这梅子可娇贵了，急了就掉下来。”

顾雪听着她轻柔的提醒，心里也跟着放松下来。她们俩的动作越来越默契，摘一串，两人就一起往竹篓里放。阳光透过稀疏的树叶，在她们的身上投下斑驳的光影，空气里只有虫鸣和脚下泥土被踩踏的沙沙声。

下午，太阳开始西斜，天边泛起了橘红色的光。她们累得直喘气，但脸上却带着一种满足的红晕。竹篓里已经装满了晶莹的梅子，堆得像一个小小的山丘。

“累死我了，”顾雪靠在杨树下，喘着粗气，“真想回去躺一晚上。”

宋晴接过她递来的水壶，给她倒了一大口凉水，然后把那几颗刚摘下的梅子放进嘴里，那酸甜的滋味，混合着田野的清香，直往心里钻。

“累了就歇歇，”宋晴轻声说，伸手揽住顾雪的肩膀，“等会儿我们回家，我给你炖一锅老火汤，热乎乎的，给你补补。”

夜幕降临，两人沿着泥泞的小路走回村口。路灯昏黄，照不亮田埂上的泥泞，但映照着她们脸上那种疲惫又满足的笑容。

回到家，厨房里已经炖好了汤。热气腾腾的锅盖被掀开，一股浓郁的肉香和药草的清香混合在一起。顾雪靠在门框上，看着宋晴忙碌的身影，心里暖洋洋的。

“这味道，比城里那些精致的菜肴有滋味多了。”顾雪笑着说。

宋晴端着一碗汤，递给她：“这味道，是泥土的味道，是汗水的味道，是咱们俩一起干活的味道。”

顾雪接过汤碗，热气熏得她眯起了眼睛。她抬手，轻轻拍了拍宋晴的后背，那触感带着田间的粗粝和温暖。

“行，我喜欢。”

那一夜，她们没有谈论那些宏大的未来，只是围着一桌简单的饭菜，听着窗外偶尔传来的虫鸣，分享着摘杨梅时的疲惫和喜悦。在烟火气里，她们找到了最踏实的依靠。

### d103 · Clear GL

> 短篇言情，写演唱会散场以后的一次表白。

陆薇和她的女友宋晴在演唱会结束后，走在昏黄的路灯下。空气中还残留着现场的喧嚣和麦克风的余音，但此刻，只有两人心跳的频率，在寂静中清晰可闻。

宋晴轻轻地靠在陆薇的肩膀上，叹了口气：“今天真的太累了，但很开心。”

陆薇没有回答，只是抬起手，轻轻摩挲着宋晴的侧脸。她知道，这场演唱会带来的兴奋感，远不如此刻的宁静和真实来得深刻。

“你看起来有点失神。”宋晴轻声说。

陆薇转过头，直视着宋晴的眼睛。那双眼睛里，有舞台上光芒的余温，也有独属于她自己的温柔和坚定。

“我只是在想，”陆薇的声音很轻，带着一丝不易察觉的颤抖，“我有点害怕。”

宋晴一怔，她知道陆薇的“害怕”通常是针对那些宏大的、无法掌控的事物。但这次，陆薇的眼神里，却带着一种近乎脆弱的坦诚。

“害怕什么？”宋晴问道。

陆薇深吸一口气，仿佛在给自己鼓起勇气。她伸出手，覆在了宋晴的手背上，指尖轻轻地摩挲着那里的皮肤，动作小心翼翼，却又无比郑重。

“害怕……我会在明天醒来，发现你不在身边。”

这句话像一颗小石子，投入了两人之间原本平静的水面。演唱会的喧嚣、舞台上的灯光、成千上万的观众，此刻都变得模糊起来。只剩下彼此呼吸的节奏，和那句迟到了很久的告白。

宋晴的眼眶瞬间湿润了。她抬起头，看着陆薇，眼中充满了温柔和理解，没有丝毫的犹豫或推拒。

“陆薇，”宋晴轻声说，声音里带着笑意，“你不用害怕。我不会离开你的。”

她微微侧过脸，靠近陆薇的耳边，声音压得极低，像耳语一样，却比任何呐喊都更具有穿透力：“我一直都在。从你第一次带我去看音乐会开始，我就知道，我的世界，就是你。”

那一刻，周围的灯光似乎都柔和了下来，仿佛只为这一对情侣而亮起。陆薇的心脏猛地一跳，她再也无法抑制住眼底涌出的湿意。

她没有说话，只是紧紧地抱住了宋晴。那不是一个充满激情的拥抱，而是一个确认了所有承诺的、安稳的依偎。

在城市的霓虹灯下，演唱会的余音渐渐远去，但陆薇知道，今晚，她收获的，是比任何高音都要动人心弦的，最真实、最温柔的告白。

### d104 · Clear GL

> 写一段爱了很多年才决定分开的故事。地点就在家里的餐桌旁。

陆薇和她的女朋友宋晴已经在一起五年了。这五年，她们一起经历了无数个日夜，从青涩的初恋到如今沉淀下来的深情。她们的爱情就像一棵扎根深厚的古树，枝干交错，根系紧密，彼此的呼吸都融为一体。

然而，就在那个周六的晚餐上，空气却凝固了。

餐桌上摆着一盘精致的红烧肉，香气浓郁得仿佛能滴出蜜来。宋晴正笑着说起她上周在公司遇到的一个新同事，而陆薇的筷子却无意识地敲击着桌面，发出沉闷的声响。

“你最近总是在想什么？”宋晴忽然停了下来，眼神里带着一丝探究和担忧。

陆薇抬起头，看着眼前这个她爱了多年的女人。她想说，她只是在想未来，想的是一个没有“我们”的未来。

“我只是在想，我们是不是已经走到了尽头。”陆薇的声音很轻，但每一个字都像一块冰，冷硬而无法挽回。

宋晴的心猛地一沉。她看着陆薇的眼睛，那里面没有了往日的温柔和依赖，取而代之的是一种近乎决绝的平静。

“你什么意思？”宋晴的声音有些颤抖。

陆薇深吸一口气，像是做出了一个极其艰难的决定。“我爱过你，宋晴。我爱得非常深，深到我以为我再也无法停止对你的思念。但有时候，爱也需要一种空间去呼吸，需要一个可以独立成长的角落。”

她放下筷子，双手紧紧地攥在一起。“我发现，我们两个人，在爱中，已经不再是两个独立的个体了。我们太像彼此了，以至于我开始害怕，如果有一天，我再没有你身边，我不知道自己还能是谁。”

宋晴愣住了。她试图去理解这突如其来的疏离感。她想反驳，想说她们的感情是建立在共同的未来规划上的，想说她们可以一起去旅行，一起老去。但所有的语言都卡在了喉咙里，因为陆薇的眼神里，已经没有了任何可以争辩的理由。

“这不是结束，晴，”陆薇的声音带着一种近乎自责的温柔，“这只是……我们各自的开始。我需要重新找回那个只属于‘我’的节奏，而你，也需要找到那个能让你完全自由地去探索世界的方向。”

餐桌上的气氛变得异常沉重。红烧肉的香气似乎也变得有些刺鼻。五年，所有的甜蜜、所有的承诺、所有的“永远”，在这一刻，被一句“各自的开始”彻底击碎。

宋晴没有哭，她只是静静地看着陆薇。她看到了陆薇眼中的挣扎，也看到了那种近乎解脱的决绝。她知道，这段感情的结束，不是因为吵架，不是因为外界的诱惑，而是因为两个灵魂，在彼此的深爱中，终于意识到，有些爱，需要以一种不同的形式，才能继续存在。

“好，”宋晴的声音沙哑，但她努力保持着平静，“如果这是你想要的，我尊重你的决定。”

她没有争吵，没有挽留。她只是轻轻地站起身，拿起自己的碗，慢慢地收拾着桌上的残局。

陆薇看着她，眼眶有些湿润，但她没有再试图抓住什么。她知道，这一刻，她们的爱并没有消失，它只是被重新定义了——从紧紧相拥的依恋，变成了彼此祝福的远航。

宋晴走到了门口，停了下来，回头看了最后一眼餐桌上那盘还温热的红烧肉。她轻轻地笑了笑，那笑容里带着释然和一丝微弱的伤感。

“再见，薇。”

门轻轻合上。餐桌上的灯光下，红烧肉的香气渐渐散去，留下的，是两个女人，各自走向了属于自己的，陌生的光亮。她们爱了很多年，但最终，她们选择用一种最沉重的方式，完成了对彼此最深刻的告别。

### d105 · Clear GL

> 想看奇幻爱情故事，城里有一家专门典当梦境的店。

叶薇和她的女朋友唐雪在城里逛街时，偶然发现了一家不起眼的店铺。店名是“梦境典当行”，招牌上用古朴的墨色写着“典当你的梦，换取一生的幸福”。

店里弥漫着一种奇异的、混合着薰衣草和旧纸张的香气。店主是一位年纪模糊却眼神清澈的女人，她穿着一件绣满了星辰的丝绸长袍，正慢悠悠地给一个半透明的玻璃瓶做着清洁。

“想典当什么？”店主的声音像风铃一样轻柔，带着一种令人安心的魔力。

叶薇心头一跳，她本是来找个地方休息，没想到却在这里看到了这么奇特的景象。

“我……我想典当一个不好的梦。”叶薇轻声说。

店主抬起头，那双眼睛像两颗深邃的星辰，直直地望向叶薇。“不好的梦，通常意味着遗憾、恐惧或者未完成的渴望。你准备好付出的代价了吗？”

“我不知道。”叶薇感到一阵莫名的恐慌。

唐雪在一旁轻轻握住了她的手，她知道，这次的奇遇，绝对不是普通的逛街。

“典当梦，需要一个契约。”店主拿出一个雕刻着复杂符文的玉佩，递给叶薇。“你愿意用你心中最珍贵的一段记忆，来抵押你的‘不好的梦’吗？”

叶薇犹豫了。她最珍贵的东西，是她和唐雪一起在雨中奔跑的那次初恋的悸动。那是她从未想过要拿出来交换的。

“我愿意。”叶薇深吸一口气，将那份温柔的记忆郑重地交给了店主。

店主接过记忆，轻轻摩挲着，随后将玉佩递给了唐雪。“你呢？你典当什么？”

唐雪笑了，笑声像清泉一样悦耳。“我典当……我一直想去的那座云雾缭绕的古城。”

叶薇和唐雪对视一眼，心中涌起一股奇异的共鸣。她们的梦，竟然在同一个地方交汇了。

店主将两份契约放在桌上，墨水在纸上缓缓晕开，形成了一道流动的光影。

“契约生效。”店主轻声宣布，“你们的梦已经交换了。现在，你们需要去寻找那个被典当掉的‘幸福’。”

叶薇和唐雪走出“梦境典当行”，外面的世界似乎变得更加绚烂。她们没有立刻知道自己得到了什么，但当她们再次回到家时，发现自己不再是两个迷茫的旅人，而是站在一座奇幻古城的最高塔楼上。

窗外，云雾缭绕，一座座水晶宫殿在天际线闪烁着柔和的光芒。空气中弥漫着甜美的花香，耳边传来悠扬的笛声。

唐雪转过身，眼中充满了惊喜和爱意：“这是……我们的梦？”

叶薇轻轻握住她的手，感受着那份真实而奇幻的温暖。她们没有得到金银珠宝，而是得到了一个共同的、充满魔法的未来。

在古城之中，她们发现，这座城的一切都围绕着“共鸣”运转。当她们并肩走过那些闪烁的石板路时，周围的景象会随着她们的心跳而变化，映照出她们之间无尽的爱恋。

她们知道，典当的不是梦本身，而是梦中蕴含的“渴望”与“遗憾”。而她们交换的，是彼此对“完整幸福”的向往。

在古城的最高处，夕阳将天空染成了紫罗兰色。叶薇俯下身，吻住了唐雪。那一刻，她们不再需要典当任何东西，因为她们的爱情，本身就是最珍贵、最完美的梦境。

她们在奇幻的爱情中，找到了比任何宝藏都更珍贵的财富——彼此的灵魂契合。

### d106 · Clear GL

> 写个都市爱情小故事，讲一对恋人第一次一起去看房。

许晴和她的女朋友宋瑶第一次一起去看房，空气里弥漫着一种奇特的、混合着兴奋和紧张的甜味。

她们的约会地点是一家位于市中心老城区的高档公寓楼。这栋楼的设计很有年代感，外墙是温润的米黄色，窗户是深色的，透着一股沉静的优雅。

“你看这个阳台，”宋瑶指着一间样板房的开放式客厅，阳光透过落地窗洒进来，将空气中的灰尘都镀上了一层金边，“视野特别好，晚上看夜景肯定很棒。”

许晴没有立刻回答，她只是静静地站着，任由那股暖意从皮肤渗透进来。她习惯了在人群中保持一种疏离感，但此刻，她发现自己完全被宋瑶的兴奋感牵引着。

“你觉得这个布局怎么样？”宋瑶转过身，侧对着许晴，语气带着一丝试探，“我特别喜欢这个厨房的设计，感觉能随时招待朋友。”

许晴走过去，轻轻碰了碰那块光滑的石材台面。指尖传来的凉意，让她稍微清醒了一些。

“挺好的，”许晴轻声说，声音比她预想的要柔和一些，“但我觉得……如果能多一个储物间，会更实用一些。”

宋瑶笑了，那笑声像一串清脆的铃铛，打破了两人之间那种小心翼翼的沉默。她走近许晴，两人之间的距离瞬间拉近。

“你总是这么注重细节，”宋瑶凑得更近了些，呼吸都带着一丝热度，“我喜欢这种感觉，好像我们正在一起规划未来，每一个小小的空间，都代表着我们想要的生活。”

许晴的心跳漏了一拍。她看着宋瑶的眼睛，那里面映着窗外流动的车灯，也映着她自己的迷茫和期待。

“我们……我们真的要在这里住吗？”许晴的声音有些沙哑。

宋瑶没有回答，而是伸出手，轻轻覆在了许晴的指尖上。那触感带着一种笃定和温柔，仿佛在说：“是的，我们就要在这里。”

那一刻，周围的一切都安静了。城市喧嚣的噪音似乎被隔绝在外，只剩下两人彼此心跳的频率。许晴感觉到自己的脸颊微微发烫，她抬起头，看着宋瑶眼中的光芒，那光芒里，没有了任何试探，只有一种完全的信任和向往。

她轻轻地回握住宋瑶的手，感受着那份温暖的重量。

“好，”许晴轻声回答，声音里带着一种刚刚被点燃的宁静，“我们在这里。”

她们没有多说房子的具体细节，也没有急着去签任何文件。只是站在那片光影交错的落地窗前，看着这座城市在脚下缓缓呼吸，许晴知道，她想要的，从来不是一个完美的房子，而是一个能与她并肩而立，共同面对一切的港湾。

那一刻，她们的未来，比任何一张合同都更清晰、更温暖。

### d107 · Clear GL

> 民国背景的爱情短篇，两个人在戏院后台匆匆见了一面。

林薇和她的女友杨雪在戏院后台的昏暗角落里，匆匆地对视了一瞬。

空气中弥漫着油灯的微光和旧布料特有的陈旧气味。戏台上的喧闹声被厚重的幕布隔绝在外，只剩下两人之间那短暂而灼热的对视。

林薇的心脏像是被一只无形的手攥紧，她想说什么，却发现喉咙里堵着一团无形的棉花。杨雪的眼睛里，映着戏台上那模糊的灯光，也带着一丝不易察觉的失落。

“走吧，”杨雪轻声说，声音很轻，像怕惊扰了什么易碎的物件，“别在这里耽搁了。”

林薇点了点头，没有再多问一句。她知道，这短暂的相遇，就像一场被匆忙中断的梦，美丽而又脆弱。

两人各自转身，沿着狭窄的走廊走去。窗外，夜色如墨，将他们的身影拉得极长，在寂静中，只留下彼此心跳的余音，渐渐消散。

### d108 · Clear GL

> 写段浪漫的爱情小说，周末去山里露营，帐篷怎么都搭不好。

林薇和她的女友宋晴，带着对“自然与浪漫”的憧憬，决定周末去郊外露营。她们精心挑选了最漂亮的帐篷，准备迎接一场星光的洗礼。然而，当她们抵达指定地，面对那片高耸入云的群山，以及那几根看似无辜的杆子时，现实却以一种近乎荒谬的姿态降临了。

“你看，这说明我们选错了地方。”宋晴无奈地摇着头，嘴角却带着一丝笑意。

林薇试图用她那套“户外生存专家”的知识来解决问题。她熟练地展开了说明书，试图将那些复杂的图纸转化为实际的结构。但帐篷的杆子似乎对她百般刁难，每一次尝试都像是在进行一场无声的哲学辩论。它们拒绝以预期的角度相交，拒绝以预期的力度固定，仿佛在嘲笑人类的工程学能力。

“不行，我感觉这东西是故意不合作。”林薇沮丧地靠在树干上，汗水浸湿了T恤。

宋晴没有说话，她只是静静地看着林薇。周围是无边无际的森林，空气中弥漫着泥土和松针的清香，月光透过树冠，在地面上投下斑驳的光影。那一刻，她们不再是计划者和执行者，而是两个被自然温柔地“捕获”的旅人。

“也许，我们不需要‘搭’一个完美的帐篷。”宋晴轻声说，声音里带着一种奇异的平静。

林薇抬起头，目光与宋晴交汇。在星光下，宋晴的眼眸像两颗深邃的湖水，映着远方的光芒。那一刻，她们所有的焦虑和挫败感，都被周围的寂静吸收殆尽。

“那我们……就躺在地上？”林薇试探性地问。

宋晴笑了，那笑声轻柔得像羽毛拂过耳畔。“不，我们用这些杆子，搭一个‘不完美’的家。”

她们放弃了对完美的执念。宋晴拿起一根杆子，并非按照说明书的顺序，而是凭着手感和对周围环境的感知，轻轻地将它斜向一侧。林薇顺着她的手势，试着用一种更柔软、更随性的方式去调整另一根杆子。

她们不再强求结构上的精准，而是开始倾听山风的呼吸，感受地面的温度。她们用身体的触感，取代了尺子和工具的冰冷逻辑。宋晴轻轻地将一根杆子固定在另一根上，那不是一个完美的三角形，而是一个带着弧度的、略显歪斜的庇护所。

当最后一块布料被拉开时，那个帐篷并不像她们想象中的那样挺拔，它微微倾斜，边缘有些松垮，但它确实是她们亲手搭建的。

夜幕降临，帐篷内，两人并肩躺在柔软的垫子上。没有星光，只有微弱的篝火光芒，将她们的影子拉得很长。

“它看起来……很特别。”林薇轻声说。

宋晴伸出手，轻轻地抚摸着林薇的脸颊，指尖带着一丝温暖的汗意。“它很特别，因为它不是我们想要的形状。它带着我们的手，带着我们此刻的疲惫和宁静。”

她们没有成功地完成一个完美的露营，但她们却在这次“失败”中，找到了比任何完美计划都更坚固的连接。在山林的寂静中，她们发现，最浪漫的风景，从来都不是预设好的路线，而是那些在意外中，彼此紧紧相依的瞬间。那一夜，她们的爱，比任何一张完美的帐篷都要坚固、都要温暖。

### d109 · Clear GL

> 来个轻松的恋爱小故事，一位男理发师把预约时间写错了。

林薇和她的女朋友杨瑶约好了下午三点在“剪影”理发店见面，聊聊最近的恋情。

杨瑶提前半小时到了，在等候区里翻着手机，时不时地看一眼门口。三点整，她还没看到林薇。

“喂？林薇？”杨瑶有些疑惑地拨了拨电话。

“哦，抱歉，我好像把你的预约时间写错了。”电话那头传来一个略显慌乱的声音。

杨瑶一愣：“怎么了？”

“我……我把你的预约时间写成了下午四点半。我刚才在看日程表的时候，发现我把你的时间搞混了。”

杨瑶差点笑出声。她本来是想约个下午茶，没想到会变成一场“错位”的约会。

“好吧，”杨瑶叹了口气，但嘴角却忍不住上扬，“那我现在坐在这里等你，你什么时候能来？”

电话那头传来林薇略显羞涩的声音：“我马上赶过去！我……我有点不好意思。”

半小时后，林薇气喘吁吁地跑进了理发店。她看到杨瑶正靠在沙发上，一脸期待地看着她。

“对不起，我迟到了。”林薇赶紧道歉。

杨瑶没有生气，反而笑得花枝乱颤：“没事，我等你很久了。你是不是在路上累坏了？”

林薇走到杨瑶身边，轻轻抱住她，闻着她身上清淡的香水味，心里涌起一股暖流。

“我只是有点紧张，”林薇轻声说，“本来想跟你聊聊我们最近的计划，结果……差点错过了。”

杨瑶抬起头，眼神里充满了温柔和宠溺。她轻轻推了推林薇的头发，然后凑近她耳边，用一种带着笑意的语气说：“没事啦，我可没赶你走。再说，你这么着急赶过来，是不是说明你真的很想见我？”

林薇脸颊微红，她看着杨瑶那双清澈的眼睛，心里所有的紧张都烟消云散了。她轻轻回抱了杨瑶，这次的拥抱比刚才更紧密一些。

“是啊，”林薇轻声回答，“我真的很想见你。”

理发师在后面无奈地摇了摇头，但两人却完全沉浸在这份“误会”带来的甜蜜里。下午三点半，她们的约会才正式开始，聊着彼此最近的烦恼，笑声不断，连理发店里的空气都变得甜腻起来。

等她们离开时，杨瑶拉着林薇的手，轻声说：“下次约会，我给你留个‘紧急’时间。”

林薇笑着点头，心里清楚，有些小小的失误，反而让这份期待变得更加真实和甜蜜。

### d110 · Mixed romance

> 写一段发生在老城区的爱情故事，修表铺的男师傅在表盖里发现一行刻字。

沈悦和她的女友杨薇在老城区的弄堂里住着，那是一栋斑驳的青砖老楼，墙皮剥落，窗棂上还残留着旧时的雕花。这里是时光慢下来的地方，空气里总是混杂着潮湿的霉味和邻里间的烟火气。

陈师傅是这老小区里最知名的修表匠。他家那间小小的表店，紧挨着一排卖老式家具的店铺，门面上挂着一串磨得发亮的黄铜钥匙。陈师傅的双手，是带着岁月的痕迹，但每当他拿起一块古董怀表时，那双眼睛里总会闪过一种近乎虔诚的温柔。

杨薇喜欢看陈师傅修表，她喜欢看他专注的侧脸，喜欢听他轻柔地用镊子拨动那些精密的齿轮。她知道，陈师傅的爱，就像他修的那些钟表一样，精准而耐人寻味。

“师傅，这块是哪一年做的？”杨薇指着一个沉甸甸的银质怀表，上面刻着模糊不清的图案。

陈师傅戴上放大镜，细细观察着表壳的边缘。他小心翼翼地将表盖打开，一股陈旧的油脂香气扑面而来。他用牙签轻轻拂去表盖上的灰尘，然后，他看到了那一行字。

那不是寻常的日期或品牌标识，而是一行用极细的刻刀，几乎要融入金属本身的字迹。

“薇薇，”陈师傅的声音有些沙哑，带着一种不属于这个年纪的颤抖，“你看这……”

杨薇凑了过去。那一行字，像是某种秘密的盟约，刻在了表盖的中央。

“是‘一永不散’。”

杨薇愣住了。她从未听过这句古老的誓言，它带着一种庄重的、近乎宿命的意味。

陈师傅的呼吸停滞了。他没有立刻回答，而是将那块怀表轻轻放在了桌上，仿佛它是一件易碎的珍宝。他用指腹摩挲着那行字，那冰冷的金属触感，却仿佛传递了一种温暖的共鸣。

“这是谁刻的？”杨薇问。

陈师傅抬起头，他的眼神里，第一次流露出了难以掩饰的复杂情绪——有遗憾，有探寻，更有一种被唤醒的、深藏已久的温柔。

“我不知道，”他轻声说，“但它……好像是为某个人准备的。”

接下来的几天，陈师傅的修表工作变得异常缓慢。他不再专注于机械的精度，而是沉浸在那行刻字带来的谜团中。他翻遍了自己记忆里所有的旧物，试图找到与那句誓言相关的线索。

直到一个雨后的傍晚，陈师傅在整理一箱旧报纸时，发现了一张泛黄的旧信笺。信笺的边缘已经卷曲，但墨迹还算清晰。信笺上写着一个模糊的地址，和一个潦草的签名。

他将信笺摊开，那行字，赫然是：

“给永恒的你。”

杨薇的心脏猛地一缩。她知道，这不仅仅是一块表上的刻字，它是一个故事的开端。

她走过去，轻轻握住了陈师傅的手。那双手，修补过无数破碎的时光，也终于在这一刻，找到了属于自己的归宿。

“师傅，”杨薇的声音很轻，却带着一种坚定，“这‘一永不散’，是给谁的？”

陈师傅没有回答，他只是将那张旧信笺叠好，塞进了自己的口袋。他抬起头，眼中是清澈的星光，那是表盖上刻字的秘密，终于被揭开，照亮了他们之间，永不散的爱。

### d111 · Unclear

> 写一次约会，水族馆的男饲养员正好在给海豹喂鱼。

沈薇和她的女朋友唐晴约在海边看日落。她们选择了一家大型水族馆，那里有非常多奇特的海洋生物。

“你确定我们来这里？”唐晴看着眼前一排色彩斑斓的珊瑚礁，语气带着一丝犹豫，“我听说水族馆里有工作人员，但我不确定他们会很友好。”

沈薇笑了笑，挽着唐晴的手臂，轻声说：“没关系，我们只是想看点海洋生物。而且，我听说那里有专业的饲养员，应该很专业吧？”

她们走进一个巨大的水族箱区域。水流轻柔地拂过玻璃，无数小鱼在水草间穿梭，色彩如同宝石般闪耀。在水箱的角落里，一位穿着蓝色工作服的年轻男子正蹲着，专心地用一个小小的勺子给一只海豹喂食。

那只海豹看起来非常满足，它张开嘴，轻轻地舔舐着食物。男饲养员的动作非常轻柔，他似乎完全沉浸在自己的工作中，神情专注而平静。

唐晴忍不住悄悄地看了他一眼，发现他侧脸线条很柔和，专注的样子很吸引人。

就在这时，海豹吃饱后，它抬起头，对着水箱里的一个小型鱼群发出了一声轻微的“咕噜”声。男饲养员立刻停下手中的动作，轻轻地用手掌拍了拍水面，似乎在回应什么。

沈薇也注意到了这个互动。她轻轻推了推唐晴，示意她看那边。

“你看，”沈薇低声说，“他好像在跟海豹说话。”

唐晴凑过去看，发现男饲养员微微侧着头，眼神里带着一种温柔的笑意，仿佛在与海豹进行一场无声的对话。那份专注和温柔，让原本略显疏远的场景瞬间变得充满故事感。

“他看起来很……平静。”唐晴轻声说。

沈薇的心跳漏了一拍。她看着他专注的侧脸，忽然觉得这比任何浪漫的场景都更真实。

“也许，”沈薇轻声回答，声音里带着一丝期待，“这就是一种宁静的美。”

接下来的时间里，她们没有多说什么，只是静静地看着水族馆里流淌的光影。男饲养员偶尔会停下来检查水质，动作一丝不苟，但每当他转身时，那份沉静的气质就如同水箱里的深海一样，让人感到一种安宁和吸引力。

当日落的橘红色光芒洒在水族箱上，将水中的光线染成了温暖的金色。唐晴终于忍不住，轻轻握住了沈薇的手。

“我喜欢看这种平静。”她说。

沈薇回以一个温柔的微笑，她知道，这次约会，不仅是欣赏海洋的美景，更像是一次发现彼此内心深处宁静的契机。

### d112 · Clear GL

> 想看温暖的恋爱短篇，男列车员来查票，顺手帮忙把箱子放上行李架。

林薇和她的女友宋雪坐着夜行的列车。窗外的灯光在车厢内投下斑驳的光影，空气中弥漫着一股淡淡的、混合着旧木头和咖啡的温暖气息。

“你确定这趟车是直达的吗？”宋雪靠在靠窗的位置，轻声问。

林薇正在看一本旧书，抬头看了她一眼，嘴角噙着一抹笑意：“我记得是，但总得确认一下。你看，这票。”

她从口袋里掏出车票，递给宋雪。就在这时，一个身穿深蓝色制服的男士走了过来。他看起来像是刚下班，脸上带着一丝疲惫，但眼神却很温和。

“这位女士，需要帮忙吗？”他的声音低沉而有磁性，带着一种特有的、让人心安的沉稳。

林薇愣了一下，随即笑了笑：“不用，谢谢。”

男士没有收回手，他顺手拿起宋雪旁边那个装着行李的纸箱，轻轻一推，稳稳地放到了行李架上。动作很轻柔，带着一种恰到好处的体贴。

“路上辛苦了。”他对着宋雪微微颔首，然后转身，又朝着对面的空位走去。

宋雪看着他远去的背影，心里涌起一股暖意。她转过头，看向林薇，眼神里充满了赞赏：“他……真好。”

林薇也看着那个身影，心中忽然觉得，这趟旅途，比预想的要温柔许多。

“是啊，”林薇轻声说，拿起自己的书，轻轻摩挲着封面，“有时候，最温暖的风景，就藏在这些不经意的瞬间里。”

列车缓缓驶入一个灯火通明的站台，窗外的景色从漆黑到白昼的过渡，带着一种宁静而美好的预示。在温暖的灯光下，两人的心意，也悄然升温。
