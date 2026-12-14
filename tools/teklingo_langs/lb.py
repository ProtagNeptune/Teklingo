"""Kloert Lëtzebuergesch: standard written Luxembourgish (lb).

The rules and examples are in rules/KLOERT-LETZEBUERGESCH.md. The ZLS
easy-reading guide informs the wording. The ZLS/CPLL orthography covers
final n (§6), loanwords (§7), address (§8.7.4) and punctuation (§10).
See .handoff/lb.md for sources and the limits of the checks.
"""

import re

CODE = "lb"
RULES_FILENAME = "KLOERT-LETZEBUERGESCH"

LEGAL_REVIEW = (
    ("ugeklot", "verurteelt", "schëlleg"),
    "Préift d’Quell, d’Äntwert an de Stand vun der Prozedur.",
)

WORDS = [
    (
        "4", r"anscheinend|angee?blech(?:e[nrstm]?)?|et\s+heescht,?\s+(?:datt|dass)",
        "Préift, ob d’Ausso eng Quell huet. Nennt d’Quell oder loosst d’Ausso ewech.",
    ),
    (
        "6", r"behaapt(?:en)?|zouginn|gebretzt|versot",
        "Préift, ob d’Verb eng Bewäertung bäifüügt. Benotzt zum Beispill „huet gesot“.",
    ),
    (
        "7", r"skandal(?:er|en?)?|schändlech(?:e[nrstm]?)?|sougenannt(?:e[nrstm]?)?|endlech"
             r"|nëmmen?(?=\s+\d)|rekord(?:er|en?)?",
        "Préift, ob d’Wuert eppes bewäert. Nennt de Fakt oder gitt d’Zuel mat hirer Quell.",
    ),
    (
        "8", r"mam\s+zil,?\s+fir|eng\s+ännerung\s+vu(?:n|m)?\b[^.!?]{1,50}\bvirhuelen"
             r"|et\s+ass\s+ervirzehiewen,?\s+(?:datt|dass)|bedeitend(?:e[nrstm]?)?",
        "Préift, ob Dir eng Alldagsform benotze kënnt.",
    ),
    (
        "17", r"du\s+(?:bass|brauchs|däerfs|hues|kanns|muss|solls|wëlls)|dech",
        "Benotzt „Dir“ an „Iech“, wann Dir d’Lieser uschwätzt.",
    ),
    (
        "19", r"den\s+(?:bericht|formulaire|plang|rapport)|de\s+(?:dossier|text)",
        "Préift den n nom éischte Laut vum nächste Wuert. Schreift „de Plang“ an „den Dossier“.",
    ),
]

ABBREVIATIONS = r"(?:[zZ]\.\s*[bB]\.|[dD]\.\s*[hH]\.|[ëË]\.\s*[aA]\.|[aA][sS][wW]\.)"

MONTHS = "januar|februar|mäerz|abrëll|mee|juni|juli|august|september|oktober|november|dezember"
DATES = [
    r"\b\d{1,2}([./-])\d{1,2}\1\d{4}\b",
    r"\b\d{1,2}\.?\s+(?:" + MONTHS + r")\s+\d{4}\b",
]

MESSAGES = (
    "Ersetzt de Stréchpunkt duerch e Punkt oder e Wuert, dat de Lien weist.",
    "Ersetzt de Gedankestréch duerch e Punkt oder e Wuert, dat de Lien weist.",
    "Schreift den Ausdrock aus, zum Beispill „zum Beispill“ oder „dat heescht“.",
    "Schreift de kompletten Datum am Format JJJJ-MM-DD.",
)
RANGE_MESSAGE = "Schreift den Zäitraum aus, zum Beispill „vun 2020 bis 2024“."
ITALIC_NOTE = " (Wann dat en Titel ass, behalt d’Originalform.)"
SENTENCE_MESSAGE = "De Saz huet {count} Wierder. Deelt en op, ausser d’Genauegkeet verlaangt en esou."  # rule 13
SUMMARY_MESSAGE = "Feeler: {errors}. Warnungen: {warnings}. Eng Zuel ass keen Uerteel."

