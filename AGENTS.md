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

## Mathematical models
Read docs/model-architecture.md. Each model must include derivation, conditions, counterexample, recognition signatures, structured links with evidence and an independently solved transfer exercise. Do not treat analogy as equivalence. Preserve topic and exercise IDs; new source excerpts must be visibly distinct from full lesson artifacts. Rebuild with python tools/build_models.py, validate with --check. Draft until independent math and runtime/visual checks complete. Model lab numerical output is a conjecture aid, never proof.

## First-frame V2.9 and classification
Pin math-html-lesson at 29c8e94e39f04544618faf95b5a2ccb79002c175. New decks: complete problem scene visible at first frame, explicit opening contract, native MathML, Ink, unified shortcuts, final practice. Use document-qualified IDs: SH-SPRINT-* reserved for existing student PDF; SH-TEACHER-SPRINT-Pxx-Qxx for 003 teacher PDF. Use existing stage/domain/topic IDs, optional method_ids from data/models, collection_id and source. Do not duplicate HTML across categories. For dynamic decks use renderer=math-sprint-v29, static validator reads frozen source manifest; browser remains required for actual role/visibility. Keep draft until independent full-deck acceptance.

## V2.9 stable classroom catalog
Read `.pi/skills/math-html-lesson/SKILL.md` and routed references; verify `.pi/skills/skill-lock.json`. Do not edit vendored upstream files as part of local lesson revisions. Keep one canonical exercise directory and stable IDs; model `index.html` is a reference/interactive lab, `classroom.html` is a separate progressive presentation with storyboard and QA. `classrooms.html` is a generated offline facet catalog; `data/classroom-index.json` is derived, not canonical. Tags from migration specs are discoverability suggestions, not formal equivalence. Rebuild using `python tools/build_catalog.py`, `python tools/build_models.py`, `python tools/build_classroom_catalog.py`. For each new/changed deck use a separate commit and current SHA-256 QA; do not reuse migration PASS as mathematical or manual visual certification. The one-time V2.9 migration workflow is archived for manual dispatch only and refuses to re-run on completed reports.
