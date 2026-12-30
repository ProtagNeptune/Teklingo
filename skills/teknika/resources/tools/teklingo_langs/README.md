# Language modules for the linter

[The linter](../teklingo_lint.py) checks Simple English, Français Simple, Español Claro, Português Claro, Einfaches Deutsch and Italiano Chiaro itself. Each other language has one module here: `<code>.py`, where `<code>` is the edition's code, such as `sv.py` or `oc-provenc-grclass.py`. The linter loads every `.py` file in this folder. A module changes no other language.

## What a module defines

```python
CODE = "sv"                       # as in course/sv/ and README.sv.md
RULES_FILENAME = "KLAR-SVENSKA"  # the rules file KLAR-SVENSKA.md, without .md

# Optional literal phrases for --legal and the local warning. Use whole words.
LEGAL_REVIEW = (
    ("åtalad för", "dömd för"),
    "Kontrollera källan, svaret och hur långt ärendet har kommit.",
)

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
SENTENCE_MESSAGE = "{count} ..."  # rule 13: "{count} words: split the sentence, unless accuracy needs it"
SUMMARY_MESSAGE = "...: {errors}. ...: {warnings}. ..."  # "N error(s), M warning(s). A count is not a verdict."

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
    "decimal_point": True,        # optional: the language writes 1.9 and 5,000 (Welsh); the module deals
                                  # with decimals and digit grouping in extra_checks
    "spelling": [(r"...", "...")],  # optional: spellings to check, warnings
    "reference": r"...",          # words before a section number: avsnitt|kapitel|...
    "list_join": r"...",          # optional: words that join a list after a reference word: och|eller
    "reference_after": r"...",    # optional: words after a number that make it a code: kodea
    "quantity": r"...",           # units and money words after a number: kronor|miljoner|...
    "time_after": r"...",         # optional: words after a clock time: uur|h
    "time_before": r"...",        # optional: words before a clock time: klockan|kl\.
    "time_from": r"...",          # optional: words before a range of clock times: från|mellan
    "time_to": r"...",            # optional: words between the two times of a range: till|och
    "not_decimal_after": r"...",  # optional: section words after a number: \.\s+pont\w*
    "number_exempt": r"...",      # optional: patterns the shared number checks skip: phone numbers
    "en_dash_level": "warning",   # optional: a spaced en dash ( – ) is a warning, not an error
    "decimal_unit_level": "warning",  # optional: a decimal point before a unit is a warning, not an error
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

The linter masks double quotation marks in `prose` (`«…»`, `„…“`, `“…”`, `»…«`, `"…"`, and `”…”` when `"quotes"` has two equal marks). It also masks the single marks `‘…’`, `‚…‘` and `‹…›` (`›…‹` when `"quotes"` is `»«`). A quote inside a quote is part of it: `„… „…“ …“`, `„… ’…‘ …“`. A single mark opens a quote at a word start and closes it at a word end. The apostrophe in O’Brien stays inside the word. At a word boundary, an apostrophe can look like a closing mark. The checks for possessives and elisions such as `parents’` and `jista’` are approximate. Use `QUOTE_PAIRS` to specify which quotations may continue on another line of the same paragraph. For rule 13, a sentence also ends after a closing mark of any of these styles (`.«`, `.’`).

## Messages

`SENTENCE_MESSAGE` and `SUMMARY_MESSAGE` are optional. Without them, the linter writes these lines in English. Use the same register as the module's other messages, and keep them short. `SENTENCE_MESSAGE` contains `{count}`, the number of words. `SUMMARY_MESSAGE` contains `{errors}` and `{warnings}`. In a language with several plural forms, write a label and a colon ("Greške: {errors}"), so that the number does not need to agree with a noun. The linter prints the summary line in the language given with `--lang`. Without `--lang`, the files can be in several languages, so the summary line is in English.

## Errors and warnings

Reserve errors for certain mistakes. Use a warning when the guide permits a form, when context matters or when the check is uncertain. Severity settings below cover semicolons, spaced en dashes and decimal points before units.

## Testing one module

Run these commands from the root of the Teklingo repository. The linter loads every module. While other modules are being written, set `TEKLINGO_ONLY=<code>` to load only yours:

```sh
TEKLINGO_ONLY=sv python3 skills/teknika/resources/tools/teklingo_lint.py --self-test
TEKLINGO_ONLY=sv python3 skills/teknika/resources/tools/teklingo_lint.py --lang sv README.sv.md skills/teknika/resources/rules/KLAR-SVENSKA.md "course/sv/*.md"
```

## Optional `TYPOGRAPHY` keys for numbers

- `"group_separator": "."` when the language groups thousands with a full stop (Danish and Dutch 40.000). The core then accepts dotted groups and leaves spaced groups to the module's `extra_checks`.
- `"list_join"`: the words that join numbers in a list, such as `r"og|eða"`. A reference word then covers every number of the list: in "köflum 2.1 og 2.2", both numbers are references. Commas and dashes always join. A number before a unit is still checked: in "Artikel 3 und 4.5 Millionen", 4.5 is a quantity.
- `"reference_after"`: words after a number that make it a code or a reference, such as `r"(?:posta-)?kode\w*"` (Basque 20018 kodea). The number then gets no decimal or grouping finding. The pattern is case-insensitive. Use `number_exempt` for whole addresses or telephone numbers.
- With `"decimal_point": True`, the module handles decimals and digit grouping. The shared clock, reference and number exemptions do not run for these checks. The module must handle any exceptions in `extra_checks`.
- Clock times. A clock time is H.MM or HH.MM, with minutes from 00 to 59. A lone "h" can also mark a duration. For "1.50 h" to count as a clock time, give a time word before it or use a range.
  - `"time_after"`: words after a clock time (Dutch `r"uur"`: 14.00 uur).
  - `"time_before"`: words before a clock time (Norwegian `r"kl\.|klokka|klokken"`: kl. 8.30).
  - `"time_to"`: words between the two times of a range (Dutch `r"tot|en"`). A dash always joins a range. Both times of "van 9.30 tot 11.00 uur" and "pulksten 8.00 līdz 16.00" are skipped.
  - `"time_from"`: words before a range of clock times (Czech `r"od"`). With `time_to`, both times of "od 8.00 do 16.00" are skipped, even without a time word. A range followed by a unit is a quantity: "od 1.20 do 2.50 zł" is checked.
  - A clock time with no time word ("kjem fram 09.05") stays a warning. A person decides.
- `"not_decimal_after"`: section words after a number, for the languages that put them there (Hungarian `r"\.\s+(?:pont\w*|fejezet\w*)"`: a 4.3. pont). Only the decimal check skips the number. For clock times, use the time keys above.
- `"number_exempt"`: a regex. The shared number checks (decimals, groups, four-digit quantities) skip every number inside a match. The Dutch module lists phone numbers (06 12345678) this way. The module's own `extra_checks` still see the number.

## Severity for one language

Some language guides allow forms that Teklingo asks writers to avoid. These keys lower the error to a warning for one language. The rule still teaches the same thing.

- `"semicolon_level": "warning"` keeps the recommendation to split the sentence when a local guide permits semicolons, as in Faroese and Latvian.
- `"en_dash_level": "warning"`: a spaced en dash (` – `) used as punctuation is a warning. Swedish sets it, because *Myndigheternas skrivregler* (§ 13.8.1) allows an en dash around a clause. An em dash and a spaced hyphen stay errors.
- `"decimal_unit_level": "warning"`: a decimal point before a unit (1.5 kg) is a warning. Catalan sets it, because the University of Barcelona's style guide allows a decimal point where a system cannot write a comma.