TYPOGRAPHY = {
    "quotes": "„“",
    "quote_message": "Benotzt dës Gänseféisercher. „…“",
    "quote_space_message": "Loosst de Sputt bannent de Gänseféisercher ewech.",
    "decimal_message": "Schreift Dezimalzuele mat engem Komma (1,9).",
    # The ZLS permits a space, a full stop and ungrouped digits. The core
    # accepts dotted and spaced groups with this option and advises on 5+ digits.
    "group_separator": ".",
    "group_message": "Préift, ob d’Zuel mat Gruppen aus dräi Ziffere méi liicht ze liesen ass (40 000 oder 40.000).",
    "percent_message": "Setzt e Sputt ouni Zeilenëmbroch virum Prozentzeechen (1,9 %).",
    "spelling": [
        (r"\w+['´]\w+|['´][nt]", "Benotzt den typografeschen Apostroph (’), ewéi an „d’Ufro“."),
        (r"[dsz]’[ \t]+\w+", "Schreift d’Wuert direkt nom Apostroph (d’Ufro, z’änneren)."),
    ],
    "reference": r"abschnitt(?:er)?|artikel|kapitel|paragraf(?:en)?|punkt(?:en)?|reegel(?:en)?"
                 r"|lektioun(?:en)?|versioun(?:en)?|tabell(?:en)?|säit(?:en)?|annex(?:en)?"
                 r"|dossier(?:en)?|code(?:n)?|nummer(?:en)?|postleitzuel|§",
    "list_join": r"an|oder|bis",  # a reference word covers a list: 2.1 an 2.2
    "quantity": r"liter|meter|kilometer|kilogramm|gramm|zentimeter|euro|cent|prozent"
                r"|millioun(?:en)?|milliard(?:en)?|tonn(?:en)?|dollar",
    # Clock times (H.MM, HH.MM): a time word after or before them, or a range.
    "time_after": r"auer",
    "time_from": r"vun|tëscht",
    "time_to": r"bis|an",
}

QUOTE_PAIRS = {"„": "“”"}

PUNCTUATION_SPACE = re.compile(r"(?<=[^\W_])[ \t\u00a0\u202f]+(?=[!?])")
UNIT_SPACE = re.compile(r"(?<=\d)[ \t]*(?:km|cm|mm|kg|mg|ml|ha|€)(?![\w’-])")


def extra_checks(line, prose, add):
    for match in PUNCTUATION_SPACE.finditer(prose):
        add("warning", "20", "Setzt d’Froenzeechen oder d’Ausruffzeechen direkt hannert d’Wuert.", prose, match)
    for match in UNIT_SPACE.finditer(prose):
        add("warning", "20", "Setzt e Sputt ouni Zeilenëmbroch virun d’Eenheet (2,4 km).", prose, match)


