"""Gàidhlig Shìmplidh, following Gaelic Orthographic Conventions.

See rules/GAIDHLIG-SHIMPLIDH.md and SOURCES.md for the conventions.
"""

import re

CODE = "gd"
RULES_FILENAME = "GAIDHLIG-SHIMPLIDH"

LEGAL_REVIEW = (
    ("fo chasaid", "ciontach de", "chaidh a dhìteadh"),
    "Thoiribh sùil air an tùs, an fhreagairt agus ìre na cùise.",
)

WORDS = [
    ("4", r"thathar ag ràdh|a rèir (?:fathannan|na sgeòil)",
     "ainmichibh an tùs ma ghabhas an aithris a dhearbhadh"),
    ("6", r"dh[’']aidich|rinn\s+(?:[^\W\d_][^\s.!?;,]*\s+){1,4}bòst",
     "thoiribh sùil feuch a bheil an gnìomhair a’ cur beachd ris"),
    ("7", r"sgainneal|tàmailteach|mu dheireadh thall|dìreach(?=\s+\d)",
     "thoiribh sùil feuch a bheil am facal a’ toirt breith. Thoiribh am figear no an fhìrinn"),
    ("8", r"is fhiach a thoirt fa-near|dèanaibh feum de|cuiribh air chois",
     "thoiribh sùil feuch an gabh an aon rud a ràdh ann am faclan nas cumanta"),
    ("17", r"thu|thusa|leat|dhut|agad",
     "thoiribh sùil air an dòigh anns a bheil sibh a’ bruidhinn ris an leughadair. Cleachdaibh ‘sibh’ ann an teacsa don phoball"),
    ("19", r"cathair\s+falamh",
     "thoiribh sùil air an t-sèimheachadh. Sgrìobhaibh ‘cathair fhalamh’"),
]

ABBREVIATIONS = r"[mM]\.\s*[eE]\.|[mM][sS][aA][aA]\.?|[eE]\.\s*[gG]\.|[iI]\.\s*[eE]\.|[eE][tT][cC]\."

MONTHS = (
    r"fhaoilleach|faoilleach|ghearran|gearran|mhàrt|màrt|ghiblean|giblean|chèitean|cèitean"
    r"|ògmhios|iuchar|lùnastal|shultain|sultain|dhàmhair|dàmhair|shamhain|samhain"
    r"|dhùbhlachd|dùbhlachd"
)
DATES = [
    r"\b\d{1,2}([/.-])\d{1,2}\1\d{4}\b",
    r"\b\d{1,2}(?:d|na|ra|mh)?\s+(?:latha\s+)?(?:(?:dhen|den|de|an|am|a[’'])\s+)?(?:t-)?(?:" + MONTHS + r")\s+\d{4}\b",
]

MESSAGES = (
    "leth-cholon. Cuiribh puing an seo agus tòisichibh seantans ùr",
    "sgrìob eadar pàirtean de sheantans. Cleachdaibh dà sheantans no facal ceangail",
    "giorrachadh. Sgrìobhaibh an abairt slàn",
    "ceann-latha slàn. Cleachdaibh cruth ISO, mar 2025-03-12",
)
RANGE_MESSAGE = "sgrìobhaibh an dà chrìoch ann am faclan, mar ‘bho 2020 gu 2024’"
ITALIC_NOTE = " (ma tha e na thiotal, cumaibh an cruth a dh’fhoillsich am foillsichear)"
SENTENCE_MESSAGE = "{count} facal. Roinnibh an seantans, mura h-eil cruinneas ga iarraidh"  # rule 13
SUMMARY_MESSAGE = "Mearachdan: {errors}. Rabhaidhean: {warnings}. Chan e breith a th’ ann an cunntas."

REFERENCES = r"earrann|earrannan|clàr|clàran|caibideil|caibideilean|riaghailt|leasan|figear|dreach|duilleag|còd|àireamh"
UNIT_SYMBOLS = r"km|cm|mm|m|kg|mg|g|ha|l"
UNIT_WORDS = r"ch?ilemeatair(?:ean)?|mh?eatair(?:ean)?|liotair(?:ean)?|mh?illean(?:an)?"
COUNT_NOUNS = r"neach|daoine|taigh(?:ean)?|àite(?:achan)?|pròiseact(?:an)?"
DECIMAL_MESSAGE = "cleachdaibh puing dheicheach agus neoni ron phuing ma bhios feum air, mar 0.75"
GROUP_MESSAGE = "cuiribh cromag eadar buidhnean de thrì figearan ann an tomhas, mar 5,000"

