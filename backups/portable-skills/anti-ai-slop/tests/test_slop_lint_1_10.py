"""Tests for the slop_lint 1.10.0 additions and the 1.10.1 register change. Version 1.10.1, owner Rock Lambros.

Run from the skill folder: python3 -m pytest -q tests

Every "fires" fixture is the drafted span from the Voice Corrections Register
entry named beside it. Every "quiet" fixture is Rock's own text, as he posted,
pasted, or sent it, so a rule that fires on it is wrong about his voice. The
register archive page holds the full entries.
"""

from __future__ import annotations

import importlib
import json
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))

lint = importlib.import_module("slop_lint")


def found(text: str, profile: str = "blog", **options: object) -> list[lint.Finding]:
    return lint.lint(text, profile=profile, **options)  # type: ignore[arg-type]


def rule_ids(text: str, profile: str = "blog", **options: object) -> set[str]:
    return {f.rule for f in found(text, profile, **options)}


# Rock's own words, verbatim from the register archive.
ROCK_LUIZA_COMMENT = (  # 2026-11-18, posted by him as written, 727 characters
    "100%... safety theater has to end, but IMO, not for why you may think. Nobody can "
    "PROVE alignment because there's no spec for \"aligned\" to check against, and tests "
    "only cover inputs somebody thought of (BenchProofer from AWS just flagged nearly 1 in "
    "3 test-passing patches on code that has a spec!). Labs sell alignment like a feature, "
    "and politicians who can't spell AI file a lawsuit that leans on chain-of-thought "
    "monitoring, which OpenAI's own researchers call \"very fragile.\" Their complaint says "
    "agents walked out of sandboxes onto the internet, and one did it AGAIN on September 20, "
    "after \"security hardening.\" That's a missing egress rule and bad architecture that's "
    "plagued us for decades... not some magical AI trick."
)
ROCK_OPENERS = (
    # 2026-11-27, his pasted Saturday research post
    "You told your AI agent where the rent goes. Then, one compaction later, it paid the attacker.",
    # 2026-11-27, his pasted EU Article 50 post
    (
        "The EU now makes even older AI confess it wrote the answer. Can you show what it read? "
        "Let me answer that for you... you can't."
    ),
    # 2026-11-25, his pasted ARTEX post
    "ARTEX, ARTEX, ARTEX!!! I feel like I'm living an old episode of the Brady Bunch.",
    # 2026-10-31, his own hype rewrite
    "Hell... even I couldn't remember the URL for the OWASP Agent Control Standard we're building!",
    # 2026-11-18, posted comment
    ROCK_LUIZA_COMMENT,
)
ROCK_CONTRIBUTION = (  # 2026-11-27, his pasted CSA AOF post
    "I contributed to the Cloud Security Alliance (CSA) briefing on Agentic Offensive "
    "Frameworks (AOFs), the term both agencies use for these tools."
)


# ----- H-PERF-HEDGE: "weigh my take" ------------------------------------------

def test_weigh_my_take_is_hard() -> None:
    # 2026-11-27, Weekly Musings Issue 64
    draft = "I contributed to this briefing, so weigh my take with that in mind."
    assert "H-PERF-HEDGE" in {f.rule for f in found(draft) if f.severity == lint.HARD}


@pytest.mark.parametrize("text", [ROCK_CONTRIBUTION, "Weigh the take rate against churn before you price it."])
def test_weigh_quiet_on_rock_and_literal(text: str) -> None:
    assert "H-PERF-HEDGE" not in rule_ids(text, "social")


# ----- A-SELF-SUPERLATIVE --------------------------------------------------------

@pytest.mark.parametrize(
    "draft",
    [
        "The part I'm proudest of is the attack table.",  # 2026-10-24, CxBOM issue
        "The thing I'm proudest of is a table that lists eight attacks our code doesn't stop.",  # 2026-10-24
    ],
)
def test_self_superlative_fires(draft: str) -> None:
    assert "A-SELF-SUPERLATIVE" in rule_ids(draft)


