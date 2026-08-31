# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository purpose

This is **not a software codebase** — it's the source-of-truth for a 4-session internal Tencent training course on Hermes Agent (audience: non-engineer employees, language: Chinese). The repo holds slide content, prompts, an infographic, and one Node.js / pptxgenjs pipeline that emits the editable PPTX deliverables.

**Content / style separation (important convention):** outline and content files (`outline.md`, `infographic/index.md`, the index/manifest docs) describe **only content and structure** — never visual style (no theme names, color palettes, fonts, card/sticky-note/strip terms). Visual style lives exclusively in the rendering layer (`projects/hermes-training-pptx/pptxgen/*.js` and any standalone `index.html` deck). When generating a deck, take content from the outline; do not let any legacy style vocabulary bias the visuals.

When in doubt about scope/intent of a deliverable, check `slide-deck/hermes-agent-training-output-manifest.md` — it is the authoritative inventory and is kept current.

## Big-picture architecture

The repo has two independent production pipelines plus shared content:

```
slide-deck/                          ← content + per-slide AI image prompts (Markdown)
  hermes-agent-training-session-{NN}/
    outline.md                       ← page-by-page outline, content only (审核关卡 #1)
    prompts/{NN}-slide-*.md          ← per-slide image generation prompts (审核关卡 #2)
    *.png                            ← generated slide images (审核关卡 #3)
    index.html                       ← (optional) standalone rendered deck for the session

docs/                                ← per-session case / exercise input materials (Markdown, PDF, Excel)
  session-0{1,2,3,4}-inputs/         ← trainee-facing practice inputs per session

projects/hermes-training-pptx/       ← Node.js pipeline → editable PPTX
  package.json                       ← deps (pptxgenjs) + npm run scripts
  pptxgen/style.js                   ← STYLE layer: design tokens (colors / fonts / sizes)
  pptxgen/components.js              ← COMPONENT layer: reusable shapes (cards, tags, …)
  pptxgen/build-session-NN.js        ← per-session render entry → output/session-NN.pptx
  pptxgen/sample.js                  ← 4-page sample for style approval
  output/                            ← rendered PPTX

projects/ai-report-mining/           ← unrelated side project (AI report mining) — keep, to be extracted

frontend/                            ← Vite + Tailwind PPT rendering pipeline (vanilla JS)
  src/js/                            ← ppt-controller / route-handler
  src/styles/                        ← main.css / unified-styles.css
  scripts/build-slides.js            ← slide build script

scripts/                             ← one-off utility scripts (notes / pptx build / pdf convert)

infographic/                         ← course-intro deck for the 4-session roadmap
  index.md                           ← content-only source of truth (no style)
  lib/reveal/                        ← vendored reveal.js (do not edit)
```

### The PPTX Node.js pipeline (`projects/hermes-training-pptx/pptxgen/`)

**Content / Style / Component three-layer separation — respect this layering when extending:**

- **Content layer** (`slide-deck/*/outline.md`) — what to say. No visual style.
- **Style layer** (`pptxgen/style.js`) — what it looks like: a single `STYLE` object with `color` / `font` / `size` / `layout` sub-objects. **No drawing logic.** To recolor / re-font a deck, edit ONLY this file. Current style: `tencent-blue-light` (腾讯蓝 · 浅底).
- **Component layer** (`pptxgen/components.js`) — how to draw: reusable components (`addFooter`, `addPageTitle`, `addCard`, `addAccentCard`, `addTag`, `addNumberCircle`, `addList`, `addTimeline`, `addArrow`). Imports its tokens via `const S = require('./style')` and re-exports `C / F / SZ / L` (color / font / size / layout) shorthand bundles. **Defines no color/font/size constants of its own.**
- **Build entry** (`pptxgen/build-session-NN.js`) — drives one session: instantiates `new pptxgen()`, calls `defineLayout({ name: 'WIDE', width: L.W, height: L.H })`, then walks the outline page-by-page calling component functions. Saves via `pres.writeFile({ fileName })`.

`pptxgen/sample.js` is a 4-page (cover / concept / demo / case) sample used for visual approval before scaling to the full 31-page deck — keep it in sync with the current `style.js` if you change tokens.

**To add a new style** (e.g. dark mode): copy `style.js` → `style-<new>.js`, change tokens but keep keys, then either (a) make `components.js` import dynamically based on env or (b) fork to `components-<new>.js`. The current pipeline assumes one active style at a time — there's no multi-style switch.

**To add a new session**: copy `build-session-01.js` → `build-session-NN.js`, replace content from the corresponding `slide-deck/*/outline.md`, then add an `npm run build:session-NN` script in `package.json`.

