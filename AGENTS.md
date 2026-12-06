# AGENTS.md

## Scope
Only write this repository. Never modify upstream math-notes or math-html-lesson without separate permission. Keep topic records byte-preserving and stable IDs; reconcile upstream changes before replacing shards. Do not duplicate source exercises across collections.

## Workflow
1. Pin source revision or PDF page/question. Inspect original notation, diagrams, domains and options. Mark uncertainty BLOCKED.
2. Solve independently, verify original conditions, derive boundaries, document mathematical ledger and candidate counterexamples. Use age-appropriate methods.
3. Link only verified topic IDs; proposed mappings need review. Use existing taxonomy, not free-form domain keys.
4. Read pinned math-html-lesson SKILL.md, references/README.md, gotchas.md, 01/02/03/06/09 and applicable domain references. Produce storyboard with earlier dependencies, one goal per slide, and independent final practice.
5. Generate offline self-contained HTML, navigation, grouped reveal, keyboard, directory, full screen, mobile. Graphs indicate schematic vs exact; do not reveal answers in default state.
6. Execute schema, references, source and math checks, browser navigation forward/reverse, screenshots at 1280x720, 1920x1080, 1024x768, 390x844. Record actual evidence; no PASS if unrun. Reflexion logs expected/observed/root cause/fix/regression.
7. Draft until math, pedagogy, visual, engineering evidence accepted. Never equate source notes review with lesson QA. Rebuild catalog and verify links before publication.

## IDs
Source exercise ID immutable. Store topic ids as foreign keys. One source exercise may have multiple future lesson variants via a versioned manifest; v1 default path is one Chinese classroom lesson. Collection membership references IDs only.