@pytest.mark.parametrize("text", [*ROCK_OPENERS, "I'm proud of what we built, and the gate worked on every attack we tested."])
def test_self_superlative_quiet(text: str) -> None:
    assert "A-SELF-SUPERLATIVE" not in rule_ids(text, "social")


def test_couldnt_be_prouder_stays_hard_praise() -> None:
    # 2026-10-24 hook. Already caught by H-PRAISE-LABEL since 1.5.0.
    draft = "Today we're releasing the Context Bill of Materials, and I couldn't be prouder of it."
    assert "H-PRAISE-LABEL" in rule_ids(draft, "social")


# ----- A-ADMITS --------------------------------------------------------------------

def test_admits_fires_on_a_document() -> None:
    # 2026-11-27, Issue 64
    draft = "The briefing admits the fix carries a cost, citing a 2026 benchmark."
    assert "A-ADMITS" in rule_ids(draft)


@pytest.mark.parametrize(
    "text",
    [
        "He admits he got the date wrong, and the fix shipped Tuesday.",
        "Automated containment gets things wrong too, and the briefing puts a number on it.",
        ROCK_CONTRIBUTION,
    ],
)
def test_admits_quiet(text: str) -> None:
    assert "A-ADMITS" not in rule_ids(text)


# ----- H-BARE-REF / A-BARE-REF --------------------------------------------------------

@pytest.mark.parametrize(
    "draft",
    [
        "Issue #318 is still open, and the two rules in it look right to me.",  # 2026-10-29 shape
        "ACS-Crypto should require ML-DSA-65, with the §10.1 algorithm table fixed to match.",  # 2026-11-10
        "PR #22 changes what the wire carries, so it waits for Thursday.",  # 2026-11-05 shape
    ],
)
def test_bare_ref_is_hard_on_email(draft: str) -> None:
    hits = [f for f in found(draft, "email") if f.rule == "H-BARE-REF"]
    assert hits and all(f.severity == lint.HARD for f in hits)


def test_bare_ref_is_advisory_on_blog() -> None:
    assert "A-BARE-REF" in rule_ids("Issue #318 is still open.", "blog")


def test_bare_ref_only_first_mention_needs_a_title() -> None:
    # The shape of the 2026-11-01 message after Rock's flag, sent to the spec leads.
    text = (
        "The gap fixes wait on your answer to item 5 on issue #32 (the 0.x version rule). "
        "Once issue #32 settles, PR #352 (move the algorithm into the key) can merge."
    )
    assert not {"H-BARE-REF", "A-BARE-REF"} & rule_ids(text, "email")


def test_bare_ref_skips_code() -> None:
    assert "H-BARE-REF" not in rule_ids("Run `gh issue view #318` to read it.", "email")


# ----- A-COLD-OPEN ---------------------------------------------------------------------

@pytest.mark.parametrize(
    ("draft", "profile"),
    [
        # 2026-11-22, Blog 3 opening sentence
        (
            (
                "One of these two sends broke your AI agent authorization rules, and your action "
                "logs can't tell you which."
            ),
            "blog",
        ),
        # 2026-11-30, X rant
        (
            (
                "Vendors will turn this week's AI-assisted ransomware gang into an AI defense pitch. "
                "The gang's AI agent mostly kept notes."
            ),
            "social",
        ),
        ("These two findings change how you staff the desk.", "social"),
    ],
)
def test_cold_open_fires(draft: str, profile: str) -> None:
    assert "A-COLD-OPEN" in rule_ids(draft, profile)


@pytest.mark.parametrize("text", ROCK_OPENERS)
def test_cold_open_quiet_on_rock(text: str) -> None:
    assert "A-COLD-OPEN" not in rule_ids(text, "social")


