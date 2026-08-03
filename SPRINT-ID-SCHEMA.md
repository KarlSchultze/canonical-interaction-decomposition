# Sprint Identifier Schema

## Capacity

The sprint namespace supports integer identifiers from 0 through 999999. New records use six decimal digits, zero padded on the left.

| Integer | Canonical new identifier | Filename |
|---:|---|---|
| 903 | `Sprint-000903` | `Sprint-000903.md` |
| 999 | `Sprint-000999` | `Sprint-000999.md` |
| 1000 | `Sprint-001000` | `Sprint-001000.md` |
| 1001 | `Sprint-001001` | `Sprint-001001.md` |
| 999999 | `Sprint-999999` | `Sprint-999999.md` |

## Legacy boundary

Published files through Sprint 902 keep their existing three-digit names. This is a compatibility boundary, not a second numbering system. All new work begins at `Sprint-000903`.

## Cycle gates

The last two digits determine the standing gate role within a hundred-sprint block:

- `01`: independent Gemini and Claude reviews, archived separately with a disposition;
- `02`: sole-authority voice and structure refinement, full verification, commit, and push;
- `03` through `00`: local research and evidence work, normally held until the next `01/02` gate.

The reserved-title policy is unaffected by sprint numbering.
