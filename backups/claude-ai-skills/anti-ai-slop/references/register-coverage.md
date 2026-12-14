# Voice Corrections Register: Linter Coverage

Version 1.3, owner Rock Lambros. Built November 6, 2026 against the register as fetched November 5, 2026 (112 entries, October 3 to November 5). slop_lint 1.6.0. Updated November 10, 2026 for slop_lint 1.7.0 (see "1.7.0 Additions") and December 1, 2026 for slop_lint 1.10.0 (see "1.10.0 Additions").

This file maps every register entry to the rule that now catches it, or says why no regex can. Names of clients and colleagues are left out on purpose, because the harness-engineering repo that backs this skill up is public. Read the register itself for the full entry.

## Summary

64 of the 112 entries carry at least one span a rule can see. Eight of those were already covered before 1.6.0 (praise labels, closers, A-SMOOTH, A-FRAGMENT-RUN, A-TOPIC-LABEL, and paste vocabulary). The other 56 are new in 1.6.0. The remaining 48 entries are judgment calls about stance, heat, audience, or facts, and a regex that tried to catch them would fire on Rock's own sentences. Those stay with the read-back pass and with Rock.

Most register entries say "slop_lint returned HARD 0." That was true because the rule did not exist, and in a smaller share because the session overrode an ADVISORY finding. The disposition rule in anti-ai-slop 1.9 and coffee-peer-voice 1.17 closes the second gap: every ADVISORY finding gets a printed line saying fixed or kept and why.

## New HARD Rules

| Rule | Register entries | What it catches |
|---|---|---|
| H-POINTER | 2026-11-05 slack | "Details are on the PR" pointer sentences |
| H-DELIVERABLE-LABEL | 2026-10-06 slack, 2026-10-29 slack, 2026-10-31 email | "Two sentences you can use as they stand," "good w/ the shape," "a check folks can take home" |
| H-DISCLAIMER | 2026-10-31 email | A volunteered "I'll keep X and any product pitch out" |
| H-LANDED | 2026-10-31 email | "the tabletop landed" and other talk-shaped nouns that landed or resonated |
| H-PERF-HEDGE | 2026-10-09 email, 2026-10-24 blog | "so I'm biased, but," "discount my enthusiasm," "hype it anyway," plus the coffee-peer-voice 1.6 list |
| H-TOPIC-CLAUSE | 2026-10-13 comment, 2026-10-23 post, 2026-10-14 post, 2026-11-02 blog rewrite | Any sentence opening "On <noun phrase>," with temporal openers and "On prem" exempt |
| H-POINTBACK | 2026-10-29 slack, 2026-10-22 comment, 2026-10-06 slack | "the last thing I want your read on," "I'd underline one line," "X is the one I'd drop" |
| H-COUNTDOWN | 2026-10-16 slack | "54 days left of the ninety" |
| H-BOARD-SPEND | 2026-10-16 post | Any board approving a purchase, tool, or spend |
| H-PAIRED-CONTRAST | 2026-10-14 post | "makes you feel better and tells your board nothing," "gives comfort, not assurance" |
| H-VAGUE-SOURCE | coffee-peer-voice rule, never linted before | "a recent study" with no publisher, "a company I know" |
| H-ENGAGEMENT-BAIT | 2026-10-19 slack | "Thoughts?" and comment prompts as the last line of a post |
| H-THROAT additions | 2026-10-16 slack, 2026-10-09 post | "There are two ways this goes," "starting here:" setups, "Here's the kicker," "The catch?" |
| H-CONNECTOR additions | 2026-11-02 blog paste | "Interestingly," "Crucially," "Importantly," "Notably," "Essentially," |
| H-PRAISE-LABEL additions | 2026-10-13 comment, 2026-11-02 post paste, 2026-10-09 meme | "is exactly the phrase," "doesn't shy away from," "I respect the honesty" |
| H-VOCAB addition | 2026-10-30 post paste | "unveiled" |
| H-SHAPE-ROADMAP, H-SHAPE-RECAP, H-SHAPE-ERA | SlopShape core values | "In this post, we'll," "In short," "built for a slower era," "future-proof," "in an era of" |

