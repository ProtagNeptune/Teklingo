"""Teklingo checks for Plain Scots."""

import re


CODE = "sco"
RULES_FILENAME = "PLAIN-SCOTS"

LEGAL_REVIEW = (
    ("accused o", "chairged wi", "convictit o", "guilty o"),
    "Check the soorce, the reply an the stage o the case.",
)

WORDS = [
    ("4", r"supposedly|allegedly|reportedly|folk say that",
     "check wha says this an name the soorce"),
    ("6", r"admittit|admitted|bragg(?:ed|it)|failed|made a u-turn",
     "check if a neutral verb like “said” wad keep the meanin"),
    ("7", r"scandals?|shamefu(?:l)?|at lang last|ocht but a success|only(?=\s+\d)",
     "check if the words add a judgement an gie the fact or figure"),
    ("8", r"utilis(?:e[ds]?|in|ing)|commenc(?:e[ds]?|in|ing)|approximately"
     r"|in order tae|subsequently|facilitat(?:e[ds]?|in|ing)"
     r"|significant|crucial|it is worth notin that",
     "try everyday words or leave the phrase oot if it adds naething"),
    ("17", r"applicants are required tae|the applicant is required tae",
     "use “ye” if ye are speakin tae the reader"),
]

ABBREVIATIONS = r"[eE]\.\s*[gG]\.|[iI]\.\s*[eE]\.|[eE][tT][cC]\."

MONTHS = (
    r"januar(?:y)?|jennewarie|februar(?:y)?|mairch|merch|march|april(?:e)?"
    r"|may|mey|june|juin|july|julie|august|septem(?:b|m)er|october|november|december"
)
DATES = [
    r"\b\d{1,2}([/.-])\d{1,2}\1\d{4}\b",
    rf"\b\d{{1,2}}(?:st|nd|rd|th)?\s+(?:{MONTHS})\s+\d{{4}}\b",
    rf"\b(?:{MONTHS})\s+\d{{1,2}}(?:st|nd|rd|th)?,?\s+\d{{4}}\b",
]

MESSAGES = (
    "pit a full stop or a joinin word in place o the semicolon",
    "use a full stop or a joinin word in place o the dash",
    "write the words in full",
    "use YYYY-MM-DD for a full date",
)
RANGE_MESSAGE = "write the range in full, like “frae 2020 tae 2024”"
ITALIC_NOTE = " (in italics. Leave the words as thay are if it is a title.)"
SENTENCE_MESSAGE = "{count} words: brak the sentence in twa, unless accuracy needs it"  # rule 13
SUMMARY_MESSAGE = "Errors: {errors}. Warnins: {warnings}. A coont isnae a verdict."

REFERENCE = r"chapter|code|figure|lesson|line|page|pairt|point|rule|section|table|version"
UNITS = r"km|cm|mm|kg|mg|ml|kWh"
QUANTITY = (
    UNITS + r"|m|g|l|litres?|metres?|kilometres?|grams?|kilograms?|poonds?|pounds?"
    r"|million|billion|tickets?|hooses?|gates?|places?|visits?|folk|days?"
)

TYPOGRAPHY = {
    "quotes": "“”",
    "quote_message": "use double quotes “…” for a quote",
    "quote_space_message": "pit the quote merks next tae the words",
    "decimal_point": True,
    "percent_attached": True,
    "percent_message": "pit % next tae the figure",
    "reference": REFERENCE,
    "quantity": QUANTITY,
}
QUOTE_PAIRS = {"“": "”"}

