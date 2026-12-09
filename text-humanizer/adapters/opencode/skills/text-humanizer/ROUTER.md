# Text Humanizer router

Prose humanization in any language without invented content, built from `acaprino/text-humanizer`. One row per capability; the host AI selects capability and intent pairs by meaning after `classification-required` returns `prompts/classify.md` and catalog metadata. Python validates task, stack and catalog binding, manages step state and verifies check completion without keyword or regex routing.

| id | role | when | after | outputs | intents |
|---|---|---|---|---|---|
| text-humanize | prose-humanization | — | — | humanize_report | writing.humanize-prose |

## Runtime contract

1. `plan` returns `classification-required`, the compact catalog and `prompts/classify.md`. The host AI supplies a reasoned classification.
2. The AI selects capability/intent pairs in execution order, or returns `no_match` or `needs_clarification`; Python never infers intent or falls back.
3. Python validates the decision against the task, catalog digest and stack, and manages resumable step state (including the confirmation pause before writing back to a file).
4. Execute `text-humanize` with real check evidence and submit `humanize_report` via `step` or `record` using the step's `map_id` and `capability`; helpers resolve under `<package_root>`.

## Harmonization record

- `text-humanizer` (`https://github.com/acaprino/text-humanizer`, static commit `c4d8276cd0c7dea91a60c9ba49431785d07aea1c`, upstream plugin `2.0.0`, MIT): absorbed as one on-demand capability (`text-humanize`, `resumable: true`) with one discovery entry (`text-humanizer-humanize`, absorbing `humanize`), zero always-on session policy and zero hooks (`delivery.json`).
- Pinning note: `pin: static` anchors the reviewed upstream commit `c4d8276cd0c7dea91a60c9ba49431785d07aea1c` on `acaprino/text-humanizer` while `main` becomes the Muro project store (`text-humanizer.mp`), so `project-store.yml` `--check-sources` remains deterministic across releases.
- Relations study: single-source package (`1` input, `1` capability); no cross-source links to wire or refuse. Finding: `text-humanizer` works alone.

## Native editorial additions (2026-12-09)

`text-humanize` also uses the package-authored `custom-instructions/reader-editing.md`: audience-appropriate vocabulary at light/full and reader-oriented information order at full only. These reach both delegated and inline editors. The single capability, intent, discovery entry, fidelity rules and protected content remain unchanged; no outside skill is absorbed.
