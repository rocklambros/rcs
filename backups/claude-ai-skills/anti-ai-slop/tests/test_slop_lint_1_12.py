"""Tests for the slop_lint 1.12.0 additions. Version 1.12.0, owner Rock Lambros.

Run from the skill folder: python3 -m pytest -q tests

Rock's rules of 2026-12-13: no placeholders and no conditional constructions in
drafts written in his voice. Every "fires" fixture is a shape he banned. Every
"quiet" fixture is his own December 2, 2026 rewrite of an X rant, so a new rule
that fires on it is wrong about his voice.
"""

from __future__ import annotations

import importlib
import sys
from pathlib import Path

import pytest

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))

lint = importlib.import_module("slop_lint")

NEW_RULES = {"H-OPEN-ASK", "H-CONDITIONAL", "H-WHEN-FRAME", "H-DO-X-AND-Y"}


def hard(text: str, profile: str = "social") -> set[str]:
    return {f.rule for f in lint.lint(text, profile=profile) if f.severity == lint.HARD}


def test_version() -> None:
    assert lint.VERSION == "1.12.0"


@pytest.mark.parametrize(
    "span, rule",
    [
        ("If an agent can read a secret, it stopped being a secret.", "H-CONDITIONAL"),
        ("Patch it, even if the vendor says it's fine.", "H-CONDITIONAL"),
        ("Unless admins can turn it off, keep agents away.", "H-CONDITIONAL"),
        ("Assuming the vendor ships on time, you have a week.", "H-CONDITIONAL"),
        ("You're fine as long as nobody clones the repo.", "H-CONDITIONAL"),
        ("Rotate the keys whenever a server leaves isolation.", "H-CONDITIONAL"),
        ("Check the config, otherwise the backdoor comes back.", "H-CONDITIONAL"),
        ("Keep a spare key in case the vault locks.", "H-CONDITIONAL"),
        ("When the patch lands, rotate the keys.", "H-WHEN-FRAME"),
        ("Once a box is rebuilt, the rules come back with it.", "H-WHEN-FRAME"),
        ("The day you ship it, somebody pops it.", "H-WHEN-FRAME"),
        ("Drop it silently and every rate is wrong.", "H-DO-X-AND-Y"),
        ("The outage hit [ROCK: which vendor?] hard.", "H-OPEN-ASK"),
    ],
)
def test_new_rules_fire(span: str, rule: str) -> None:
    assert rule in hard(span)


@pytest.mark.parametrize("profile", ["blog", "social", "email", "formal"])
def test_conditional_is_hard_on_every_voice_profile(profile: str) -> None:
    assert "H-CONDITIONAL" in hard("If you scan it, you find it.", profile)


def test_technical_and_casual_profiles_skip_the_conditionals() -> None:
    text = "If the flag is set, the parser skips the header."
    assert "H-CONDITIONAL" not in hard(text, "technical")
    assert "H-CONDITIONAL" not in hard(text, "casual")


def test_quoted_material_is_masked() -> None:
    text = 'The vendor wrote "if you see this, call us" on the page.'
    assert "H-CONDITIONAL" not in hard(text)


def test_should_you_counts_only_at_sentence_start() -> None:
    assert "H-CONDITIONAL" in hard("Should you need help, call the vendor.")
    assert "H-CONDITIONAL" not in hard("Nobody attaches PDFs here. Neither should you.")


def test_mid_sentence_past_when_passes() -> None:
    text = "Huntress saw the hosts get hit again when they left isolation."
    assert "H-WHEN-FRAME" not in hard(text)


def test_his_measured_email_closer_now_fires() -> None:
    # coffee-peer-voice measured "Let me know if you need anything." in his
    # mail. His 2026-12-13 rule bans "if" in his drafts, and x_draft_gate 1.0.1
    # blocks it, so the linter matches the gate. Rock can exempt it later.
    assert "H-CONDITIONAL" in hard("Let me know if you need anything.", "email")


GOLD = [
    "I don't get why we are so damned obsessed over whether or not AI ran an attack. Per Microsoft, "
    "an attack linked to the AI autonomous offensive framework CyberStrikeAI broke into an internet "
    "provider and it pulled a database login from the provider's web app config and reached "
    "subscriber records. Don't freaking talk to me about AI attackers this... AI attackers that... "
    "until you fix fundamental issues like this. Worry about the how, not the who!",
    "Finding bugs stopped being the hard part a while ago. OpenAI and AWS are handing hospitals, "
    "banks, and utilities credits to point a cyber model at their code. Awesome! Great! That all "
    "gets added to a 5lb bag that already has 10lbs of shit in it. Who's funding the resources "
    "required to clear that out even WITH AI help??? Bank of America brought on about 1,000 "
    "contractors to deal w/ that backlog after they first got access to Mythos. Most of you "
    "reading this DON'T have BofA-level resources to throw at this. Go look at the @cloudsa "
    "VulnOps model for help.",
    "Saying yes to v1 of an agent package shouldn't also cover v2. Docker's agent sandbox let it. "
    "The next update could send your API key to any server and it would look like normal activity "
    "in your logs.\n\nDocker fixed it. Now check how your other agent tools remember a 'yes'.",
]


@pytest.mark.parametrize("text", GOLD)
def test_rocks_own_rewrites_stay_quiet(text: str) -> None:
    assert not (hard(text) & NEW_RULES)
