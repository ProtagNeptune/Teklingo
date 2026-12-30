"""Rumantsch Simpel checks for Rumantsch Grischun."""

import re


CODE = "rm"
RULES_FILENAME = "RUMANTSCH-SIMPEL"

LEGAL_REVIEW = (
    ("accusà", "accusada", "sentenzià", "sentenziada"),
    "Controllai la funtauna, la resposta ed il stadi da la procedura.",
)

WORDS = [
    ("4", r"(?:ins di|i vegn ditg)(?=\s+ch(?:e\b|[’']))",
     "inditgai tgi che ha fatg l’affirmaziun"),
    ("6", r"(?:ha|han) (?:confessà|pretendì|pretais|fatg naufragi|fatg ina vieuta)|(?:è|èn) sa vant(?:à|ada|ads|adas)",
     "duvrai in verb neutral sche quest verb exprima in giudizi"),
    ("7", r"manzegnas?|tradiments?|scandals?|catastrofas?|uschenumn(?:à|ada|ads|adas)|finalmain",
     "dai il fatg u la cifra sche quest pled exprima in giudizi"),
    ("8", r"utilisar|approximativamain|dar l[’']entschatta a|igl è da remartgar(?=\s+ch(?:e\b|[’']))",
     "duvrai in pled dal mintgadi u stritgai la formula vida"),
    ("17", r"ti|i vegn supplitgà da",
     "As drizzai a la persuna che legia cun la furma da curtaschia «Vus»"),
]

ABBREVIATIONS = r"(?i:p\.\s*ex\.|euv\.|e\.\s*u\.\s*v\.|cf\.)"

MONTHS = (
    "schaner|favrer|mars|avrigl|matg|zercladur|fanadur|avust|"
    "settember|october|november|december"
)
DATES = [
    r"\b\d{1,2}([./-])\d{1,2}\1\d{4}\b",
    rf"\b\d{{1,2}}\.?\s+(?:da\s+|d[’'])?(?:{MONTHS})\s+\d{{4}}\b",
]

MESSAGES = (
    "remplazzai il punct e comma cun in punct",
    "evitai il stritg sco segn da punctuaziun. Scrivai duas frasas",
    "scrivai la furma cumpletta da l’abreviaziun",
    "scrivai la data en il format AAAA-MM-DD",
)
RANGE_MESSAGE = "scrivai la perioda per extens, sco «dal 2020 fin il 2024»"
ITALIC_NOTE = " (en cursiv. Sche quai è in titel, laschai alura la furma originala)"
SENTENCE_MESSAGE = "{count} pleds: dividai la frasa, nun che la precisiun pretendia insatge auter"  # rule 13
SUMMARY_MESSAGE = "Errurs: {errors}. Avertiments: {warnings}. Ina dumbraziun n’è nagin verdict."

GROUP_MESSAGE = "separai las gruppas da trais cifras cun in spazi senza sigl da lingia"
TYPOGRAPHY = {
    "quotes": "«»",
    "quote_message": "duvrai las virgulettas «…»",
    "quote_space_message": "laschai davent ils spazis entaifer las virgulettas",
    "decimal_message": "duvrai ina comma per decimals",
    "group_message": GROUP_MESSAGE,
    "group_min_digits": 5,
    "percent_message": "duvrai in spazi senza sigl da lingia avant %",
    "reference": (
        r"secziuns?|chapitels?|tabellas?|artitgels?|agiuntas?|puncts?|cifras?|"
        r"paginas?|figuras?|versiuns?|codes?|numers?(?:\s+da\s+referenza)?|"
        r"paragrafs?|alineas?|reglas?|lecziuns?|illustraziuns?|§"
    ),
    "list_join": r"e|ed|u",  # a reference word covers a list: 2.1 e 2.2
    "quantity": r"francs?|CHF|euros?|dollars?|milliuns?|milliardas?|pertschient",
}
QUOTE_PAIRS = {"«": "»", "“": "”", '"': '"'}

STRAIGHT_APOSTROPHE = re.compile(r"(?<=[^\W\d_])'(?=[^\W\d_])")
APOSTROPHE_GROUP = re.compile(r"(?<![\w.,/-])\d{1,3}(?:[’']\d{3})+(?:,\d+)?(?!\w|[.,/-]\d)")
ATTACHED_UNIT = re.compile(r"(?<!\w)\d+(?:,\d+)?(?:km|cm|mm|m|kg|mg|g|t|l|ha)\b(?![’'])")


