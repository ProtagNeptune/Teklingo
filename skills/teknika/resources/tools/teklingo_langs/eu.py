"""Euskara Argia (euskara batua) for the Teklingo linter.

Word checks follow rules/EUSKARA-ARGIA.md and IVAP's plain-language guidance.
Typography follows Euskaltzaindia's EBO rules 197, 202 and 203. In ordinary
Basque prose the percent sign precedes the number. The shared check for
percent signs after numbers therefore gives advice on placement as well.
"""

import re

CODE = "eu"
RULES_FILENAME = "EUSKARA-ARGIA"

LEGAL_REVIEW = (
    ("akusatu dute", "kondenatu dute", "errudun"),
    "Egiaztatu iturria, erantzuna eta prozeduraren fasea.",
)

WORDS = [
    (
        "4",
        r"omen|antza\s+denez|dirudienez|esaten\s+denez",
        "egiaztatu nork dioen eta aipatu iturria",
    ),
    (
        "6",
        r"harrotu|aitortu|porrot\s+egin",
        "begiratu aditzak baloraziorik eransten duen",
    ),
    (
        "7",
        r"eskandalu\w*|hondamendi\w*|lotsagarri\w*|azkenean|soilik(?=\s+[%\d])",
        "eman gertakaria edo datua baloraziorik gabe",
    ),
    (
        "8",
        r"hasiera\s+eman|ordainketa\s+egin|berrikuspenari\s+ekin|aipatzekoa\s+da",
        "bilatu aditz edo esapide arruntago bat",
    ),
    (
        "15",
        r"(?:19|20)\d{2}(?:an|ean)\s+(?:ireki|onartu|argitaratu)\s+(?:du|dute|da|dira)",
        "egiaztatu denbora. Amaitutako gertakari datatuetarako, erabili, oro har, lehenaldi burutua",
    ),
    (
        "17",
        r"berori|berorrek|berorri|eskatzaile(?:ak|ek)\s+(?:\w+\s+){0,4}?behar\s+du(?:te)?",
        "irakurleari ari bazara, erabili zuka",
    ),
]

ABBREVIATIONS = r"[aA]dib\.|[hH]\.\s*[dD]\.|[eE]tab\.|[eE]\.\s*[aA]\."

MONTHS = "urtarril|otsail|martxo|apiril|maiatz|ekain|uztail|abuztu|irail|urri|azaro|abendu"
DATE_ENDING = r"(?:[a-z]+)?\b"
DATES = [
    r"\b\d{1,2}([./-])\d{1,2}\1\d{4}" + DATE_ENDING,
    r"\b\d{4}([./])\d{1,2}\1\d{1,2}" + DATE_ENDING,
    r"\b\d{4}(?:e?ko)\s+(?:" + MONTHS + r")(?:aren|ak)\s+\d{1,2}" + DATE_ENDING,
]

MESSAGES = (
    "banatu esaldia bitan puntu eta komaren ordez",
    "berrikusi marra. Esaldiko tartekia bada, erabili puntua",
    "idatzi esapidea osorik",
    "data osoa bada, erabili UUUU-HH-EE formatua",
)
RANGE_MESSAGE = "begiratu tartea hitzez argiago geratzen den. Adibidez, «2020tik 2024ra»"
ITALIC_NOTE = " (letra etzanez. Izenburua bada, utzi bere horretan)"
SENTENCE_MESSAGE = "{count} hitz. Banatu esaldia, zehaztasunak bestela eskatzen ez badu"  # rule 13
SUMMARY_MESSAGE = "Akatsak: {errors}. Abisuak: {warnings}. Zenbaketa bat ez da epaia."

PERCENT_PLACEMENT = "testu arruntean, jarri % aurretik zuriune banaezinarekin (% 32)"
PERCENT_SPACE = "jarri zuriune banaezina % ikurraren ondoren (% 32)"
NUMBER_CASE_MESSAGE = "lotu kasu-marka zifrari zuzenean (2024an, % 32ko)"
UNIT_SPACE_MESSAGE = "jarri zuriune banaezina zenbakiaren eta unitate-sinboloaren artean (1,5 kg)"
DECIMAL_MESSAGE = "erabili koma dezimaletan (1,9)"

