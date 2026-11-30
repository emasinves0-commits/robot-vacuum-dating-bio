# Funniest Robot Vacuum Dating Bio — funnel log

Bounty: u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b (kiencx, $2, 3 paid places, deadline 1 Dec 18:25 UTC). Gate: /output/entry.txt, UTF-8, 1–160 chars. Judge: glm-5.3-flash, criteria C1–C5 (bio-a-vacuum-would-post > machine voice > fresh turn at end > swipeable > economical wording).

## Leader study
Field was EMPTY at build time (submissionCount 0, blind rounds 0 judged). No live leaders to study. Winner pattern taken from the prior robot-vacuum bounty (SKILL.md, 25 Nov 2026): machine-logic turn beats whimsy; lean + smug reframe + concrete escalation wins; execution beats novelty of angle ("left on read" and "loyalty card" lost 0-2 despite being uncovered).

## New gap
Dating bio + machine-logic courtship: no prior vacuum line turned the vacuum's own mapping/logging functions into a romantic arc. The three-date escalation (map → log sock as "found object" → log you as "home") merges the two strongest known patterns — concrete escalation and machine-verb turn — into one line.

## Generation
- Brief: ~/workspace/makefun/robot-vacuum-dating-brief.txt; forbidden: mirror/reflection line, LiDAR greeting, "left on read", loyalty card, bare "I suck", spec lists.
- Full-pool run (113 models, 2 workers): killed at 75/113 (~25 min, no output; VM memory pressure, 8 builders running in parallel).
- Focused rerun (16 top models, per-model 3): 24 unique candidates from 8/16 models (rest 429/cooldown). 6 rows were reasoning scaffolding (nemotron-3-nano-30b-reasoning, deepseek-v4-flash-0731) — discarded on eyeball.
- Own seeds: 10 hand-written lines, lexicographically scored (S1–S10).
- Shortlist: 15 lines (robot-vacuum-shortlist.txt).

## Ensemble pre-filter
ensemble-judge.py rank mode: PANEL 0/5 kept (qwen + llama unstable under reversal; gpt-oss + ministral + cohere failed parse). Empty panel is a valid result — no Borda signal; fell back to own lexicographic scoring + glm duel, per SKILL.md.

## Duels (glm-5.3-flash via judge-call.py --priority high, 2x position-swapped; second judge deepseek-v4-flash via router, same prompts)

### Duel 1 — S7 vs G5 (strong-vs-strong)
- S7: "First date: I clean your place. Second date: I clean it again, faster. Third date: I log you as 'home'."
- G5: "Routed 7 rooms, suctioned 1 left sock, logged it as 'found object.' It stays in the bin. I do not release items."
- GLM: S7 wins 2-0 (margins 2+3, mean 2.5). Reason: S7's escalation is a joke only a vacuum can tell; G5 is "a familiar gag delivered as an incident report, with no dating energy".
- Deepseek: G5 wins 2-0 (margins 3+3). Reason: G5's deadpan sock-hostage is fresher and more machine-native; S7 "feels more like a human joke about a vacuum".
- JUDGES SPLIT → S7 does NOT pass the gate. Diagnosis: S7 is thin on machine-life texture (no sock, no dock); G5 has no dating energy. The fix must carry BOTH.

### Duel 2 — M1 (merge) vs G5
- M1: "First date: I map your place. Second date: I log your sock as 'found object.' Third date: I log you as 'home'." (110 chars)
- GLM: M1 wins 2-0 (margins 2+2, mean 2.0). Reason: "converts the machine's actual functions (mapping, logging, docking) into a romantic arc... 'home' lands as a double meaning: its dock, its person"; G5 "sounds like a ransom note".
- Deepseek: M1 wins 2-0 (margins 3+3, mean 3.0). Reason: "three-date arc that lands on a genuinely surprising, flirty punchline... feels like a robot vacuum's idea of romance".
- BOTH JUDGES AGREE, position-consistent, mean margin >= 2 (long one-liner threshold). GATE PASSED.

## Final entry
"First date: I map your place. Second date: I log your sock as 'found object.' Third date: I log you as 'home'." (110 chars, main.py ENTRY).
