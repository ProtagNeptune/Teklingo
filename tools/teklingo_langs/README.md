# Language modules for the linter

[The linter](../teklingo_lint.py) checks Simple English, Français Simple, Español Claro, Português Claro, Einfaches Deutsch and Italiano Chiaro itself. Each other language has one module here: `<code>.py`, where `<code>` is the edition's code, such as `sv.py` or `oc-provenc-grclass.py`. The linter loads every `.py` file in this folder. A module changes no other language.

## What a module defines

```python
CODE = "sv"                       # as in course/sv/ and README.sv.md
RULES_FILENAME = "SVENSKA-KLARSPRAK"  # rules/SVENSKA-KLARSPRAK.md, without .md

# Word lists, checked as warnings, case-insensitive, at word boundaries.
# (rule number, regex alternation, message in the language)
WORDS = [
    ("4", r"...", "..."),   # hearsay forms
    ("6", r"...", "..."),   # verbs that judge
    ("7", r"...", "..."),   # words that judge
    ("8", r"...", "..."),   # filler and formal words
    ("15", r"...", "..."),  # tense or aspect, if the rules file sets one
    ("17", r"...", "..."),  # forms of address the rules file excludes
]

# Abbreviations that rule 16 forbids, as one regex alternation: always errors.
# Case-sensitive: write [eE]tc\. to match both. None if there are none.
ABBREVIATIONS = r"[tT]\.\s*ex\.|[dD]\.\s*v\.\s*s\.|[eE]tc\."

# Dates that rule 18 replaces by YYYY-MM-DD: warnings, case-insensitive.
DATES = [r"\b\d{1,2}([/.])\d{1,2}\1\d{4}\b", r"\b\d{1,2}\s+(?:januari|...)\s+\d{4}\b"]

# Messages in the language: semicolon, dash, abbreviation, date.
# Set the semicolon message to None if ";" is not a semicolon (Greek).
MESSAGES = ("...", "...", "...", "...")
RANGE_MESSAGE = "..."             # for 2020–2024: write "from 2020 to 2024"
ITALIC_NOTE = " (...)"           # added to a finding in italics: "ignore it if this is a title"

# Rule 20 typography. Keys as in TYPOGRAPHY in the linter:
TYPOGRAPHY = {
    "quotes": "””",               # the first-level opening and closing marks
    "quote_message": "...",
    "quote_space_message": "...",
    "decimal_message": "...",     # a decimal point instead of a comma
    "group_message": "...",       # thousands written 40.000 or 40000
    "group_min_digits": 5,        # optional: group from 4 or 5 digits (default 5)
    "four_digits_message": "...", # optional: when 4 digits must not be grouped
    "year_before": r"...",        # optional, with group_min_digits 4: words before a year
    "percent_message": "...",     # the space before %
    "percent_attached": True,     # optional: % follows the number (2,4%); only a space before it is flagged
    "decimal_point": True,        # optional: the language writes 1.9 and 5,000 (Welsh); the core decimal and
                                  # thousands checks are off, so check numbers in extra_checks
    "spelling": [(r"...", "...")],  # optional: spellings to check, warnings
    "reference": r"...",          # words before a section number: avsnitt|kapitel|...
    "quantity": r"...",           # units and money words after a number: kronor|miljoner|...
}

# Optional. Quotes that can wrap onto the next line: opening mark -> closing marks.
QUOTE_PAIRS = {"”": "”"}

# Optional. Marks that end a sentence, for rule 13 (default ".!?"). Greek: ".!;".
SENTENCE_PUNCT = ".!?"


# Optional. Checks no key above covers. add(level, rule, message, text, match):
# level is "error" (a certain mistake) or "warning" (to check).
def extra_checks(line, prose, add):
    pass


# Run by --self-test. Each "good" text gives no finding at all. Each "bad"
# text gives at least the (level, rule) pairs listed.
SELF_TESTS = {
    "good": ["..."],
    "bad": [("...", [("warning", "4"), ("error", "16")])],
}
```

`line` is the line with code, links and HTML comments removed. `prose` is the same line with quoted text replaced by `_`, so word checks do not apply inside quotes. Both have the same length, so a match in one gives the right excerpt.

## Errors and warnings

An error is always a mistake: a semicolon, a dash used as punctuation, a listed abbreviation, a decimal point before a unit, and other rule-20 typography that is certain. Everything that depends on context is a warning. When unsure, make it a warning.

## Testing one module

The linter loads every module. While other modules are being written, set `TEKLINGO_ONLY=<code>` to load only yours:

```sh
TEKLINGO_ONLY=sv python3 tools/teklingo_lint.py --self-test
TEKLINGO_ONLY=sv python3 tools/teklingo_lint.py --lang sv README.sv.md rules/SVENSKA-KLARSPRAK.md course/sv/*.md
```

Two more optional `TYPOGRAPHY` keys:

- `"group_separator": "."` when the language groups thousands with a full stop (Danish and Dutch 40.000). The core then accepts dotted groups and leaves spaced groups to the module's `extra_checks`.
- `"not_decimal_after": r"uur"`: words after which a dotted number is not a decimal, such as a time (Dutch 14.00 uur).