NUMBER_START = r"(?<![\w.,/-])[-−]?"
NUMBER_END = r"(?!\d|[.,/-]\d)"
COMMA_DECIMAL = re.compile(NUMBER_START + r"\d+(?:,\d{3})*,\d{1,2}" + NUMBER_END)
UNGROUPED_QUANTITY = re.compile(
    NUMBER_START + r"(?:\d{4,}|\d{1,3}(?:[ \u00a0\u2009\u202f]\d{3})+)(?:\.\d+)?" + NUMBER_END
)
ATTACHED_UNIT = re.compile(
    NUMBER_START + r"\d+(?:,\d{3})*(?:[.,]\d+)?(?:" + UNITS + r")(?![\w’'])"
)
QUANTITY_AFTER = re.compile(r"\s*(?:%|(?:" + QUANTITY + r")\b(?![’']))", re.I)
REFERENCE_BEFORE = re.compile(r"\b(?:" + REFERENCE + r"|year)\s+$", re.I)
STRAIGHT_APOSTROPHE = re.compile(r"(?<=[^\W\d_])'(?=[^\W\d_])")


def extra_checks(line, prose, add):
    for pattern, message in (
        (COMMA_DECIMAL, "use a point if this is a decimal"),
        (UNGROUPED_QUANTITY, "group the digits in threes wi commas if this is a quantity"),
    ):
        for match in pattern.finditer(prose):
            before = prose[:match.start()]
            if REFERENCE_BEFORE.search(before):
                continue
            if before.endswith(("£", "€", "$")) or QUANTITY_AFTER.match(prose, match.end()):
                add("warning", "20", message, prose, match)
    for match in ATTACHED_UNIT.finditer(prose):
        add("warning", "20", "leave a space afore the unit", prose, match)
    for match in STRAIGHT_APOSTROPHE.finditer(prose):
        add("warning", "20", "use a curved apostrophe (’) in yer ain words", prose, match)


SELF_TESTS = {
    "good": [
        "The chair said “I supposedly admittit that it wis a scandal; etc.”",
        "The board wrote “It supposedly\nfailed at lang last; etc.” The report is ready.",
        "The report says the path micht shut if the burn rises. The cost could rise by aboot 2.5%.",
        "The path is 2.4 km lang. The bag weighs 1.8 kg. The log shows 1.5 litres.",
        "The meter shows 1,740.5 kWh. The ticket log counts 5,200 visits an gies a total o £15,600.",
        "In 2025 the cooncil opened the gate. The log gies the date as 2025-02-11.",
        "See section 3.2, table 2.1, figure 1400 an code 5000.",
        "Ye’ll find the warden’s map at the café. Thae hooses are aw open. Bring yer copy wi ye.",
        "A Scots quote can read “The copy says ‘Open’.” The auld text uses the letter ȝ.",
        "The log says 2025. It lists 10 km, 10 m o railin an 2.5 kg o lime.",
    ],
    "bad": [
        ("The driver supposedly got the letter.", [("warning", "4")]),
        ("The chair admittit there wis a gap.", [("warning", "6")]),
        ("The gates opened at lang last.", [("warning", "7")]),
        ("The crew can utilise the tool.", [("warning", "8")]),
        ("Applicants are required tae send the form.", [("warning", "17")]),
        ("The gate is shut; the path is clear.", [("error", "16")]),
        ("The path — a mile lang — is open.", [("error", "16")]),
        ("See e.g. the leet o places.", [("error", "16")]),
        ("Twa places are open, i.e. the hall an the yard.", [("error", "16")]),
        ("The hall, the yard, etc. are open.", [("error", "16")]),
        ("The scheme ran in 2020–2024.", [("warning", "16")]),
        ("The gate opened on 11/02/2025.", [("warning", "18")]),
        ("The gate opened on 11 Februar 2025.", [("warning", "18")]),
        ("The gate opened on February 11, 2025.", [("warning", "18")]),
        ('The notice says "Open".', [("warning", "20")]),
        ("The notice says “ Open ”.", [("warning", "20")]),
        ("The path is 2,4 km lang.", [("warning", "20")]),
        ("The path is 2.4km lang.", [("warning", "20")]),
        ("The log gies 5800 visits.", [("warning", "20")]),
        ("The log gies 12 400 visits.", [("warning", "20")]),
        ("The fee wis £1200.", [("warning", "20")]),
        ("The count rose by 2.5 %.", [("warning", "20")]),
        ("Ye'll find the map in the café.", [("warning", "20")]),
    ],
}