def extra_checks(line, prose, add):
    for match in STRAIGHT_APOSTROPHE.finditer(prose):
        add("warning", "20", "duvrai l’apostrof tipografic (’)", prose, match)
    for match in APOSTROPHE_GROUP.finditer(prose):
        add("warning", "20", GROUP_MESSAGE, prose, match)
    for match in ATTACHED_UNIT.finditer(prose):
        add("warning", "20", "mettai in spazi senza sigl da lingia avant il simbol d’unitad", prose, match)


SELF_TESTS = {
    "good": [
        # Clock times, references in a list, codes and nested quotes (core options).
        'Tenor las secziuns 2.4 e 3.1 è il termin in urden.',
        "L’uffizi ha publitgà il rapport il 2024-03-12. En l’offerta approvada ha l’interpresa inditgà "
        "in cust da 24\u00a0000 francs. Il rapport inditgescha ina pendenza da 2,4\u00a0%.",
        "Tenor il rapport po il plan custar dapli. La ministra ha ditg ch’il plan possia custar dapli. "
        "Sche Vus avais il rapport, tramettai el a l’uffizi.",
        "La via è lunga 2,4\u00a0km. La distanza è da 8000\u00a0m ed il satg paisa 5\u00a0kg. "
        "La vischnanca ha avert la via il 2024.",
        "La secziun 2.4 renviescha a la tabella 1.2. L’onn 2024 stat en la tabella 3.125. "
        "Il code 12345 stat sin la pagina 1423. Il numer da referenza 54321 stat en ils artitgels 1.2 "
        "ed en il paragraf 4.2. Il satg paisa 2,4\u202fkg.",
        "È l’uffizi avert? L’aua è clera. In’exposiziun è averta. Quai è in apparat. "
        "L’uffizi ha publitgà il rapport. Il rapport è cumparì la saira. Cura ch’i plova, è la via bletscha.",
        "Il rapport citescha «Ins di ch’i saja in scandal; utilisar, p.ex., è permess a ti». "
        "Il rapport citescha «Ins di che la via saja serrada;\nfinalmain vegn ella averta».",
    ],
    "bad": [
        ("Ins di ch’il directur haja survegnì il rapport.", [("warning", "4")]),
        ("La presidenta ha confessà il sbagl.", [("warning", "6")]),
        ("L’interpresa è sa vantada d’in gudogn.", [("warning", "6")]),
        ("Il rapport descriva in scandal.", [("warning", "7")]),
        ("Vus pudais utilisar l’entrada.", [("warning", "8")]),
        ("Ti stos trametter il formular.", [("warning", "17")]),
        ("Il rapport è pront; la tabella è averta.", [("error", "16")]),
        ("Il rapport — ina curta survista — è pront.", [("error", "16")]),
        ("Il rapport cumpiglia la perioda 2020–2024.", [("warning", "16")]),
        ("Il rapport menziunescha p.ex. la via nova.", [("error", "16")]),
        ("Il rapport menziunescha vias, punts e.u.v.", [("error", "16")]),
        ("Il rapport menziunescha vias, punts euv.", [("error", "16")]),
        ("Per las cifras, cf. il rapport.", [("error", "16")]),
        ("La via è averta dapi il 12/03/2024.", [("warning", "18")]),
        ("La via è averta dapi l’emprim da matg. La punt è averta dapi ils 2 d’avrigl 2024.",
         [("warning", "18")]),
        ("La via è averta dapi il 12-03-2024.", [("warning", "18")]),
        ('Il rapport di "La via è averta".', [("warning", "20")]),
        ("Il rapport di « La via è averta ».", [("warning", "20")]),
        ("Il satg paisa 2.4 kg.", [("error", "20")]),
        ("Il plan custa 1.8 francs.", [("error", "20")]),
        ("Il rapport inditgescha 24000 francs.", [("warning", "20")]),
        ("Il rapport inditgescha 24 000 francs.", [("warning", "20")]),
        ("Il rapport inditgescha 24.000 francs.", [("warning", "20")]),
        ("Il rapport inditgescha 24’000 francs.", [("warning", "20")]),
        ("Il rapport inditgescha 24'000,50 francs.", [("warning", "20")]),
        ("Il rapport inditgescha 12%.", [("warning", "20")]),
        ("L'uffizi è avert.", [("warning", "20")]),
        ("La senda è lunga 8km.", [("warning", "20")]),
        (" ".join(["pled"] * 26) + ".", [("warning", "13")]),
    ],
}