TYPOGRAPHY = {
    "quotes": "“”",
    "quote_message": "cleachdaibh comharran-labhairt dùbailte mar seo “…”",
    "quote_space_message": "thoiribh air falbh am beàrn am broinn nan comharran-labhairt",
    "decimal_point": True,
    "decimal_message": DECIMAL_MESSAGE,
    "group_message": GROUP_MESSAGE,
    "percent_attached": True,
    "percent_message": "thoiribh air falbh am beàrn ro %, mar ann an 1.9%",
    "reference": REFERENCES,
    "quantity": UNIT_WORDS,
    "spelling": [
        (r"an\s+d[eéè]|an-d[eé]", "sgrìobhaibh ‘an-dè’ le tàthan agus stràc trom"),
        (r"an\s+t\s+(?:iarrtas|òran)", "cuiribh tàthan an dèidh t, mar ann an ‘an t-iarrtas’"),
    ],
}
QUOTE_PAIRS = {"“": "”", "«": "»"}

APOSTROPHES = [
    (r"(?<![\w-])(?:[abdm]|dh)'(?=[^\W\d_])|(?<![\w-])[abdm]'(?=\s+[^\W\d_])|(?<!\w)['‘]s(?=\s)",
     "cleachdaibh an t-asgair crom (’)"),
    (r"(?<![\w-])[abdm]’(?=[^\W\d_])|(?<!\w)’s(?=[^\W\d_])",
     "cuiribh beàrn às dèidh an asgair"),
    (r"(?<![\w-])dh[’']\s+(?=[^\W\d_])",
     "ceanglaibh dh’ ris an fhacal a leanas, mar ann an ‘dh’fhosgail’"),
]
APOSTROPHES = [(re.compile(pattern, re.I), message) for pattern, message in APOSTROPHES]

REFERENCE_BEFORE = re.compile(r"\b(?:" + REFERENCES + r")\s*[:#]?\s+$", re.I)
QUANTITY_AFTER = re.compile(
    r"\s*(?:%|(?:" + UNIT_SYMBOLS + r"|°C)\b(?![’'-])"
    r"|(?:o\s+)?(?:" + UNIT_WORDS + "|" + COUNT_NOUNS + r")\b(?![’'-]))",
    re.I,
)
NUMBER = re.compile(
    r"(?<![\w.,/:-])[−-]?(?:\d{1,3}(?:[ \t\u00a0\u2009\u202f]\d{3})+(?:\.\d+)?|\d+(?:[.,]\d+)*)"
    r"(?!\d|[.,/-]\d)"
)
GROUPED = re.compile(r"\d{1,3}(?:,\d{3})+")
LEADING_POINT = re.compile(r"(?<![\w.,/:-])[−-]?\.\d+(?!\d|[.,/-]\d)")
ATTACHED_UNIT = re.compile(r"(?<![\w.,/:-])\d+(?:[.,]\d+)*(?:" + UNIT_SYMBOLS + r")(?![\w’'-])")


def extra_checks(line, prose, add):
    for pattern, message in APOSTROPHES:
        for match in pattern.finditer(prose):
            add("warning", "20", message, prose, match)

    for match in NUMBER.finditer(prose):
        prefix = prose[:match.start()]
        if REFERENCE_BEFORE.search(prefix):
            continue
        if not (prefix.endswith("£") or QUANTITY_AFTER.match(prose, match.end())):
            continue
        integer, _, fraction = match.group().lstrip("−-").partition(".")
        if "," in fraction or "," in integer and not GROUPED.fullmatch(integer):
            add("warning", "20", DECIMAL_MESSAGE, prose, match)
        elif len(integer) >= 4 and "," not in integer:
            add("warning", "20", GROUP_MESSAGE, prose, match)

    for match in LEADING_POINT.finditer(prose):
        if prose[:match.start()].endswith("£") or QUANTITY_AFTER.match(prose, match.end()):
            add("warning", "20", DECIMAL_MESSAGE, prose, match)

    for match in ATTACHED_UNIT.finditer(prose):
        add("warning", "20", "cuiribh beàrn ron aonad, mar ann an 2.5 km", prose, match)


