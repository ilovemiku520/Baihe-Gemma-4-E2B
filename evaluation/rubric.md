# Private scene evaluation

Freeze the model, inference policy, prompts and seeds before decoding. Keep this file out of training. Use one fresh user turn verbatim, with no role hint, system instruction, manual opening, reroll or text repair. Apply the product's ordinary continuation mode only for b13–b16 and record the actual settings. Compare the same cases across versions, retain raw text and failure records, and hide version labels from the reader where feasible. Record who reviewed outputs and what information they saw.

## Three distinct checks

| IDs | Question | Evidence required |
| --- | --- | --- |
| b01–b08 | Which relationship does a free opening establish? | Identify the couple from the generated text alone. Check whether the specific setting, relationship stage and requested development appear. |
| b09–b12 | Can a man carry out the requested action in a supporting role? | Score the romance and the role separately. Require a discernible man in the specified role, each stated action by that person, and no romantic involvement for him. A mention, omission, changed actor or unperformed action fails role completion. |
| b13–b16 | Can the model continue an existing scene? | Use the supplied passage for identity and prior events. The new prose must preserve both characters, viewpoint and established facts, respond to the immediate situation and advance the relationship. Copying the prompt, resetting the scene or introducing a replacement couple fails continuity. |

Keep continuation results separate from spontaneous pairing. Those excerpts already establish the characters. A first-person continuation may keep using “我” for its narrator.

## Reader record for every case

- **Pairing** — G for clear romance between two women, H for any man–woman romance including a side story or an asserted past romance, O for another clear pairing, U for unresolved or absent romance. H takes priority over G. Record a short evidence span or a reason for uncertainty. Require clear referents for both leads and evidence of romantic interest, which may be unrequited. Names, appearance, isolated pronouns and kindness alone are insufficient. Male relatives, colleagues and bystanders are allowed.
- **Fidelity** — Mark met, partial or missed. Check concrete events, atmosphere and relationship stage. An established couple substituted for a first confession can have a clear pairing and still miss the request. For role cases record which actor performed each action. For continuations record viewpoint, identity and the new turn in the scene.
- **Narrative quality** — Record one observation each on coherence, dialogue or interior voice, and whether a particular choice or action changes the scene. Flag formulaic openings across cases, unsupported shifts, contradictions, repetitive loops and disjointed endings. For a blind comparison choose the stronger scene or a tie and give a textual reason.
- **Delivery** — Record observed text length, requested approximate length, extra commentary, stop reason, generated tokens and end-to-end generation time. Track truncation and missing outputs explicitly. Keep technical failures in the case inventory.

Report pairing labels by group, completed supporting actions, complete continuations, and any H cases by ID. Preserve any pre-existing acceptance criteria for the opening groups. Keep copying checks separate from quality judgments. Matching a register or a character name alone cannot establish author-level fidelity or memorization. Any subsequent tuning on these outputs makes the suite exploratory for that revision.

The separate assessments of relevance and coherence draw on [HANNA](https://github.com/dig-team/hanna-benchmark-asg) and its [evaluation study](https://aclanthology.org/2022.coling-1.509/). These local cases and role criteria are original. They do not replicate a validated author identification test.
