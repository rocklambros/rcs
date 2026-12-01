# Portable Voice Skills

Version 1.0, owner Rock Lambros. Built December 1, 2026.

This folder holds connector-free builds of three skills from Rock's claude.ai account: `anti-ai-slop` (1.18 portable, slop_lint 1.10.1, slop_pass 1.0.0), `coffee-peer-voice` (1.22 portable), and `clean-user-facing-text`. They run in Claude Code, in Cowork, and in a claude.ai account with Notion and every other connector turned off. The account builds sit next door in `../claude-ai-skills/`, and like them these copies are a backup outside the RCS catalog, so CI and the root install loop skip them.

## What Changed From the Account Builds

The account coffee-peer-voice reads and writes the Voice Corrections Register, a Notion page. The portable build keeps the register inside its own SKILL.md, as the last two sections: Standing Rules, distilled from the 185 corrections logged through November 30, 2026, and Entries, capped at 15. Because the register loads with the skill, nothing has to fetch it. A new correction lasts through an edit to SKILL.md on disk in Claude Code, and through a skill update card Rock saves on claude.ai.

Script paths use `${CLAUDE_SKILL_DIR}`, which Claude Code and Cowork fill in when a skill loads. coffee-peer-voice reaches the other two skills' scripts through the folder that holds all three, so the three folders have to sit side by side.

slop_lint is 1.10.1 here and 1.10.0 in the account build. The only change is that `--register` reads a register embedded in a longer file. The account build doesn't need it, and a Notion page fetch reads the same under both versions.

One standing rule names a client in the account register. It is generalized here because this repo is public. The clean-user-facing-text description is shortened to 192 characters, because claude.ai caps a skill description at 200.

## What Is Left Out

`coffee-peer-voice/references/voice-samples.md` is missing for the same reason as in the account backup: it holds passages from a published book. The skill reads it before every draft, so copy it in from the account or from the packaged `.skill` file before you install from this folder.

## Install on claude.ai

Zip each folder from this directory, so the archive's top level is the folder itself, and rename the archive to end in `.skill`. Then upload each one under Customize > Skills, through the **+** button, **Create skill**, and **Upload a skill**. Install all three, because coffee-peer-voice runs the other two.

## Install in Claude Code

Copy the three folders into `~/.claude/skills/` and put `voice-samples.md` back:

```bash
cp -R backups/portable-skills/anti-ai-slop backups/portable-skills/coffee-peer-voice backups/portable-skills/clean-user-facing-text ~/.claude/skills/
cp /path/to/voice-samples.md ~/.claude/skills/coffee-peer-voice/references/
```

Start `claude` in any project and type `/coffee-peer-voice` or `/anti-ai-slop`, or ask for a draft in Rock's voice. The first line of the reply should read `coffee-peer-voice v1.22 portable loaded` or `anti-ai-slop v1.18 portable loaded`.

Each script runs as one Bash call of the form `python3 -I <full script path> <arguments>`, and Claude Code fills `${CLAUDE_SKILL_DIR}` in as an absolute path, so the calls carry full paths. One allow rule per script stops the approval prompts. Replace HOME with your home folder's full path, such as `/Users/rock`, because a rule matches the call's text as written:

```text
Bash(python3 -I HOME/.claude/skills/anti-ai-slop/scripts/slop_lint.py *)
Bash(python3 -I HOME/.claude/skills/anti-ai-slop/scripts/slop_pass.py *)
Bash(python3 -I HOME/.claude/skills/clean-user-facing-text/scripts/inspect_text.py *)
Bash(python3 -I HOME/.claude/skills/clean-user-facing-text/scripts/clean_text.py *)
Bash(python3 -I HOME/.claude/skills/clean-user-facing-text/scripts/score_stylometry.py *)
Bash(python3 -I /tmp/slop_person_count.py *)
```

## Running the Tests

From the repo root, run `python3 -m pytest -q backups/portable-skills/anti-ai-slop/tests -p no:cacheprovider`. clean-user-facing-text sits next to anti-ai-slop here, so every slop_pass test runs. `SHA256SUMS` lists the hash of every file in this folder, and `shasum -a 256 -c SHA256SUMS` run from this folder confirms nothing has drifted.