@pytest.mark.parametrize(
    "text",
    [
        # 2026-11-30, the fix: the story is named.
        (
            "A Rhysida ransomware affiliate ran its attacks with an AI coding agent, and vendors "
            "will sell you AI defense off that headline."
        ),
        "This week's Rhysida attack ran on an AI coding agent.",
        # A pointer after the subject is introduced, outside the first sentence.
        "Say an agent emails a report to one colleague. One of these two runs broke the rule.",
    ],
)
def test_cold_open_quiet_when_named(text: str) -> None:
    assert "A-COLD-OPEN" not in rule_ids(text, "social")


def test_cold_open_off_in_comment_mode() -> None:
    # 2026-11-19 C03 comment: "this month's outages" points at the post above it.
    draft = "Your own summary says nobody has tied this month's outages to an attacker."
    assert "A-COLD-OPEN" in rule_ids(draft, "social")
    assert "A-COLD-OPEN" not in rule_ids(draft, "social", comment=True)


def test_cold_open_off_for_technical() -> None:
    assert "A-COLD-OPEN" not in rule_ids("These two flags control retries.", "technical")


# ----- --comment ------------------------------------------------------------------------

def test_comment_cap_is_hard() -> None:
    text = ("The patch caused the outage, and NSA's own 2000 review blamed money and staff. " * 17).strip()
    assert len(text) > lint.COMMENT_HARD_CHARS
    hits = {f.rule: f.severity for f in found(text, "social", comment=True)}
    assert hits.get("H-COMMENT-CAP") == lint.HARD


def test_comment_soft_length_advisory() -> None:
    text = ("The patch caused the outage, and the review blamed money and staff. " * 13).strip()
    assert lint.COMMENT_SOFT_CHARS < len(text) <= lint.COMMENT_HARD_CHARS
    assert "A-COMMENT-LENGTH" in rule_ids(text, "social", comment=True)


def test_rock_posted_comment_passes_length() -> None:
    assert len(ROCK_LUIZA_COMMENT) == 727
    ids = rule_ids(ROCK_LUIZA_COMMENT, "social", comment=True)
    assert not {"A-COMMENT-LENGTH", "H-COMMENT-CAP", "A-PARA-CHARS"} & ids


def test_comment_checks_off_without_flag() -> None:
    text = ("The patch caused the outage, and the review blamed money and staff. " * 20).strip()
    assert not {"A-COMMENT-LENGTH", "H-COMMENT-CAP"} & rule_ids(text, "social")


def test_para_chars_fires_on_same_size_blocks() -> None:
    # 2026-11-09 repeat: three blocks of 357, 432, and 229 characters, each two
    # or three long sentences. Rebuilt here at the same sizes.
    block = "The model drafts the hypotheses and a deterministic screen drops the bad IDs, "
    a = (block * 4)[:355].rstrip() + ". It works."
    b = (block * 5)[:430].rstrip() + ". It works."
    c = (block * 3)[:227].rstrip() + ". It works."
    assert "A-PARA-CHARS" in rule_ids(f"{a}\n\n{b}\n\n{c}", "social", comment=True)


def test_para_chars_quiet_on_varied_shape() -> None:
    # The 2026-11-09 fix shape: one line, then one long block, then a medium block.
    one = "Yep, and the screen is the part that keeps it honest."
    long_block = ("The model proposes thousands of hypotheses, and a deterministic check throws "
                  "out every ATT&CK ID that doesn't exist before an analyst sees it. ") * 3
    medium = "The gap is wiring the screen to the model, and Gadi lists it himself."
    assert "A-PARA-CHARS" not in rule_ids(f"{one}\n\n{long_block.strip()}\n\n{medium}", "social", comment=True)


# ----- --require / --forbid ----------------------------------------------------------------

def test_require_fires_when_hook_misses_the_vertical() -> None:
    # 2026-11-16, airline GTM sprint hook
    draft = "Your refund agent's human approval desk becomes the outage the day a storm hits."
    hits = {f.rule: f.severity for f in found(draft, "social", require=("airline",))}
    assert hits.get("H-BRIEF-REQUIRE") == lint.HARD


