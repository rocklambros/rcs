"""Tests for the slop_lint 1.11.0 additions. Version 1.11.0, owner Rock Lambros.

Run from the skill folder: python3 -m pytest -q tests

Every "fires" fixture is a span the drafter wrote in the A5 Thursday post of
2026-12-04. Every "quiet" fixture is Rock's own shipped edit of the same post,
pasted by him on 2026-12-04, so a rule that fires on it is wrong about his
voice. His typos ("laywer") stay as he sent them.
"""

from __future__ import annotations

import importlib
import sys
from pathlib import Path

import pytest

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))

lint = importlib.import_module("slop_lint")


def rule_ids(text: str, profile: str = "social") -> set[str]:
    return {f.rule for f in lint.lint(text, profile=profile)}


DRAFTED = (
    '"The agent went rogue" is the most expensive sentence you can put in an incident report.\n\n'
    "On December 2, two House Oversight subcommittees met to ask whether our laws are ready for "
    'an era when AI agents "can go rogue." The chair\'s Exhibit A was OpenAI\'s models breaking '
    "into Hugging Face.\n\n"
    'I\'m calling BS on that word, and the witnesses handed me the receipts. Neil Chilson, former '
    'CTO of the Federal Trade Commission, said it flat: "People designed the sandboxes, issued '
    'the credentials, set the objectives, and started and supervised the runs."\n\n'
    "Every one of those is a HUMAN decision with a name next to it.\n\n"
    'Rep. Maxwell Frost got it right: companies "cannot claim that their models are simply too '
    'strong or unpredictable to control." Hold your own shop to that. My read, and I\'m no '
    'lawyer: a report that says "the agent went rogue" is a written admission that you deployed '
    "something you couldn't control.\n\n"
    'Before your next incident report says "rogue," write down who authorized the agent.\n'
)

ROCK_SHIPPED = (
    '"The agent went rogue" is going to be  the most expensive sentence you can put in an '
    "incident report.\n\n\n"
    "On December 2, two House Oversight subcommittees met to ask whether our laws are ready for "
    'an era when AI agents "can go rogue."\n\n\n\n'
    "And, of course, the chair's Exhibit A was OpenAI's models breaking into Hugging Face.\n\n\n\n"
    '"Rogue" is BS, and two of the hearing\'s own witnesses laid out the human calls that allowed '
    "it to happen.\n\n\n\n"
    'Neil Chilson, former CTO of the Federal Trade Commission, said it plainly, "People designed '
    "the sandboxes, issued the credentials, set the objectives, and started and supervised the "
    'runs."\n\n\n\n'
    "Every one of those is a HUMAN decision!\n\n\n\n"
    '"Rogue" points the liability away from the people who made the decisions.\n\n\n\n'
    'Rep. Maxwell Frost when saying companies "cannot claim that their models are simply too '
    'strong or unpredictable to control."\n\n\n\n'
    "Hold your team accountable to that. Assign accountability to a human who owns each agent's "
    "authority before SHTF, and start every incident timeline at the moment someone granted "
    "access.\n\n\n\n"
    "I'm not a laywer, but I sure as hell think a report that says \"the agent went rogue\" is a "
    "written admission that you deployed something you couldn't control.\n"
)

NEW_RULES = {"H-COLON-SETUP", "H-SWAGGER-IDIOM", "H-GRADE-SPEAKER", "A-TAIL-CLOSER"}


def test_version() -> None:
    assert tuple(int(x) for x in lint.VERSION.split(".")) >= (1, 11, 0)


@pytest.mark.parametrize(
    "span, rule",
    [
        ('Neil Chilson said it flat: "People designed the sandboxes."', "H-COLON-SETUP"),
        ('Rep. Maxwell Frost got it right: companies "cannot claim" anything.', "H-COLON-SETUP"),
        ('My read, and I\'m no lawyer: a report that says "rogue" hurts you.', "H-COLON-SETUP"),
        ("I'm calling BS on that word, and the witnesses handed me the receipts.", "H-SWAGGER-IDIOM"),
        ('Neil Chilson said it flat: "People designed the sandboxes."', "H-SWAGGER-IDIOM"),
        ("Every one of those is a HUMAN decision with a name next to it.", "H-SWAGGER-IDIOM"),
        ('Rep. Maxwell Frost got it right: companies "cannot claim" anything.', "H-GRADE-SPEAKER"),
    ],
)
def test_drafted_spans_fire(span: str, rule: str) -> None:
    assert rule in rule_ids(span)


def test_drafted_post_fires_every_new_rule() -> None:
    assert NEW_RULES <= rule_ids(DRAFTED)


def test_rock_shipped_post_stays_quiet_on_new_rules() -> None:
    assert not (NEW_RULES & rule_ids(ROCK_SHIPPED))


def test_rep_title_is_not_a_sentence_break() -> None:
    ids = rule_ids(ROCK_SHIPPED)
    assert "A-TOPIC-LABEL" not in ids
    hits = [f for f in lint.lint(ROCK_SHIPPED, profile="social") if f.rule == "A-FRAGMENT-RUN"]
    assert not any(f.span.startswith("Rep.") for f in hits)


@pytest.mark.parametrize(
    "text",
    [
        # Rock's own phrase, named in the project prompt as fair heat.
        "Call BS on any vendor who says the agent went rogue.",
        "\"Rogue\" is BS, and two of the hearing's own witnesses laid out the human calls.",
        # He says this himself when he agrees with someone.
        "Nailed it. This is the exact wrong thing to do.",
        # Literal receipts in an expense email stay quiet on the email profile.
        "Please keep the receipts from the London trip for the Guild budget.",
    ],
)
def test_rock_lines_stay_quiet(text: str) -> None:
    profile = "email" if "receipts" in text else "social"
    assert not (NEW_RULES & rule_ids(text, profile))


def test_tail_closer_quiet_when_last_paragraph_is_a_statement() -> None:
    text = "First point here.\n\nSecond point here.\n\nThird point lands the argument.\n"
    assert "A-TAIL-CLOSER" not in rule_ids(text)


def test_tail_closer_needs_three_paragraphs() -> None:
    assert "A-TAIL-CLOSER" not in rule_ids("Short post.\n\nStop doing this.\n")
