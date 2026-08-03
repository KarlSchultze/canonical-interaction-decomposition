# Sprint Checkpoint Protocol

Every completed sprint must leave a traceable checkpoint across the entire canonical repository.

## Required Surfaces

- `README.md`
- `ROADMAP.md`
- `CHANGELOG.md`
- `manuscript/working-manuscript.md`
- `manuscript/checkpoints/`
- `manuscript/frontmatter/`
- `manuscript/chapters/`
- `manuscript/figures/`
- `manuscript/bibliography/`
- `manuscript/appendices/`
- `exercises/`
- `proofs/`
- `references/`
- `releases/`
- `solutions/`

## Update Rule

Each surface is reviewed after every sprint.

- When the sprint produces relevant material, the corresponding surface records it with an explicit status.
- When no relevant material exists, the surface receives a sprint record stating that it was reviewed and why no content was added.
- Working, candidate, proof-complete, audited, promoted, deferred, withdrawn, and superseded states must not be conflated.
- Stable chapters, exercises, solutions, proof records, or release material require the applicable laboratory audit and promotion decision.

## Required Sprint Files

## Sprint Identifier Schema

The canonical forward identifier is a six-digit decimal number in the inclusive range `000000` through `999999`.

- New sprint records beginning with Sprint 903 use `Sprint-NNNNNN`, for example `Sprint-000903.md`, `Sprint-001000.md`, and `Sprint-999999.md`.
- Existing published records `Sprint-000` through `Sprint-902` retain their historical three-digit filenames and links. They are not duplicated or mass-renamed.
- Human prose may omit leading zeroes when no ambiguity results, but filenames, sprint directories, plan rows, checkpoint headings, and generated cross-links use the canonical six-digit form for all new work.
- Numeric tool inputs remain ordinary integers. Generators are responsible for canonical formatting and must reject values below 0 or above 999999.
- At each hundred-sprint boundary, suffix `01` is the independent Gemini/Claude review and suffix `02` is the sole-authority refinement and publication gate. For example, the gate after Sprint 1000 is `Sprint-001001` and `Sprint-001002`.

For a new Sprint `NNNNNN`, each directory above that supports sprint records contains:

```text
Sprint-NNNNNN.md
```

The root README, roadmap, and changelog maintain checkpoint-history tables or entries instead of separate sprint files.

## Closure Gate

A sprint is not complete until:

1. every required surface has been reviewed;
2. all required sprint records exist;
3. the working manuscript reflects the current status;
4. README, roadmap, and changelog are current;
5. cross-links and status labels are consistent;
6. the complete canonical diff has been inspected; and
7. the current working manuscript has been presented to the user.
