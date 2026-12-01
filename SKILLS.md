# Skills

The agents use Claude Code skills from other open-source projects.

## Included in this repo (`.claude/skills/`)
These are redistributed under their own licenses; each folder keeps its `LICENSE` file.

| Skill | Source | License |
|---|---|---|
| `fashion` | [googlarz/fashion-skill](https://github.com/googlarz/fashion-skill) | CC BY 4.0 |
| `caveman` | caveman skill (original author not recorded in the skill files) | Apache 2.0 |
| `size-chart-translator`, `wishlist-triage`, `wardrobe-cost-per-wear`, `closet-declutter-protocol`, `fabric-care-decoder`, `resale-listing-writer`, `dress-code-decoder`, `tailor-brief`, `travel-packing-planner`, `shoot-style-brief` | Stylin AI wardrobe skills (© 2026 Stylin AI) | MIT |

## Install these yourself
They have no license file, so they are not copied here. Clone them into `.claude/skills/` if you want them.

| Skill(s) | Source | Used by |
|---|---|---|
| `fashion-companion` | [pritam-ravani/outfit-companion](https://github.com/pritam-ravani/outfit-companion) | style-advisor |
| `debt-payoff`, `zero-based-budget`, `spending-review`, `net-worth`, `financial-goals`, `emergency-fund` | [openaccountant/skills](https://github.com/openaccountant/skills) | accountant, payment-tracker, budget-bridge |
| `finance-budget`, `finance-quick`, `finance-goals`, `finance-debt` | [zubair-trabzada/ai-finance-claude](https://github.com/zubair-trabzada/ai-finance-claude) | accountant, payment-tracker, budget-bridge |

Agents still work without the external skills; they just answer from their own instructions.