## New ADVISORY Rules

| Rule | Register entries | What it catches |
|---|---|---|
| A-XREF | 2026-11-05 slack, 2026-10-07 email | "items 2 and 3," "ask 6," "see above" |
| A-HEDGE-STACK | 2026-10-31 slack | "I imagine it would," "would likely" |
| A-FIRSTPERSON-CLAIM | 2026-10-30 email, 2026-10-26 comment (twice), 2026-10-24 blog (twice), 2026-10-03 rant | First person actions and feelings that need Rock's confirmation |
| A-ROCK-TERM | 2026-10-14 email | "on premises" for "on prem" |
| A-PEER-IMPERATIVE | 2026-10-14 email | "Name, send him" style orders to peers |
| A-NO-OBJECT | 2026-10-11 blog, 2026-10-09 post | "I'd want to see more," "nobody knows." |
| A-COLON-LIST | 2026-10-04 blog | A colon followed by an inline list |
| A-STAGED-REVEAL | 2026-10-22 comment, 2026-10-04 blog | "is already written down," "had it right the whole time" |
| A-GENERALIZATION | 2026-10-09 post | "Every time X, we Y" on one case |
| A-NOUN-LABEL | 2026-10-22 comment, 2026-10-16 slack | "That read is," "The cheap one is" |
| A-CLICHE additions | 2026-10-09 rant (twice), 2026-10-04 blog (three), 2026-10-14 comment | "whose badge it wore," "the same hop," "the attacker's column," "back there" |
| A-CLEFT addition | 2026-10-23 post | "What decided this week was dumber." |
| A-VOCAB additions | 2026-11-02, 2026-10-31, 2026-10-30 pastes, 2026-10-31 slack | demonstrates, emphasized, essentially, honestly, clearly, definitively, explicitly, conspicuously, brilliant, "we're aligned," "big picture" |
| A-ASKS-UNLISTED | 2026-10-07 email, 2026-10-31 slack (third hit) | Three or more asks in prose with no numbered list |
| A-LENGTH | 2026-10-07 email, 2026-10-12 slack | Email or chat over 400 words, a post over 300 |
| A-ACRONYM | 2026-10-30 post (twice), 2026-10-11 blog, 2026-10-09 rant, 2026-10-04 blog | An acronym used before it is spelled out |
| A-CODE-IN-SOCIAL | 2026-10-26 comment | File names and snake_case identifiers in a social post |
| A-REPORT-NO-LINK | 2026-10-09 rant | A post that mentions a report and carries no link |
| A-CLOSING-QUESTION | 2026-10-19 slack | A generic engagement question as the last line of a post |
| A-INITIAL-CONJ | 2026-11-02 blog paste, 2026-10-31 post paste | Sentences opening with And, But, Or, Yet, or Nor ("So" passes) |
| A-SYNONYM-CYCLE | 2026-10-04 blog | tries, attempts, and runs rotated for one unit |
| A-BURSTINESS, A-PARA-UNIFORM | 2026-10-29 course answers | Metronomic sentence lengths and same-skeleton paragraphs |
| A-DO-X-AND-Y | coffee-peer-voice 1.6 rule, never linted before | "Drop it silently and every rate is wrong." |
| A-SHAPE-* and A-SHAPE-MODAL | SlopShape core values | Roadmap openings, recap closings, closings that restate the opening, legacy-versus-modern contrasts, no date, institutional voice, no route out |

## 1.7.0 Additions (November 10, 2026)