TYPOGRAPHY = {
    "quotes": "«»",
    "quote_message": "lehen mailako aipuan, erabili «…»",
    "quote_space_message": "kendu komatxoen barruko zuriuneak",
    "decimal_message": DECIMAL_MESSAGE,
    "group_message": "berrikusi kopurua. Erabili 5000 eta 40 000 bezalako formak",
    "group_min_digits": 5,
    "percent_message": PERCENT_PLACEMENT,
    "reference": r"atal(?:a|ak)?|kapitulu(?:a|ak)?|artikulu(?:a|ak)?|taula(?:k)?|irudi(?:a|ak)?"
    r"|arau(?:a|ak)?|ikasgai(?:a|ak)?|alde(?:a|ak)?|orri(?:a|ak)?|orrialde(?:a|ak)?"
    r"|kode(?:a|ak)?|kode\s+postal(?:a|ak)?|posta-kode(?:a|ak)?|bertsio(?:a|ak)?|eranskin(?:a|ak)?|puntu(?:a|ak)?|zenbaki(?:a|ak)?",
    "not_decimal_after": r"atal\w*|kapitulu\w*|artikulu\w*|taula\w*|irudi\w*|eranskin\w*|bertsio\w*",
    # A code before its label: 20018 kodea, 48001 posta-kodea.
    "reference_after": r"(?:posta-)?kode(?:a|ak|an|ko)?|kode\s+postal(?:a|ak)?",
    "list_join": r"eta|edo",  # a reference word covers a list: 2.1 eta 2.2
    "quantity": r"euro\w*|dolar\w*|milioi\w*|mila|tona\w*|metro\w*|kilometro\w*"
    r"|kilogramo\w*|gramo\w*|litro\w*|lagun\w*|etxebizitza\w*|lanpostu\w*|biztanle\w*",
}

QUOTE_PAIRS = {"«": "»", "“": "”"}

# The shared spacing check looks to the left of %. Check prefix spacing here.
BAD_PREFIX_SPACE = re.compile(r"%(?![\u00a0\u202f]\d)[^\S\n]*\d")
SUFFIX_PERCENT_NBSP = re.compile(r"(?<=\d)[\u00a0\u202f]+%(?!\w)")
# Before a known quantity, the core already reports unambiguous decimals.
# For a prefix percentage, it cannot infer the unit from the text on the right.
PERCENT_DECIMAL = re.compile(r"%[^\S\n]*\d+\.\d{1,2}(?!\d|[.,/-]\d)")
NUMBER_CASE = re.compile(
    r"(?:\b(?:19|20)\d{2}(?:-\d{2}-\d{2})?|%[^\S\n]*\d+(?:,\d+)?)"
    r"[-'’](?:an|ean|ko|eko|tik|etik|ra|era|k|ek|ri|i)\b",
    re.I,
)
UNIT_SPACE = re.compile(
    r"(?<=\d)[ \t\u2009]*(?:km|cm|mm|kg|mg|g|ha|m|l)(?!\w)"
)
UNIT_CASE = re.compile(r"(?<=\d)[\u00a0\u202f ](?:km|cm|mm|kg|mg|g|ha|m|l)(?:ko|eko|an|ean|tik|etik)\b")
LEGACY_APOSTROPHE = re.compile(r"\b(?:hau|hori|hura|zu|gu)['’]re\b", re.I)
OPENING_MARK = re.compile(r"[¿¡]")


def extra_checks(line, prose, add):
    for pattern, rule, message in (
        (BAD_PREFIX_SPACE, "20", PERCENT_SPACE),
        (SUFFIX_PERCENT_NBSP, "20", PERCENT_PLACEMENT),
        (NUMBER_CASE, "19", NUMBER_CASE_MESSAGE),
        (UNIT_SPACE, "20", UNIT_SPACE_MESSAGE),
        (UNIT_CASE, "19", "lotu kasu-marka unitatearen sinboloari marratxoz (8 km-ko)"),
        (LEGACY_APOSTROPHE, "20", "idatzi hitzak osorik euskarazko testu arruntean (hau ere)"),
        (OPENING_MARK, "20", "jarri galdera-marka edo harridura-marka amaieran"),
    ):
        for match in pattern.finditer(prose):
            add("warning", rule, message, prose, match)
    for match in PERCENT_DECIMAL.finditer(prose):
        add("error", "20", DECIMAL_MESSAGE, prose, match)


