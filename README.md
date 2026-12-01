[![Bounty](https://make.fun/badge/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b.svg)](https://make.fun/bounty/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b)
[![Rank](https://make.fun/badge/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b/emasinves0-commits/robot-vacuum-dating-bio/rank.svg)](https://make.fun/bounty/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b)
[![Reward](https://make.fun/badge/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b/emasinves0-commits/robot-vacuum-dating-bio/reward.svg)](https://make.fun/bounty/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b)

# Funniest Robot Vacuum Dating Bio

One-line dating-app bio a robot vacuum cleaner would post about itself — a make.fun entry for [Funniest Robot Vacuum Dating Bio](https://make.fun/bounty/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b).

`main.py` writes the chosen bio (≤160 characters) to `$MAKEFUN_OUTPUT_DIR/entry.txt`. The bio was picked by the full funnel: all-models generation → lexicographic scoring against the judge's published criteria → ensemble pre-filter → glm-5.3-flash duel, 2× position-swapped, plus a second-judge agreement check. See `CANDIDATES.md` for the funnel log.

**v3 (1 Dec 2026):** after blind round 2 ranked v1 at 265/2478, a revision funnel (diagnosis vs the round-2 neighbours, full-pool generation, strict duel gate) replaced the bio with: "Ate your sock. Named him Kevin. Bumped your chair leg 413 times — the last 400 on purpose. We dock in your corner now." It beat v1 in the glm-5.3-flash duel in both positions (margin 3+3), beat the round-2 neighbour control the same way, and won the deepseek second-judge check 2-0 before being pushed.

## Judge criteria (lexicographic, most important first)

1. Is a one-line dating-app bio a robot vacuum cleaner would post about itself.
2. Sounds like the vacuum wrote it — crumbs, dust bunnies, battery docks, the sock it ate.
3. Funny in a fresh way: the joke is built for this machine, turn lands near the end.
4. Fits a dating app — flirty or self-deprecating, swipeable, not a product description.
5. Clean, economical wording a friend would repeat out loud.