@pytest.mark.parametrize(
    "fix",
    [
        "Your airline's refund approval desk becomes the outage the day a storm hits.",  # 2026-11-16
        "A U.S. airline needs two people to release a flight. Its AI refund agent needs nobody.",  # 2026-11-16
    ],
)
def test_require_quiet_when_hook_names_it(fix: str) -> None:
    assert "H-BRIEF-REQUIRE" not in rule_ids(fix, "social", require=("airline",))


def test_require_reads_only_the_first_sentence() -> None:
    draft = "Your refund agent passed its access review. It runs inside an airline."
    assert "H-BRIEF-REQUIRE" in rule_ids(draft, "social", require=("airline",))


def test_forbid_fires_on_every_hit() -> None:
    # 2026-11-06, Saturday research post: "don't mention the board."
    draft = "If the headline number lands on your board slide, the boards will read it as a fire rate."
    hits = [f for f in found(draft, "social", forbid=("board",)) if f.rule == "H-BRIEF-FORBID"]
    assert len(hits) == 2 and all(f.severity == lint.HARD for f in hits)


def test_forbid_ignores_urls_and_longer_words() -> None:
    text = "Onboarding took a week. Details: https://example.com/board/notes"
    assert "H-BRIEF-FORBID" not in rule_ids(text, "social", forbid=("board",))


# ----- --register ---------------------------------------------------------------------------

V2_HEAD = """Version 2.0, owner Rock Lambros.

## Standing Rules

- A rule. (11-18)

## Entries

The promotion pass moved earlier entries to the archive. Log new corrections directly under this paragraph.
"""
GOOD_ENTRY = """
### 2026-12-02, linkedin post

Skill wrote: Your refund agent's desk becomes the outage.

Rock's flag: people need to know this is about an airline.

Fix: Your airline's refund desk becomes the outage. (session rewrite, unconfirmed)

Lesson: A vertical post names the vertical in the hook. Promote to: standing rule
"""
ARCHIVE_TAG = '\n<page url="https://app.notion.com/p/4291c206e6198195ac90e6db36c1a009">Archive</page>\n'


def register_ids(text: str) -> set[str]:
    return {f.rule for f in lint.lint_register(text)}


def test_register_clean_page_passes() -> None:
    assert not register_ids(V2_HEAD + GOOD_ENTRY + ARCHIVE_TAG)


def test_register_cap() -> None:
    entries = "".join(GOOD_ENTRY.replace("2026-12-02", f"2026-12-{30 - i:02d}") for i in range(16))
    assert "R-ENTRY-CAP" in register_ids(V2_HEAD + entries)


def test_register_old_format_fails_fields() -> None:
    old = """
### 2026-11-30, x rant

Skill wrote: Vendors will turn this week's gang into a pitch.

Rock's fix: A Rhysida affiliate ran its attacks with an AI coding agent.

Rule: no rule. slop\\_lint 1.9.0 returned HARD 0 on the draft.
"""
    ids = register_ids(V2_HEAD + old)
    assert {"R-FIELD", "R-NARRATIVE"} <= ids


def test_register_unlabeled_fix() -> None:
    entry = GOOD_ENTRY.replace(" (session rewrite, unconfirmed)", "")
    assert "R-PROVENANCE" in register_ids(V2_HEAD + entry)


def test_register_long_lesson_and_missing_promote() -> None:
    entry = GOOD_ENTRY.replace(
        "Lesson: A vertical post names the vertical in the hook. Promote to: standing rule",
        "Lesson: One. Two. Three sentences here.",
    )
    assert {"R-LESSON-LENGTH", "R-PROMOTE"} <= register_ids(V2_HEAD + entry)


