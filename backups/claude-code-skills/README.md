# Claude Code Skill Backups

Version 1.0, owner Rock Lambros. Snapshot taken December 31, 2026.

This folder holds copies of personal skills that live in `~/.claude/skills` as plain folders. The copies are a backup. They are not part of the RCS catalog, they skip the Layer-3 contract on purpose, and the install loop in the root README never links them, because it only reads `skills/*/*/`.

| Skill | Catalog edition |
|---|---|
| `adversarial-premortem` | `skills/workflow/adversarial-premortem-complete`, adapted from an earlier version of this skill |

`SHA256SUMS` lists the hash of every skill file in this folder. Run `shasum -a 256 -c SHA256SUMS` from this folder to confirm nothing has drifted since.

To restore a skill, copy its folder into `~/.claude/skills/`. To refresh the snapshot, copy the live folder here and regenerate `SHA256SUMS`.
