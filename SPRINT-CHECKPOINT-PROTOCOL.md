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

For Sprint `nnn`, each directory above that supports sprint records contains:

```text
Sprint-nnn.md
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
