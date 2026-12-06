# Skill upgrade / V2.9

Upstream: [math-html-lesson @ 29c8e94](https://github.com/1998x-stack/math-html-lesson/tree/29c8e94e39f04544618faf95b5a2ccb79002c175), seven commits ahead of 48832ee. V2.6 adds native MathML and Ink; V2.7 hardens ink lifecycle and versioned storage; V2.8 adapts Generative-UI and one focus-aware keyboard router; V2.9 adds source-scene first-frame contract. Use byte-exact pinned upstream under .pi/skills/math-html-lesson, lockfile and no upstream edits. Review original exercise data before visual; preserve sources, IDs, roles and old commit history. Three existing teacher decks already use V2.9; keep their renderer and verify rather than downgrade. The ten model reading pages remain reference material; create a separate progressive classroom deck per model and link from its reader. Stable existing routes preserved. Author-selected explicit MathML spans only; remaining text and manual visual/mathematical review must not be claimed complete.

## Delivery structure

- data/topics/ and data/exercises/ remain canonical. stage/domain/topic IDs and source collections classify questions; method IDs are discovery metadata, not an assertion of equivalence.
- lessons/<stage>/<exercise-id>/{lesson.html,storyboard.json,qa.json,revision-v29.json}.
- models/<model-id>/{index.html,classroom.html,classroom-storyboard.json,classroom-qa.json}; reading page keeps original interactive lab, classroom has one concept/slide, final independent practice.
- data/refactor/v29-openings.json holds explicit, source-specific opening constraints and reviewed formula spans; no automatic guess of math operator precedence.
- docs/skill-upgrade-v29.md and .pi/skills/skill-lock.json record provenance. All upgrades remain draft until independent math and manual screenshot review. Tests generate evidence, not certification. Separate git commits per HTML/deck, one non-force push after all gates; failed individual items leave originals intact. No credentials in artifacts.
