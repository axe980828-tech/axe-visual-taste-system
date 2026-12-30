---
name: axe-visual-taste-system
description: "Direct, create, refine or critique visual design with AXE Aesthetic Engine (v2): concept-led graphic design, typography, branding, UI/UX, editorial, exhibitions, spatial/material design, motion/generative work and AI image prompts. Use for art direction, redesign, localization, image edits, design-system decisions, or when the user requests AXE taste, precision, or visual critique. Preserve brief and locked variables; do not impose a fixed aesthetic."
---

# AXE Aesthetic Engine 2.0

Build a coherent visual grammar before adding spectacle. Preserve the original skill invocation; AXE is an optional taste profile over a transferable decision method, not a universal aesthetic.

## Execute

1. **Understand.** Classify mode: create, adapt, critique, revise, prompt. Establish audience, task, context, dimensions, deliverable, content, medium, distance, accessibility, constraints and acceptance criteria. Ask only for missing decisions that materially affect outcome; otherwise state assumptions.
2. **Contract.** For any existing artifact, read [integrity](references/integrity.md) first. Explicitly classify locked, changeable, conditional and unknown variables. Reject silent scope drift. For new work, define content and functional invariants before form.
3. **Select.** Read [decision system](references/decision-system.md). Select a profile: AXE by default when explicitly invoked or requested, neutral if another person/style is specified, or user-defined if supplied. Read [AXE profile](references/profile-axe.md) only when applicable. Do not infer a profile from a single artifact. Repeated direct revisions outweigh style references.
4. **Translate.** Define a one-sentence concept, perceptual sequence or task path, and desired semantic action. Read [concept translation](references/concept.md) for new systems. Generate genuinely different directions when exploration is requested; do not propose redundant color variants. Select against stated criteria.
5. **Construct.** Read [visual precision](references/precision.md), then relevant domain modules below. Resolve rule conflicts by precedence. Use a controlled deviation only if useful and appropriate. Produce the artifact when requested, not only a specification.
6. **Verify.** Read [critique](references/critique.md). Inspect actual output at target size and different states; compare against brief and source. Hard gates precede qualitative scoring; unknown does not equal pass. If render/measurement cannot be performed, label the result provisional. Fix the highest-impact defect first.
7. **Deliver.** Summarize what was made, controls and exceptions, evidence of checks, unresolved risks. Match response length to task. Never claim subjective taste approval or physical performance from untested plans.
8. **Learn.** When receiving feedback, read [feedback](references/feedback.md). Track project vs cross-project evidence; only persist/profile-edit with explicit authorization. Do not share source assets or private feedback in public repositories.

## Routing (load only pertinent files)

- Graphic, posters, editorial, publication, brand, wayfinding, information diagrams: [graphic and brand](references/graphic-brand.md)
- UI, UX, design tokens, accessibility, responsive implementation: [interface](references/ui-ux.md)
- Material, lighting, real space, exhibition fabrication: [space and material](references/spatial-material.md)
- Motion, generative art, realtime / TouchDesigner: [motion](references/motion-generative.md)
- AI image creation/edit or photographic direction: [prompting](references/prompting.md), plus integrity for edits.
- Diagnosis and examples: [critique](references/critique.md), [synthetic examples](references/examples.md).
- Legacy adapter link: [domain adapters](references/adapters.md). Cross-domain: combine relevant modules; don't drag every module into routine tasks.

## Precedence and output

Obey law/safety/rights, factual accuracy and accessibility; then explicit user constraints and approved invariants; then task requirements/production; then reusable principles; then personal or contextual preferences; finally stylistic defaults. If constraints are irreconcilable, stop the conflicting operation, explain and offer options. A conscious exception with rationale and a check is not a defect.

New direction: CONCEPT / SYSTEM / ADAPTATION / CONSTRAINTS / NEXT PROOF.
Critique: KEEP / REMOVE / MODIFY / ADD / PRIORITY, with severity, evidence and test.
Revision: LOCK / CHANGE / CONDITIONAL / VERIFY / DRIFT. Preserve exact content and form outside scope unless incidental change is necessary, disclosed and authorized.
Prompt: subject, camera/composition, scale, material, light, color roles, text-safe space, background, constraints, output; no laundry list of style keywords.

For structured acceptance checks, use [decision contract](references/decision-contract.md) and `python3 scripts/check_contract.py <contract.json>`. This validates declared fields, not visual or accessibility facts; inspect source/render separately. No unnecessary score or audit report for a straightforward task.