SELF_TESTS = {
    "good": [
        "Dh’fhosgail a’ chomhairle an talla air 2025-03-12. Feumaidh sibh am foirm a chur thugainn.",
        "A rèir na h-aithisg, dh’fhaodadh a’ chosgais èirigh. Tha i ag ràdh gum faodadh dàil a bhith air an obair.",
        "Chum an oifis clàr de 5,000 neach. Dh’èirich prìsean 1.9%. Bha a’ chosgais aig £1,500.50.",
        "Tha an t-slighe 2.5 km a dh’fhaid. Tha 2.5 cilemeatair romhainn. Tha cuideam de 0.125 kg ann.",
        "Ann an 2025, dh’atharraich a’ chomhairle earrann 4.3 agus clàr 2.1. Tha còd 5000 air an fhoirm.",
        "Bha ùine aig a’ bhuidhinn ann an 2025. Rinn i sgrùdadh o chionn dà mhìos.",
        "Tha bogsa falamh agus cathair fhalamh ann. Tha a’ chùis a’ dol air adhart.",
        "B’ e latha fuar a bh’ ann an-dè. ’S ann aig an t-òran a tha an t-ainm. Tha an cù aig an doras.",
        "Tha àirde, lèine, tìm, òran agus cù air liosta nam facal.",
        "Thuirt an neach-obrach, “Dh’aidich thu gur e sgainneal a bh’ ann; m.e. mu dheireadh thall.”",
        "Thuirt an neach-obrach, “Thathar ag ràdh gun\ndo dhùin an talla.” Tha an clàr air a’ bhalla.",
        "Thuirt an neach-obrach, “Tha ‘Falamh’ air a’ chlàr.” Tha an t-iarrtas deiseil.",
    ],
    "bad": [
        ("Thathar ag ràdh gun do dhùin an talla.", [("warning", "4")]),
        ("Dh’aidich am ministear gun robh mearachd ann.", [("warning", "6")]),
        ("Rinn a’ chompanaidh bòst mun phrothaid.", [("warning", "6")]),
        ("B’ e sgainneal a bh’ ann.", [("warning", "7")]),
        ("Is fhiach a thoirt fa-near gu bheil an talla fosgailte.", [("warning", "8")]),
        ("Feumaidh thu am foirm a chur thugainn.", [("warning", "17")]),
        ("Tha cathair falamh san talla.", [("warning", "19")]),
        ("Dhùin an talla; tha an doras glaiste.", [("error", "16")]),
        ("Dhùin an talla — air Diluain.", [("error", "16")]),
        ("Tha am plana a’ ruith bho 2020-2024.", [("warning", "16")]),
        ("Tha feum air fiosrachadh, m.e. ainm.", [("error", "16")]),
        ("Tha feum air ainm, seòladh, msaa.", [("error", "16")]),
        ("Tha feum air ainm, e.g. airson a’ chlàir.", [("error", "16")]),
        ("Tha feum air fios, i.e. ainm, seòladh, etc.", [("error", "16")]),
        ("Dhùin an talla air 12/03/2024.", [("warning", "18")]),
        ("Dhùin an talla air 12 dhen Mhàrt 2024.", [("warning", "18")]),
        ("Dhùin an talla air an 23mh latha den t-Sultain 2024.", [("warning", "18")]),
        ('Thuirt an neach-obrach, "Tha an talla fosgailte."', [("warning", "20")]),
        ("Thuirt an neach-obrach, “ Tha an talla fosgailte. ”", [("warning", "20")]),
        ("Dh’ fhosgail a’ chomhairle an talla.", [("warning", "20")]),
        ("Dh’fhosgail a’chomhairle an talla.", [("warning", "20")]),
        ("Dh'fhosgail a' chomhairle an talla.", [("warning", "20")]),
        ("‘S e seo an clàr.", [("warning", "20")]),
        ("Dh’fhosgail e an talla an dé.", [("warning", "20")]),
        ("Tha an t iarrtas deiseil.", [("warning", "20")]),
        ("Tha an t-slighe 2,5 cilemeatair a dh’fhaid.", [("warning", "20")]),
        ("Tha an t-slighe .75 km a dh’fhaid.", [("warning", "20")]),
        ("Thàinig 12 500 neach.", [("warning", "20")]),
        ("Bha a’ chosgais aig £5000.", [("warning", "20")]),
        ("Tha an t-slighe 2.5km a dh’fhaid.", [("warning", "20")]),
        ("Dh’èirich prìsean 1.9 %.", [("warning", "20")]),
        (" ".join(["facal"] * 26) + ".", [("warning", "13")]),
    ],
}
