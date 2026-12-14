"""Teklingo checks for Čielga davvisámegiella."""

import re


CODE = "se"
RULES_FILENAME = "CIELGA-DAVVISAMEGIELLA"

LEGAL_REVIEW = (
    ("dubmejuvvon", "sivalaš"),
    "Dárkkis gáldu, vástádusa ja ášši dili.",
)

WORDS = [
    ("4", r"daddjojuvv(?:o|ui)\s+ahte",
     "dárkkis gii dan dajai ja namut gáldu"),
    ("6", r"čuoččuh(?:it|a|ii)|dovddast(?:it|a|ii)",
     "dárkkis heive go neutrála vearba, dego ”dajai”"),
    ("7", r"skandála(?:s|i|t|id)?|dušše(?=\s+\d)",
     "dárkkis árvvoštallá go sátni ášši, ja atte ášši dahje logu"),
    ("8", r"čađahit\s+álggaheami|lea\s+árvvolaš\s+fuomášit\s+ahte",
     "geavat oahpes sáni dahje sihko dajaldaga jus dat ii lasit dieđu"),
]

# Riektačállinrávvagat, section 4.
ABBREVIATIONS = r"[oO][mM][dD]\.|[eE][eE]\.|[jJ][nN][aA]\."

MONTHS = (
    r"ođđajag[ei]|guovva|njukča|cuoŋo|miesse|geasse|suoidne|borge|"
    r"čakča|golggot|skábma|juovla"
)
DATES = [
    r"\b\d{1,2}([./-])\d{1,2}\1\d{4}\b",
    r"\b\d{1,2}/\d{1,2}\s+\d{4}\b",
    rf"\b(?:{MONTHS})mánu\s+\d{{1,2}}\.?\s+(?:beaiv(?:i|vi|ve|vis)\s+|b\.\s+)?\d{{4}}\b",
]

MESSAGES = (
    "geavat čuoggá dahje sáni mii čatná cealkkaosiid oktii",
    "geavat čuoggá dahje sáni mii čatná cealkkaosiid oktii",
    "čále dajaldaga ollásit",
    "čále olles beaivemeari ISO-vuogi mielde (JJJJ-MM-BB)",
)
RANGE_MESSAGE = "čále áigodaga ollásit, ovdamearkka dihte ”2020 rájes 2024 rádjai”"
ITALIC_NOTE = " (finjučállagis. Badjelgeahča dieđu jus sátni lea bajilčállagis.)"
SENTENCE_MESSAGE = "{count} sáni: juoge cealkaga, jus dárkilvuohta ii gáibit eará"  # rule 13
SUMMARY_MESSAGE = "Meattáhusat: {errors}. Várrehusat: {warnings}. Lohku ii leat duopmu."

# Riektačállinrávvagat, sections 1.8, 2.6–2.7 and 3.4.
TYPOGRAPHY = {
    "quotes": "””",
    "quote_message": "geavat ”…” aisttonmearkan davvisámegielas",
    "quote_space_message": "bija aisttonmearkkaid sániid lahka",
    "decimal_message": "geavat rihku desimálalogus",
    "group_message": "bija gaskka mii doallá nummarjoavkkuid seamma linnjás",
    "group_min_digits": 5,
    "percent_message": "bija gaskka mii doallá logu ja proseantamearkka seamma linnjás",
    "reference": (
        r"oassi|oasi|oasis|tabealla|tabeallas|tabeallaid|kapihtal|kapihttala|kapihttalis|"
        r"čuokkis|čuoggá|čuoggás|paragráfa|paragráfas|§|veršuvdna|veršuvnna|nummara?|nummira?|koda"
    ),
    "time_before": r"diibmu",
    "list_join": r"ja|dahje",  # a reference word covers a list: 2.1 ja 2.2
    "quantity": (
        r"evro(?:t|id|s)?|ruv(?:dno|nno|no)(?:t|id|s)?|kr|hl|proseant(?:a|ta|tas|tain)|"
        r"miljov(?:dna|nna(?:id)?)|miljár(?:da|dda)|(?:kilo|centi|milli)?mehtera?|"
        r"(?:kilo|milli)?grámma|lihtara?|kWh"
    ),
    "spelling": [
        (r"cállit|čallit", "dárkkis bustávaid. Vearba čállojuvvo ”čállit”"),
    ],
}
QUOTE_PAIRS = {"”": "”"}

SAME_MARK_QUOTE = re.compile(r"”[^”]+”")
ATTACHED_UNIT = re.compile(
    r"(?<![\w.,/-])[-−]?\d+(?:,\d+)?(?:kg|km|cm|mm|mg|kWh|hl|kr)(?!\w)"
)


