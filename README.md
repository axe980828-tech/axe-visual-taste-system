# AXE Visual Taste System

A reusable Codex skill for concept-led visual direction and critique across graphic design, UI, brand systems, exhibitions, spatial installations, editorial work, and image generation.

Its thesis is **precise experimental design**: build a rigorous visual system, then introduce one controlled anomaly that creates tension and memory. It encodes judgment—not a fixed palette or chrome-and-neon preset.

## Install

```bash
git clone https://github.com/axe980828-tech/axe-visual-taste-system.git ~/.codex/skills/axe-visual-taste-system
```

Restart Codex if it does not appear immediately.

## Use

```text
Use $axe-visual-taste-system to create an art direction for this exhibition.
Use $axe-visual-taste-system to audit this landing page and prioritize three fixes.
Use $axe-visual-taste-system to turn this slogan into a feasible spatial installation.
Use $axe-visual-taste-system to write a composition-first image prompt.
```

## Structure

```text
axe-visual-taste-system/
├── SKILL.md
├── README.md
├── LICENSE
├── CHANGELOG.md
├── agents/openai.yaml
└── references/
    ├── decision-system.md
    ├── adapters.md
    ├── critique.md
    ├── prompting.md
    └── examples.md
```

The entrypoint holds invariants and routing. References load only when relevant. This public edition contains no private source files, client assets or names, unpublished work, local paths, account data, or copyrighted reference imagery. Examples are synthetic.

## License

MIT.