### The infographic and per-session standalone decks (`infographic/`, `slide-deck/*/index.html`)

The repo also has reveal.js–based standalone HTML decks (the 13-page course-intro infographic, plus optionally one per training session). `index.md` is the content-only source of truth where it exists; `index.html` is the rendered deck with vendored reveal.js under `lib/reveal/` (do not edit the vendored library). When regenerating or restyling, draw content from `index.md`; the HTML's styling is one rendering and should not constrain new content.

> Note: `lib/reveal/` is currently duplicated between `infographic/` and `slide-deck/hermes-agent-training-session-01/`. If a third standalone deck is added, hoist it to a shared location.

## Content workflow (审核关卡 / review gates)

The slide deck production has three sequential approval gates. Don't skip ahead:

1. **Outline gate** — `outline.md` per session. User reviews structure/page count before any prompt is written. Outlines are **content-only** (no visual style).
2. **Prompt gate** — per-slide prompt files under `prompts/`. User reviews wording before any image is generated.
3. **Image gate** — generated PNGs under the session directory. User reviews visuals before merge into PPTX/PDF.

Visual style is decided and implemented entirely in the rendering layer (PPTX `pptxgen/*.js` or standalone `index.html`), not in the content/outline files. When asked to "produce slide N" without a style specified, ask the user which render target/style to use rather than assuming a default.

## Common commands

```bash
# PPTX pipeline (Node.js / pptxgenjs)
cd projects/hermes-training-pptx
npm install                       # installs pptxgenjs
npm run build:session-01          # → output/session-01.pptx (31 pages)
npm run build:sample              # → output/session-01-sample.pptx (4-page style sample)

# Or run a build script directly:
node pptxgen/build-session-01.js output/session-01.pptx

# Preview the infographic / per-session standalone deck (no build step)
open infographic/index.html
open slide-deck/hermes-agent-training-session-01/index.html
```

There are no tests, no linter config, no CI in this repo. Match the existing JS style of `pptxgen/style.js` and `pptxgen/components.js`: CommonJS (`require` / `module.exports`), 2-space indent, plain functions, no classes, no TypeScript, Chinese-language comments. Don't introduce a different module system or framework into existing files without being asked.

## Conventions specific to this repo

- **Language**: All slide content, comments, commit messages, and outline files are in **Chinese**. PR descriptions and code identifiers stay in English.
- **Customer anonymization**: Industry case studies always use **"某车企"** — never the real customer name.
- **Persona**: Internal/individual examples use **小王 (市场部 · 项目经理助理)** — a non-engineer employee drowning in 会议纪/周报/资料整理/流程跟进. Reuse this persona; don't invent new ones.
- **Image policy** (from `hermes-agent-training-outline-index.md`): all PPT images must be generated originals (流程图/卡片图/对比图/路线图/图标/教学示意图). Do NOT download or reuse internet imagery — copyright/brand/compliance risk. Internet content is for cross-validation only.
- **Editable PPTX**: per-session PPTX is rendered by the `build-session-NN.js` scripts into `projects/hermes-training-pptx/output/`. Treat the outline (content) + build script (style) as the sources of truth; the PPTX is a delivery format.
- **Chinese fonts in PPTX**: pptxgenjs writes the `fontFace` directly into PPT XML — set it to `'微软雅黑'` (currently centralized in `style.js:font.{TITLE,BODY}`). Don't hard-code font names elsewhere.

## What lives where (quick reference)

| If you need… | Look in |
|---|---|
| Design tokens (colors, fonts, sizes, layout) | `projects/hermes-training-pptx/pptxgen/style.js` |
| Reusable slide components | `projects/hermes-training-pptx/pptxgen/components.js` |
| Per-session render script | `projects/hermes-training-pptx/pptxgen/build-session-NN.js` |
| 4-page style sample | `projects/hermes-training-pptx/pptxgen/sample.js` |
| Per-slide outline (what's on the page) | `slide-deck/hermes-agent-training-session-NN/outline.md` |
| Per-slide image prompt | `slide-deck/hermes-agent-training-session-NN/prompts/NN-slide-*.md` |
| Authoritative inventory of deliverables | `slide-deck/hermes-agent-training-output-manifest.md` |
| Outline + prompt cross-index | `slide-deck/hermes-agent-training-outline-index.md`, `…-prompt-index.md` |
| 4-session course-intro deck (招生用) | `infographic/index.md` (content), `infographic/lib/reveal/` (vendored) |
| Per-session standalone HTML deck | `slide-deck/hermes-agent-training-session-NN/index.html` (when present) |
| Per-session case / exercise inputs | `docs/session-0{N}-inputs/` |
| One-off utility scripts | `scripts/` |