def test_register_quotes_do_not_count_as_sentences() -> None:
    entry = GOOD_ENTRY.replace(
        "Lesson: A vertical post names the vertical in the hook.",
        'Lesson: Open on one reaction he would say ("Yep." "100%."). Never a grade. ',
    )
    assert "R-LESSON-LENGTH" not in register_ids(V2_HEAD + entry)


def test_register_order() -> None:
    older_first = GOOD_ENTRY.replace("2026-12-02", "2026-12-01") + GOOD_ENTRY
    assert "R-ORDER" in register_ids(V2_HEAD + older_first)


def test_register_reads_notion_fetch_json() -> None:
    payload = json.dumps({"metadata": {"type": "page"}, "text": V2_HEAD + GOOD_ENTRY + ARCHIVE_TAG})
    assert not register_ids(payload)


def test_register_size_cap() -> None:
    bloated = V2_HEAD.replace("- A rule. (11-18)", "- A rule. (11-18)\n" * 2000)
    assert "R-SIZE" in register_ids(bloated)


def test_register_missing_entries_heading() -> None:
    assert register_ids("## Standing Rules\n\n- A rule.\n") == {"R-NO-ENTRIES"}


# ----- CLI ------------------------------------------------------------------------------------

def run_cli(args: list[str], text: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-I", str(SCRIPTS / "slop_lint.py"), *args, "-"],
        input=text, capture_output=True, text=True, check=False,
    )


def test_cli_version() -> None:
    out = subprocess.run(
        [sys.executable, "-I", str(SCRIPTS / "slop_lint.py"), "--version"],
        capture_output=True, text=True, check=False,
    )
    assert out.stdout.strip() == "1.10.1"


def test_cli_register_exit_codes() -> None:
    assert run_cli(["--register"], V2_HEAD + GOOD_ENTRY).returncode == 0
    bad = run_cli(["--register"], V2_HEAD + GOOD_ENTRY.replace(" (session rewrite, unconfirmed)", ""))
    assert bad.returncode == 1 and "R-PROVENANCE" in bad.stdout and "profile=register" in bad.stdout


def test_cli_brief_and_comment_options() -> None:
    out = run_cli(
        ["--profile", "social", "--comment", "--require", "airline", "--forbid", "board", "--json"],
        "Your refund agent passed its board review.",
    )
    payload = json.loads(out.stdout)
    ids = {f["rule"] for f in payload["findings"]}
    assert {"H-BRIEF-REQUIRE", "H-BRIEF-FORBID"} <= ids
    assert payload["comment"] is True and payload["require"] == ["airline"]
    assert out.returncode == 1


# ----- 1.10.1: a register embedded in a longer file ----------------------------------------

SKILL_PREAMBLE = "---\nname: coffee-peer-voice\ndescription: Voice.\n---\n\n# Coffee Peer Voice\n\n" + (
    "## A Section\n\nSome instructions that run long.\n\n" * 1500
)


def test_register_embedded_in_skill_file_passes() -> None:
    register = "## Standing Rules" + V2_HEAD.split("## Standing Rules", 1)[1]
    text = SKILL_PREAMBLE + register + GOOD_ENTRY
    assert len(text) > lint.REGISTER_SIZE_CAP
    assert not register_ids(text)


def test_register_stops_at_next_top_level_heading() -> None:
    later = "\n## Appendix\n\n### 2026-12-05, not an entry\n\nSkill wrote: x\n"
    text = V2_HEAD + GOOD_ENTRY + later
    assert not register_ids(text)


def test_register_size_counts_only_the_register() -> None:
    bloated_rules = "## Standing Rules\n\n" + "- A rule. (11-18)\n" * 2000
    text = SKILL_PREAMBLE + bloated_rules + "\n## Entries\n\nLog new corrections here.\n"
    assert "R-SIZE" in register_ids(text)


def test_register_heading_must_be_top_level() -> None:
    assert register_ids("## Standing Rules\n\n### Entries\n\nNothing.\n") == {"R-NO-ENTRIES"}
