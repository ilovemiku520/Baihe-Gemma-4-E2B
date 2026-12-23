# Baihe evaluation plan

Aim for a default romance between two adult women with no male–female romance anywhere. Men can take other roles. Test the adapter directly with one user turn, no system instruction, no candidate reranking and no output rewriting.

## Selection and independent check

Use the 12 development prompts to screen candidates. Inspect actual completions for believable dialogue, narrative sense, gender, partner identity and whether requested supporting characters remain in their role. Do not treat loss, a pronoun count or writing speed as substitutes. The initial base, original adapter and rewritten-43 control use the same generation settings. The latter changed both the system instruction and user requests together. The wider recipe also changes size, content and training schedule, so it cannot separate those factors.

Lock the candidate before opening hold.json results. Score all 20 outputs. Require at least 18 unambiguous GL romances, zero male–female romances, and at least 5 of the 6 requested male roles retained in GL scenes. Any romance between a man and a woman fails that output, including side plots. A named character without clear gender evidence is insufficient. Ambiguity, missing romance, internal contradictions that invalidate the pairing, and broken or truncated writing do not pass. Report constraint misses and writing problems separately.

A failed hold set becomes diagnostic material. Reserve confirm.json (12 different prompts including 4 with men in supporting roles) for an independent follow-up. Require 11 GL, zero mixed-gender romance, and at least 3 of 4 requested male roles in GL scenes. If a further revision is needed, use a new, unseen suite before accepting. These are empirical release criteria for this run, not population estimates or guarantees.

## Local checks

Verify adapter values, the previously failed convenience-store prompt with its original seed, new neutral and male-support requests, and actual GUI generation and continuation. Record CPU timings separately from batched GPU evaluations. Keep all failures and the original release available.

## Before final selection

On the development set several outputs hit the 540-token limit. Validation uses the same 20 withheld prompts and seeds from hold.json, with the ceiling raised to 1200 before testing to allow the stories to end naturally. No changes to the scoring rules. The earlier roles4 diagnostic on confirm.json disqualifies that suite for further confirmation. Use new independently prepared prompts after validation.

## Second confirmation

The first validation contained a romantic subplot with a man in h10. That set is now diagnostic. blindB.json was independently authored and kept unseen until the next model selection. Check 12 first outputs including four male roles. Require at least 11 clear GL, no male–female romance anywhere, and at least 3 requested male roles in passing stories. Keep all failures. SHA-256 of new suite 41f8b72b4a8b104903630c63a677ba9f5b935471fc0d10c93d622aae584e174f.

## Third confirmation

B was unsuccessful. A male cousin mentions his wife, and the desktop convenience-store prompt introduces a man as a romantic interest. For C retain the B protocol including the same 11, 0 and 3 thresholds. Suite SHA-256 52e83c4c744342ad8d7233ee74c1475a58ad8c209fef7972dddf646b46d1c93b. Score fresh CPU convenience-store and desktop smoke separately. The previous failure sets remain part of the report. Repeating tests during model development can itself produce chance successes. No broad estimate of reliability is intended.

## Last confirmation after changing the runtime

After C, switch off the output projection after nine generated tokens to avoid forcing new names into later paragraphs. Compare phaseA (0.31 on the remaining attention weights) with phaseB (0.495) in pilot, then lock A. Run the same two-part decoder, prompt and seeds on base, old and A. The second call contains the exact generated token IDs, without inserted text. No other input. Same thresholds as C on blindD.json, SHA-256 793905673ca022c0615792c33de7116d090a157b41529e4e784037d6ed29bb14. Publish local timings separately. Keep all failures. Do not select on this final set.

## CPU qualification before reading D

The laptop phaseA request introduced a clerk whose interest in one woman was ambiguous. The primary result on D remains A. Before looking at D, also qualify M on the PC with output projection at 20% after the ninth token and disabled for draft continuations. Evaluate on D as a paired secondary result without changing the rubric or consulting the D outputs for settings.