SELF_TESTS = {
    "good": [
        # Clock times, references in a list, codes and nested quotes (core options).
        'De Büro ass vun 8.30 bis 12.00 Auer op.',
        "Dem Bericht no huet d’Gemeng de Sall den 2024-05-10 opgemaach. De Sall huet 80 Plazen.",
        "Wann Dir nach eng Fro hutt, kënnt Der eis schreiwen. Schéckt Är Ufro eran.",
        "Dem Bericht no kéint de Projet méi deier ginn, wann d’Holz méi kascht.",
        "Dem Bilan no huet d’Ännerung ongeféier 7,5 % ausgemaach. Et ware mindestens 80 Fäll.",
        "De Wee ass 2,4 km laang. D’Këscht weit 1,5 kg. De Präis läit bei 1,50 €.",
        "De Budget läit bei 40.000 Euro. D’Ausgaben hu bei 37 250 Euro geleeën.",
        "De Budget war 4500 Euro. An der Tabell 3.2 steet de Bilan vum Joer 2024.",
        "Am Kapitel 2.4 steet d’Reegel. D’Versioun 1.8 beschreift den Dossier 12001.",
        "De Sall mécht um 8.30 Auer op. Den Text steet ënner der Foto.",
        "D’Äntwert steet op der éischter Säit. Et gëtt Zäit, d’Entrée vum Musée z’änneren.",
        "Éischt Fro. Wou steet d’Lëscht? Hutt Dir ’t gemierkt? En Job fänkt mat engem anere Laut un.",
        "Si hunn d’Bezeechnung „A Beaarbechtung“ benotzt. Si hunn en neien Dossier opgemaach.",
        "Am Bericht steet „Anscheinend huet dech dat gestéiert; et war e Skandal, asw.“",
        "De Bericht seet „Dat war e ‚Skandal‘.\nEt heescht, datt d’Firma versot huet.“ De Rot huet dat gelies.",
        "D’Reegel gëllt nëmme fir Ufroen op Pabeier. Dem Bilan no ass d’Zuel ëm 2 % gefall.",
    ],
    "bad": [
        ("D’Ministesch huet anscheinend de Bericht kritt.", [("warning", "4")]),
        ("Den Direkter huet angeblech näischt gesot.", [("warning", "4")]),
        ("Et heescht, datt de Bericht fäerdeg ass.", [("warning", "4")]),
        ("D’Ministesch huet behaapt, datt de Sall op ass.", [("warning", "6")]),
        ("Si huet sech mat de Recettë gebretzt.", [("warning", "6")]),
        ("De Veräin huet d’Feeler zouginn.", [("warning", "6")]),
        ("D’Firma huet versot.", [("warning", "6")]),
        ("Et ass e Skandal.", [("warning", "7")]),
        ("Am Sall stinn nëmmen 80 Still.", [("warning", "7")]),
        ("Am Sall stinn nëmme 45 Still.", [("warning", "7")]),
        ("D’Gemeng huet de Sall endlech opgemaach.", [("warning", "7")]),
        ("D’Firma nennt e Rekord.", [("warning", "7")]),
        ("De Bericht nennt Rekorden a Skandalen.", [("warning", "7")]),
        ("Et ass ervirzehiewen, datt de Sall op ass.", [("warning", "8")]),
        ("D’Gemeng wëllt eng Ännerung vum Plang virhuelen.", [("warning", "8")]),
        ("Hie geet dohinner, mam Zil, fir ze hëllefen.", [("warning", "8")]),
        ("D’Zuel ass bedeitend geklommen.", [("warning", "8")]),
        ("Du brauchs en Dossier.", [("warning", "17")]),
        ("D’Plaz ass fir dech.", [("warning", "17")]),
        ("Den Plang ass fäerdeg.", [("warning", "19")]),
        ("De Dossier ass fäerdeg. De Text ass kuerz.", [("warning", "19")]),
        ("De Sall ass op; de Büro ass zou.", [("error", "16")]),
        ("De Sall – esou steet et am Bericht – ass op.", [("error", "16")]),
        ("De Plang huet z. B. eng Tax virgesinn.", [("error", "16")]),
        ("D. h. de Sall ass op.", [("error", "16")]),
        ("De Plang gëllt ë. a. fir de Sall.", [("error", "16")]),
        ("Et geet ëm de Sall, de Büro asw.", [("error", "16")]),
        ("De Plang gëllt 2024–2026.", [("warning", "16")]),
        ("De Sall mécht den 8. Abrëll 2025 op.", [("warning", "18")]),
        ("D’Ufro koum den 08/04/2025 eran.", [("warning", "18")]),
        ('De Bericht seet "op".', [("warning", "20")]),
        ("De Bericht seet „ op “.", [("warning", "20")]),
        ("De Wee ass 2.4 km laang.", [("error", "20")]),
        ("D’Luucht weist de Wäert 2.4.", [("warning", "20")]),
        ("D’Zuel läit bei 40000 Euro.", [("warning", "20")]),
        ("De Wäert läit bei 7,5%.", [("warning", "20")]),
        ("D'Ufro ass ukomm.", [("warning", "20")]),
        ("D’ Ufro ass ukomm.", [("warning", "20")]),
        ("Wou ass de Sall ?", [("warning", "20")]),
        ("De Wee ass 2,4km laang.", [("warning", "20")]),
        ("De Wee ass 2,4 km laang.", [("warning", "20")]),
        ("Am Bericht steet „Et war e Skandal“. D’Gemeng huet versot.", [("warning", "6")]),
        (" ".join(["Wuert"] * 26) + ".", [("warning", "13")]),
    ],
}
