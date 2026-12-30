"""Breton (Brezhoneg Sklaer) language module for the Teklingo linter."""

import re

CODE = "br"
RULES_FILENAME = "BREZHONEG-SKLAER"

LEGAL_REVIEW = (
    ("tamallet", "kondaonet"),
    "Gwiriit ar vammenn, ar respont ha stad an afer.",
)

WORDS = [
    (
        "4",
        r"hervez\s+ar\s+(?:b|v)rud|lavaret\s+e\s+vez\s+(?:e[zx]?|hag-eñ)",
        "gwiriit ar fed ha menegit ar vammenn",
    ),
    (
        "6",
        r"anzav(?:as|et)?|en\s+em\s+(?:m|v)eul(?:iñ|as|et)",
        "gwiriit hag-eñ e ro ar verb ur varnadenn",
    ),
    (
        "7",
        r"skandal(?:où)?|(?:g)?wallreuz(?:ioù)?|a-benn\s+ar\s+fin|nemet(?=\s+\d)",
        "gwiriit hag-eñ e ro ar ger ur varnadenn",
    ),
    (
        "8",
        r"gant\s+ar\s+pal\s+da|(?:k|g)emer(?:as|et)?\s+an\s+diviz"
        r"|talout\s+a\s+ra\s+ar\s+boan\s+lavarout",
        "klaskit ur ger boutin pe un droienn verroc’h",
    ),
    (
        "17",
        r"(?:an\s+implijer|an\s+den\s+a\s+ra\s+ar\s+goulenn)\s+a\s+rank",
        "ma komzit ouzh al lenner, grit gant stummoù c’hwi",
    ),
]

ABBREVIATIONS = r"[hH]\.\s*[aA]\."

MONTHS = (
    r"genver|c['’ʼ]hwevrer|meurzh|ebrel|mae|mezheven|gouere|eost|gwengolo|here|du|kerzu"
)
DATES = [
    r"\b\d{1,2}([/.\-])\d{1,2}\1\d{4}\b",
    r"\b\d{1,2}(?:añ|vet)?\s+(?:a\s+viz\s+|miz\s+)?(?:" + MONTHS + r")\s+\d{4}\b",
]

MESSAGES = (
    "lakait ur pik e-lec’h ar pik-skej",
    "implijit ur pik pe ur ger e-lec’h ar varrennig",
    "skrivit an droienn en he fezh",
    "implijit ar stumm YYYY-MM-DD evit un deiziad klok",
)
RANGE_MESSAGE = "skrivit ar mare en e bezh, da skouer eus 2020 betek 2024"
ITALIC_NOTE = " (e lizherennoù stouet. Lezit an evezhiad a-gostez ma’z eo un titl)"
SENTENCE_MESSAGE = "{count} ger: rannit ar frazenn, nemet ma c’houlenn ar resisted he dalc’hen"  # rule 13
SUMMARY_MESSAGE = "Fazioù: {errors}. Evezhiadoù: {warnings}. Ur gont n’eo ket ur varnedigezh."

TYPOGRAPHY = {
    "quotes": "«»",
    "quote_message": "skrivit an arroudenn etre «…»",
    "quote_space_message": "tennit an esaouennoù diabarzh en arroudenn",
    "decimal_message": "implijit ur skej en niver dekrannel",
    "group_message": "strollit ar sifroù dre dri gant un esaouenn na droc’h ket al linenn",
    "group_min_digits": 4,
    "year_before": r"e|en|eus|abaoe|betek|e-pad|ar\s+bloaz|ar\s+bloavezh",
    "percent_message": "lakait un esaouenn na droc’h ket al linenn dirak %",
    # «ha» is also "and": in "4.2 ha 4.3" the core would read it as hectares.
    "not_decimal_after": r"ha(?=\s+\d)",
    "spelling": [
        (
            r"gand|evid|bloawezh",
            "gwiriit ar stumm e peurunvan (gant, evit, bloavezh)",
        ),
        (r"[^\W\d_]+'[^\W\d_]+", "implijit ar skrab ’"),
    ],
    "reference": (
        r"(?:d|t|z)aolenn(?:où)?|rann(?:où)?|reolenn(?:où)?|pajenn(?:où)?"
        r"|kentel(?:ioù)?|gentel(?:ioù)?|niverenn(?:où)?|kod(?:où)?|skouer(?:ioù)?"
    ),
    "list_join": r"ha|hag|pe",  # a reference word covers a list: 2.1 ha 2.2
    "quantity": r"euro(?:ioù)?|vilion|milion|(?:t|d)onenn(?:où)?|den|hentad|plas|kWh|kW",
}