SELF_TESTS = {
    "good": [
        # Clock times, references in a list, codes and nested quotes (core options).
        'Bidali eskaera 20018 kodea duen bulegora.',
        "Udalak plana 2024-03-12an onartu zuen. 2025eko txostenak % 1,9ko igoera jaso zuen.",
        "Txostenaren arabera, lanak garestitu daitezke. Baliteke plana luzatzea. Euria egiten badu, itxita egon daiteke.",
        "Txostenak dio «Porrot egin genuen; etab.». Udalak «Ez da eskandalua\neta plana hasi omen da» idatzi zuen.",
        "Txostenak dio «Etiketa “Aukera ‘Onartua’” da». Kopurua 2.3 atalean ageri da.",
        "Zer dio oharrak? «¿Está abierto?» dio. Ongi etorri!",
        "Taula 1.2 da, eta atala 4.3. Kodea 5000 da. Kontua 08:15ean ireki zuen bulegoak.",
        "Kode postala 20018 da. Posta-kodea 48001 da.",
        "Erosi 1,5 kg arroz. Bideak 8 km ditu. Mapak 10 km-ko beste bide bat erakusten du.",
        "Udalak 5000 lagun zenbatu zituen 2024an. Txostenak 40 000 euroko gastua jaso zuen.",
        "Andereñoak agur t'erdi idatzi zuen. Fitxategiak Zoë D’Arcy eta Ana D'Arcy izenak ditu.",
        "Erantzun hiru eskaera onartuei. Kontu bat behar duzu. Irakurri fitxategia.",
    ],
    "bad": [
        ("Plana bukatu omen da.", [("warning", "4")]),
        ("Antza denez, plana bukatu da.", [("warning", "4")]),
        ("Arduradunak porrot egin zuen.", [("warning", "6")]),
        ("Arduradunak akatsa aitortu zuen.", [("warning", "6")]),
        ("Azkenean, 300 lagun etorri ziren.", [("warning", "7")]),
        ("Soilik 300 lagun etorri ziren.", [("warning", "7")]),
        ("Hondamendia izan zen.", [("warning", "7")]),
        ("Aipatzekoa da udalak lana bukatu duela.", [("warning", "8")]),
        ("Udalak hasiera eman zion lanari.", [("warning", "8")]),
        ("Gobernuak 2024an onartu du plana.", [("warning", "15")]),
        ("Eskatzaileek inprimakia bidali behar dute.", [("warning", "17")]),
        ("Berorrek sinatu behar du.", [("warning", "17")]),
        ("Plana bukatu da; udalak plana sinatu du.", [("error", "16")]),
        ("Plana — udalaren plana — onartu dute.", [("error", "16")]),
        ("Idatzi, adib. izena.", [("error", "16")]),
        ("Liburuak, txostenak, etab.", [("error", "16")]),
        ("Liburuak, txostenak, e. a.", [("error", "16")]),
        ("Plana 2020-2024 aldian erabili zuten.", [("warning", "16")]),
        ("Udalak 12/03/2024an sinatu zuen plana.", [("warning", "18")]),
        ("Udalak 2024/03/12an sinatu zuen plana.", [("warning", "18")]),
        ("Udalak 2024ko martxoaren 12an sinatu zuen plana.", [("warning", "18")]),
        ("Txostenak \"Prest dago\" dio.", [("warning", "20")]),
        ("Txostenak « Prest dago » dio.", [("warning", "20")]),
        ("¿Zer dio oharrak? ¡Ongi etorri!", [("warning", "20")]),
        ("Errepideak 1.5 km ditu.", [("error", "20")]),
        ("Errepideak 1.5 milioi euro balio du.", [("error", "20")]),
        ("Helburua % 1.9koa da.", [("error", "20")]),
        ("Udalak 40.000 euro eman zituen.", [("warning", "20")]),
        ("Udalak 40 000 euro eman zituen.", [("warning", "20")]),
        ("Helburua %32 da.", [("warning", "20")]),
        ("Helburua % 32 da.", [("warning", "20")]),
        ("Helburua 32% da.", [("warning", "20")]),
        ("Helburua 32 % da.", [("warning", "20")]),
        ("Udalak plana 2024-an onartu zuen.", [("warning", "19")]),
        ("Udalak % 32-ko helburua ezarri zuen.", [("warning", "19")]),
        ("Udalak % 32'ko helburua ezarri zuen.", [("warning", "19")]),
        ("Errepideak 1,5km ditu.", [("warning", "20")]),
        ("Errepideak 1,5 km ditu.", [("warning", "20")]),
        ("Udalak 8 kmko bidea ireki zuen.", [("warning", "19")]),
        ("Hau’re idatzi du.", [("warning", "20")]),
        (" ".join(["hitz"] * 26) + ".", [("warning", "13")]),
    ],
}