def extra_checks(line, prose, add):
    for match in SAME_MARK_QUOTE.finditer(line):
        opening, closing = match.span()
        before = line[:opening]
        if before.count("“") + before.count("„") > before.count("”"):
            continue
        inner = prose[opening + 1:closing - 1]
        if (
            prose[opening] == prose[closing - 1] == "”"
            and "_" in inner
            and all(c in "_.!? " for c in inner)
            and (line[opening + 1].isspace() or line[closing - 2].isspace())
        ):
            add("warning", "20", TYPOGRAPHY["quote_space_message"], line, match)
    for match in ATTACHED_UNIT.finditer(prose):
        add("warning", "20", "bija gaskka logu ja mihttoovttadaga gaskii", prose, match)


SELF_TESTS = {
    "good": [
        "Dieđáhusas čuožžu ”Daddjojuvvo ahte dát lea skandála; jna.”",
        "Dieđáhusas čuožžu ”Kantuvra čuoččuhii\nahte dušše 3 olbmo oassálaste”.",
        "Raportta mielde plána sáhttá máksit sullii 4,2 % eanet jus ávdnasat divrot.",
        "Raporta addá mátkin 2,7 km. Luodda lea 3,4 mehtera govdat.",
        "Ráhkadus lea 12 500 mehtera guhku. Dieđáhusas lea koda 12500.",
        "Jagi 2025 fitne 3200 olbmo girjerájus. Skuvllas ledje 3 200 oahppi.",
        "Geahča tabealla 3.4 ja § 7.2. Tabeallas 3.5 leat logut.",
        "Gielda almmuhii dieđáhusa 2025-11-08. Dieđáhus almmuhuvvui maiddái 2025:s.",
        "Soai čálliba dieđáhusa. Das leat sánit dego diŋgot, šaldi, vuođđu ja guovža.",
        "Dán sáni mearkkašupmi lea ’ođđa’. Dieđáhusas čuožžu ”Bija ’Jođus’ listui”.",
        "Čále ”Jođus” ja ”Geargan” tabellii.",
        "Tabeallas leat bustávat á, č, đ, ŋ, š, ŧ ja ž. Báikkis lea filéa.",
        "Muhtin olbmot geavahit sáni dušše go muitalit ovtta ášši birra.",
    ],
    "bad": [
        ("Daddjojuvvo ahte plána lea geargan.", [("warning", "4")]),
        ("Ministtar čuoččuhii ahte bargu lea jođus.", [("warning", "6")]),
        ("Ministtar dovddastii ahte raporttas lei meattáhus.", [("warning", "6")]),
        ("Dát lea skandála.", [("warning", "7")]),
        ("Dušše 3 olbmo oassálaste.", [("warning", "7")]),
        ("Joavku galgá čađahit álggaheami.", [("warning", "8")]),
        ("Lea árvvolaš fuomášit ahte kantuvra lea rabas.", [("warning", "8")]),
        ("Kantuvra lea rabas; girjerádju lea gitta.", [("error", "16")]),
        ("Girjerádju — mii lea ođđa — lea rabas.", [("error", "16")]),
        ("Plána gustui 2020–2024.", [("warning", "16")]),
        ("Oza omd. beaivemeari.", [("error", "16")]),
        ("Listtus leat ee. logut.", [("error", "16")]),
        ("Listtus leat beaivemearit jna.", [("error", "16")]),
        ("Gielda almmuhii dieđáhusa 08.11.2025.", [("warning", "18")]),
        ("Gielda almmuhii dieđáhusa 8-11-2025.", [("warning", "18")]),
        ("Gielda almmuhii dieđáhusa 8/11 2025.", [("warning", "18")]),
        ("Gielda almmuhii dieđáhusa skábmamánu 8. beaivvi 2025.", [("warning", "18")]),
        ("Gielda almmuhii dieđáhusa ođđajagemánu 27. beaivi 2025.", [("warning", "18")]),
        ('Dieđáhusas čuožžu "Jođus".', [("warning", "20")]),
        ("Dieđáhusas čuožžu ” Jođus ”.", [("warning", "20")]),
        ("Raporta addá mátkin 2.7 mehtera.", [("error", "20")]),
        ("Raporttas lea lohku 2.7.", [("warning", "20")]),
        ("Raporta namaha 12500 oassálasti.", [("warning", "20")]),
        ("Raporta namaha 12.500 oassálasti.", [("warning", "20")]),
        ("Raporta namaha 12 500 oassálasti.", [("warning", "20")]),
        ("Raporta addá logu 3,2%.", [("warning", "20")]),
        ("Raporta addá logu 3,2 %.", [("warning", "20")]),
        ("Raporta addá mátkin 2,7km.", [("warning", "20")]),
        ("Bálvalus máksá 250kr.", [("warning", "20")]),
        ("Don sáhtát čallit dieđáhusa.", [("warning", "20")]),
    ],
}