| Rule | Register entries | What it catches |
|---|---|---|
| H-AGREE-RAMP | 2026-11-10 linkedin comment and reply brief, 2026-11-04 x reply (stance line replaced) | "Agreed, and," "Agreed on X," "Agreed that" as the hinge into a sentence |
| H-AGREE-REPEAT | 2026-11-10 linkedin comment and reply brief | A second agreement opener ("Agreed," "Yep," "100%") in one social batch |
| H-RANK-PICK | 2026-11-10 linkedin comment and reply brief | "X is the one I'd put first," "the part I'd keep," "is the bigger story," with any verb |

The stance row below still counts the 2026-11-04 x reply entry, because its judgment (don't open on a challenge when Rock agrees with the post) still needs a reader. These rules catch the template that entry produced by accident.

## Not Lintable

These 48 entries record a judgment a regex cannot make without firing on Rock's own writing. The read-back pass in coffee-peer-voice owns them.

| Kind | Count | Register entries |
|---|---|---|
| Stance and heat (agree before adding an angle, hype at Rock's size, rant level, scorched earth memes, owning a mistake bluntly) | 25 | 2026-11-04 x reply, 2026-10-31 slack, 2026-10-30 meme, 2026-10-23 post (two), 2026-10-14 post, 2026-10-14 comment, 2026-10-11 blog, 2026-10-09 post (two), 2026-10-09 rant (three), 2026-10-09 meme, 2026-10-09 email, 2026-10-04 blog, 2026-10-03 rant (nine) |
| Audience and argument (who is in the room, each bullet carries its ask, tie each paragraph to the post's line, name the specific thing) | 11 | 2026-11-02 blog, 2026-11-01 chat, 2026-10-22 slack, 2026-10-19 slack, 2026-10-16 post, 2026-10-14 email, 2026-10-14 comment, 2026-10-09 post, 2026-10-09 email, 2026-10-04 blog (two) |
| Facts and source fidelity (names, roles, access, scope of a source, tools Rock actually runs) | 7 | 2026-11-01 slack, 2026-10-22 slack, 2026-10-20 slack, 2026-10-14 email, 2026-10-12 email, 2026-10-04 blog (two) |
| Beats Rock adds himself and the skill must never invent | 4 | 2026-10-09 post, 2026-10-04 blog (two), 2026-10-03 rant |
| Report formats owned by another skill | 1 | 2026-10-12 slack (the acs-weekly-status header line) |

## 1.8.0 Additions

Added November 14, 2026 with anti-ai-slop 1.15.

| Rule | Register entries | What it catches |
|---|---|---|
| H-JARGON-STACK | 2026-11-14 x reply (R04 Dinosn) | Two or more code names in one sentence on `social` and `email`, three on `blog` and `formal`: file paths, dotfiles, config keys, camelCase and snake_case names, CLI flags, function calls, backticked code |
| A-JARGON | 2026-11-14 x reply (R04 Dinosn), 2026-11-13 linkedin post (LOPA, CapLite) as the family | A single code name, kept only when the same sentence says what it does |

The LOPA and CapLite entries carried terms of art in ordinary words ("utility," "automate the trip"), which no regex can tell from plain English. They stay with the read-back pass and coffee-peer-voice's "Untranslated names and terms of art" rule.

## 1.9.0 Additions

Added November 15, 2026 with anti-ai-slop 1.16.

| Rule | Register entries | What it catches |
|---|---|---|
| H-ORDER-QUESTION | 2026-11-15 blog (Blog 1, disjointed pair) | An order followed by a bare question of eight words or fewer, no link word. HARD on `blog` and `formal`, A-ORDER-QUESTION on `social` and `email` |
| H-LABEL-NOUN | 2026-11-15 blog (Blog 1, series setup) | "it's a construction" and its kin |
| A-LABEL-NOUN | 2026-11-15 blog (Blog 1, series setup) | "the executor," "the enforcer," "argue the transfer," "the schema" |
| A-PRONOUN-REACH | 2026-11-15 blog (Blog 1, flow sweep) | "I wouldn't sign without it." after a long sentence, and a paragraph opening "If nobody ever set it," |
| A-TACKED-CAVEAT | 2026-11-15 blog (Blog 1, flow sweep) | "None of this measures how often attacks happen." with no link word |
| A-COLD-TERM | 2026-11-15 blog (Blog 1, flow sweep) | "A pin proves less than people want it to." opening on a term the paragraph before never used |
| A-WORLD-FRAME | 2026-11-15 blog (Blog 1, flow sweep) | "in this new AI-driven world" |

A term named in one sentence and defined in the next ("call one version of this underspecification. The same training process can...") stays with the read-back pass, because a regex can't tell a definition from the next point.

## 1.10.0 Additions

Added December 1, 2026 with anti-ai-slop 1.18, from the register entries of November 16 to 30 (archive page "Voice Corrections Register Archive, October 3 to November 30, 2026"). Every rule fires on its entry's drafted span and stays quiet on Rock's own text, and the tests in `tests/test_slop_lint_1_10.py` pin both.

| Rule | Register entries | What it catches |
|---|---|---|
| H-PERF-HEDGE addition | 2026-11-27 newsletter (Issue 64) | "weigh my take" |
| A-SELF-SUPERLATIVE | 2026-10-24 blog (twice) | "The part I'm proudest of" |
| A-ADMITS | 2026-11-27 newsletter (Issue 64) | "The briefing admits" |
| H-BARE-REF, A-BARE-REF | 2026-11-10 slack (three entries) | An issue, PR, or section number with no title in parentheses at first mention. HARD on `email` and `formal` |
| A-COLD-OPEN | 2026-11-22 blog, 2026-11-30 x rant | An opening sentence that points at something no earlier word introduced. Off with `--comment` |
| `--comment` | 2026-11-09 linkedin comment (twice), 2026-11-18 linkedin comment | A-COMMENT-LENGTH over 800 characters, H-COMMENT-CAP over 1,250, A-PARA-CHARS for blocks that look the same size |
| `--require`, `--forbid` | 2026-11-16 linkedin post (four entries), 2026-11-02 blog, 2026-11-06 linkedin post | A term the brief requires in the first sentence or bars from the draft |
| `--register` | the 1.0 register as a whole | More than 15 open entries, missing fields, an unlabeled fix, a Lesson over two sentences, session narrative |

Dropped on the quiet test: "per @handle" (Rock kept "per @step_security" in his own reply of 2026-11-13). Not built: a stance "I" count (2026-11-20, a BlogBot target) and a bare-count check (2026-11-16), because neither can tell Rock's own lines from the drafter's.

## slop_lint 1.11.0

Added December 4, 2026 with anti-ai-slop 1.19, from Rock's own shipped edit of the A5 Thursday post (register entries of 2026-12-04, "A5 Thursday, rogue AI agents hearing"). Every rule fires on the drafted span and stays quiet on his shipped text, and `tests/test_slop_lint_1_11.py` pins both.

| Rule | Register entries | What it catches |
|---|---|---|
| H-COLON-SETUP | 2026-12-04 linkedin post (A5, Rock's edit) | "said it flat:", "got it right:", "My read, and I'm no lawyer:". HARD on `blog`, `social`, `email`, `formal` |
| H-SWAGGER-IDIOM | 2026-12-04 linkedin post (A5, flagged and edited) | "handed me the receipts," "said it flat," "with a name next to it". HARD on `blog`, `social`, `formal` |
| H-GRADE-SPEAKER | 2026-12-04 linkedin post (A5, Rock's edit) | "got it right," "said it best" about someone the post quotes. HARD on `social` |
| A-TAIL-CLOSER | 2026-12-04 linkedin post (A5, Rock's edit) | A one-sentence imperative paragraph after the post already ended |
| Abbreviation fix | 2026-12-04 linkedin post (A5, Rock's shipped text) | "Rep.", "Sen.", "Gov." and other titles no longer end a sentence |

Kept out on the quiet test: "Call BS" (his phrase), "Nailed it" (his agreement reaction), and literal receipts in mail.
