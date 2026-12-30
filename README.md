# AXE Aesthetic Engine 2.0
**Precise experimental design for interfaces, print and space.**

Formerly AXE Visual Taste System. An Agent Skill for visual direction, design implementation, revision and critique. A general decision engine and an optional AXE aesthetic profile share a single entrypoint.

> 强概念、高秩序、可验证的精度，以及有理由的实验。

## Install / 使用

For Codex installations that discover local skills:

```bash
git clone https://github.com/axe980828-tech/axe-visual-taste-system.git ~/.codex/skills/axe-visual-taste-system
```

The legacy invocation remains `$axe-visual-taste-system`. In a compatible skill-enabled environment, import the skill folder containing SKILL.md, agents/, references/ and scripts/. If the new skill is not shown, refresh the skill list or open a new conversation.

- `Use $axe-visual-taste-system to create a brand system for a small cultural festival.`
- `Use $axe-visual-taste-system to critique this landing page; prioritize three fixes.`
- `Use $axe-visual-taste-system to edit only the lights; lock the source geometry and layout.`
- `Use $axe-visual-taste-system with the neutral profile to design an accessible dashboard.`

## Core design engine / 八大模块
| Module | Function | 演进 |
|---|---|---|
| Decision system | Invariants, precedence and exceptions | 区分硬规则、方法、偏好、项目 |
| Precision | Grid, optical alignment, typography, color | 可读性和实际尺寸校验 |
| UI/UX | Task path, tokens, states, accessibility | 功能不为审美让路 |
| Concept | Semantic action and visual grammar | 概念转译而非风格堆砌 |
| Material/spatial | Surface behavior, light, scale, feasibility | 材质与空间物理 |
| Motion/generative | Time, mapping, parameters and fallback | 动态、程序化设计 |
| Critique | Noncompensable gates and evidence-led review | 验收与反模板 |
| Feedback | Evidence classification and profile revision | 私有反馈、授权迭代 |

Cross-cutting Design Integrity Protocol (DIP) defines locked/changeable/conditional/unknown variables, before/after comparison and no silent drift. Graphic/brand, prompting, synthetic examples and machine-readable acceptance checks are routed on demand. The AXE profile is separated from the neutral engine.

## Structure
```
SKILL.md
agents/openai.yaml
references/
  decision-system.md  profile-axe.md  integrity.md
  concept.md          precision.md    graphic-brand.md
  ui-ux.md            spatial-material.md
  motion-generative.md prompting.md  critique.md
  feedback.md         examples.md    decision-contract.md
  adapters.md (legacy compatibility)
scripts/check_contract.py
tests/test_contract.py
evaluations/cases.json
evaluations/README.md
evaluations/RESULTS.md
CHANGELOG.md
LICENSE (existing repository MIT license)
```

## Reproduce acceptance tests / 测试

Requires Python 3.9+; no third-party dependencies.

```bash
python3 -m unittest discover -s tests -v
python3 scripts/check_contract.py evaluations/sample-contract.json
```

The checker validates declared scope, check records, exception completeness and release status. It cannot inspect images, certify accessibility or validate whether evidence is truthful. Exit 0: declared ready; 1: valid blocked/provisional; 2: invalid. The sample contract intentionally describes an unverified source and should exit 1. See [behavioral cases](evaluations/cases.json) and [evaluation procedure](evaluations/README.md) for manual model-forward tests.

## Privacy & provenance
No client names, customer files, private screenshots, account credentials, source imagery or unpublished project assets are bundled. Examples are synthetic; profile evidence is labeled by strength and scope. Generated designs and stored references alone do not prove approval. Never persist new personal feedback without authorization. Retain the repository's existing MIT license.

## Version history
See [CHANGELOG](CHANGELOG.md). v2 retains the v1 entrypoint and previous reference paths. The repository history must not be rewritten.