QUOTE_PAIRS = {"«": "»", "“": "”"}

SPLIT_DIGRAPH = re.compile(r"c(?:[ \t]+['’ʼ][ \t]*|['’ʼ][ \t]+)h", re.I)
UNIT_WITHOUT_NBSP = re.compile(
    r"(?<![\w/])\d+(?:,\d+)?[ \t\u2009]*(?:kWh|kW|km|cm|mm|m|kg|mg|g|t|l)(?![\w'’ʼ])"
)


def extra_checks(line, prose, add):
    for match in SPLIT_DIGRAPH.finditer(prose):
        add("warning", "20", "skrivit c’h hep esaouenn", prose, match)
    for match in UNIT_WITHOUT_NBSP.finditer(prose):
        add("warning", "20", "gwiriit an esaouenn na droc’h ket al linenn dirak an unanenn", prose, match)


SELF_TESTS = {
    "good": [
        "Kuzul ar gumun a sinas an emglev d’an 2025-03-12. Kasit ho koulenn e 2025.",
        "Hervez an danevell e c’hallfe ar raktres koustout muioc’h ma kresk ar prizioù.",
        "Skrivet eo «Hervez ar brud e voe ur skandal; h.a.» war ar follenn.",
        "Ar skrid a lavar «Hervez ar brud\ne voe graet ur gwallreuz».",
        "Ar ger «“Digor” eo» zo er roll.",
        "Ar c’harr a zoug 2,5 donenn. Muzuliet eo un hentad 2,5\u00a0km hirder.",
        "En danevell ez eus 5\u00a0000 den, da lavaret eo 2,5\u00a0% eus an dud.",
        "Reolennoù 19 ha 20. Staliet eo bet 2 daol ha 3 bank.",
        "E 2025 e voe embannet taolenn 4.2. Ar sifr zo er rann 2.4 hag er gentel 12.",
        "Taolenn 5000 zo el levr. Ar sifr zo er rann 3.2 eus an danevell.",
        "D’ar gêr e fell deoc’h skrivañ e brezhoneg. E Breizh e vez graet gant cʼh ha ñ.",
        "KÊR ha HAÑV zo e penn ar roll. Ar gador zo er sal.",
        "Da c’hortoz ur respont, lennit an eil rann. Gallout a rit gortoz amañ.",
    ],
    "bad": [
        ("Hervez ar brud e voe serret ar pont.", [("warning", "4")]),
        ("Ar rener a anzavas ar fazi.", [("warning", "6")]),
        ("Ne voe degemeret nemet 30 den.", [("warning", "7")]),
        ("Mont a reas d’ar sal gant ar pal da selaou.", [("warning", "8")]),
        ("An den a ra ar goulenn a rank kas ar furmskrid.", [("warning", "17")]),
        ("Digoret eo ar pont; digoret eo ar sal.", [("error", "16")]),
        ("Ar pont — hag ar sal — zo digor.", [("error", "16")]),
        ("Degemeret e voe tud eus ar gumun, h.a.", [("error", "16")]),
        ("Digor eo bet etre 2020–2024.", [("warning", "16")]),
        ("Digoret e voe ar sal d’an 12/03/2024.", [("warning", "18")]),
        ("Digoret e voe ar sal d’an 12 a viz Meurzh 2024.", [("warning", "18")]),
        ('Ar skrid a lavar "digor".', [("warning", "20")]),
        ("Ar skrid a lavar « digor ».", [("warning", "20")]),
        ("Ar c’harr a ra 2.5\u00a0km.", [("error", "20")]),
        ("Ar c’harr a ra 2.5.", [("warning", "20")]),
        ("Gwerzhet e voe 2.5 ha douar.", [("error", "20")]),
        ("Lennit 4.2 ha 4.3 a-raok ar gentel.", [("warning", "20")]),
        ("Hervez an danevell e oa 20.000 den.", [("warning", "20")]),
        ("Hervez an danevell e oa 5000 den.", [("warning", "20")]),
        ("Hervez an danevell e oa 5 000 den.", [("warning", "20")]),
        ("Hervez an danevell e oa 2,5% eus an dud.", [("warning", "20")]),
        ("D'ar gêr emañ.", [("warning", "20")]),
        ("Evid skrivañ e kemerit ur follenn.", [("warning", "20")]),
        ("Skrivit c’ hoazh ur frazenn.", [("warning", "20")]),
        ("Muzuliet eo un hentad 2,5km hirder.", [("warning", "20")]),
        ("Muzuliet eo un hentad 2,5 km hirder.", [("warning", "20")]),
        (" ".join(["ger"] * 26) + ".", [("warning", "13")]),
    ],
}
