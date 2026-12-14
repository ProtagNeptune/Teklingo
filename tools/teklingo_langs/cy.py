"""Cymraeg Clir (contemporary written Welsh in Wales).

See rules/CYMRAEG-CLIR.md for the examples behind the word checks and
.handoff/cy.md for their sources. LLYW.CYMRU and Estyn use the decimal point,
comma grouping and an attached percent sign. Unit spacing follows LLYW.CYMRU.
"""

import re

CODE = "cy"
RULES_FILENAME = "CYMRAEG-CLIR"

LEGAL_REVIEW = (
    ("cyhuddwyd", "euog o", "wedi ei gyhuddo", "wedi ei chyhuddo"),
    "Gwiriwch y ffynhonnell, yr ymateb a cham yr achos.",
)

# The shared linter masks double quotes. Run these patterns in extra_checks
# so the same words and abbreviations can also be masked in single quotes.
WORDS = []
ABBREVIATIONS = None

WORD_CHECKS = [
    ("4", r"dywedir bod|yn ôl pob sôn|yn ôl y sôn",
     "gwiriwch ai sïon yw hyn. Enwch y ffynhonnell neu gadewch y datganiad allan"),
    ("6", r"honn(?:odd|ai)|[cg]yfaddef(?:odd|ai)|ymffrost(?:iodd|iai)|[mf]ethodd|g?wnaeth dro pedol",
     "gwiriwch y ferf. Ysgrifennwch beth ddigwyddodd neu beth ddywedodd y ffynhonnell"),
    ("7", r"[cg]elwydd(?:au)?|[bf]rad|sgandal(?:au)?|[td]rychineb(?:au)?|[cg]ywilyddus|honedig|o[’']r diwedd"
          r"|enfawr|d?dramatig|record|er gwaethaf|dim ond(?=\s+(?:tua\s+|o leiaf\s+)?\d)",
     "gwiriwch a yw’r gair yn mynegi barn. Rhowch y ffigur neu’r ffaith"),
    ("8", r"oddeutu|megis|[td]erfynu|er mwyn|mae[’']n werth nodi bod",
     "gwiriwch a all gair cyfarwydd neu ymadrodd byr gyfleu’r un ystyr"),
    ("17", r"ti|rwyt|wyt",
     "gwiriwch y cywair. Defnyddiwch ‘chi’ mewn testun i’r cyhoedd"),
    ("19", r"ffurflen gwag|ffurflen heb ei gyflwyno|ffurflenni heb ei chyflwyno",
     "gwiriwch y treiglad a’r rhagenw. Er enghraifft, ‘ffurflen wag’ a ‘ffurflen heb ei chyflwyno’"),
]
WORD_CHECKS = [
    (rule, re.compile(r"(?<![\w-])(?:" + pattern + r")(?!\w)", re.I), message)
    for rule, pattern, message in WORD_CHECKS
]
SINGLE_QUOTE = re.compile(r"‘(?:[^’]|’(?=\w))*’(?!\w)")
STRAIGHT_APOSTROPHE = re.compile(r"(?<=\w)'(?=\w)")
ABBREVIATION = re.compile(
    r"(?<!\w)(?:ee|e\.\s*e|h\.\s*y|ayb|a\.\s*y\.\s*b|etc)(?!\w)|(?<=, )hy(?!\w)", re.I
)

MONTHS = (
    r"ionawr|chwefror|m(?:awrth|edi|ai)|f(?:awrth|edi|ai)|ebrill|mehefin|fehefin"
    r"|gorffennaf|orffennaf|awst|hydref|tachwedd|dachwedd|rhagfyr|ragfyr"
)
DATES = [
    r"\b\d{1,2}([/.-])\d{1,2}\1\d{4}\b",
    r"\b\d{1,2}(?:af|il|ydd|ed|fed|eg|ain)?\s+(?:o\s+)?(?:" + MONTHS + r")\s+\d{4}\b",
]

ABBREVIATION_MESSAGE = "ysgrifennwch yr ymadrodd yn llawn. Er enghraifft, ‘er enghraifft’ neu ‘hynny yw’"
MESSAGES = (
    "hanner colon. Rhowch atalnod llawn a dechreuwch frawddeg newydd",
    "llinell doriad rhwng rhannau o frawddeg. Ysgrifennwch ddwy frawddeg",
    ABBREVIATION_MESSAGE,
    "dyddiad llawn. Defnyddiwch y ffurf BBBB-MM-DD",
)
RANGE_MESSAGE = "ystod. Ysgrifennwch ‘o 2020 i 2024’"
ITALIC_NOTE = " (os yw hwn yn deitl, cadwch ei ffurf gyhoeddedig)"
SENTENCE_MESSAGE = "{count} gair. Rhannwch y frawddeg, oni bai fod cywirdeb yn gofyn amdani"  # rule 13
SUMMARY_MESSAGE = "Gwallau: {errors}. Rhybuddion: {warnings}. Nid dyfarniad yw cyfrif."

DECIMAL_MESSAGE = "gwiriwch y degolyn. Defnyddiwch bwynt a rhowch sero o’i flaen os oes angen (0.75)"
GROUP_MESSAGE = "gwiriwch y rhif. Rhowch goma rhwng grwpiau o dri digid mewn maint (5,000)"
REFERENCE = (
    r"adran|adrannau|[pb]ennod|[pb]enodau|[td]abl|[td]ablau|ffigur|rh?eol|rh?eolau"
    r"|[cg]wers|[cg]wersi|[cg]ymal|[pb]aragraff|[td]udalen|fersiwn|[cg]od|[cg]yfeirnod|rh?if(?:\s+ffôn)?"
)
SYMBOL = r"km|cm|mm|m|kg|mg|g|ha|°C"
UNIT_WORD = r"(?:c|ch|g|ngh)ilometr|[fm]etr|(?:c|ch|g|ngh)ilogram|litr|(?:t|d|th|nh)unnell|[fmb]iliwn"
TYPOGRAPHY = {
    "quotes": "“”",
    "quote_message": "defnyddiwch ‘…’ o amgylch gair neu deitl a “…” ar gyfer dyfyniad uniongyrchol",
    "quote_space_message": "tynnwch y bylchau y tu mewn i’r dyfynodau",
    "decimal_point": True,
    "decimal_message": DECIMAL_MESSAGE,
    "group_message": GROUP_MESSAGE,
    "percent_attached": True,
    "percent_message": "tynnwch y bwlch rhwng y rhif a % (1.9%)",
    "reference": REFERENCE,
    "quantity": UNIT_WORD,
}
QUOTE_PAIRS = {"“": "”"}

REFERENCE_BEFORE = re.compile(r"\b(?:" + REFERENCE + r")\s*(?:[:#]\s*)?$", re.I)
YEAR_BEFORE = re.compile(
    r"\b(?:yn|ym|er|ers|erbyn|hyd|tan|blwyddyn|flwyddyn|" + MONTHS + r")\s+$", re.I
)
QUANTITY_AFTER = re.compile(
    r"\s*(?:%|(?:" + SYMBOL + "|" + UNIT_WORD
    + r")\b|o\s+(?!(?:ganlyniad|gymharu|leiaf|dan|flaen|fewn|hyd|ran|blaid|gwmpas|gwbl|bryd|dro|bell|herwydd|achos|ddydd|fis|flwyddyn)\b)\w)",
    re.I,
)
NUMBER = re.compile(
    r"(?<![\w.,/:-])[-−]?(?:\d{1,3}(?:[ \t\u00a0\u2009\u202f]\d{3})+(?:\.\d+)?|\d+(?:[.,]\d+)*)"
    r"(?!\d|[.,/-]\d)"
)
GROUPED = re.compile(r"\d{1,3}(?:,\d{3})+")
LEADING_POINT = re.compile(r"(?<![\w.,/:-])[-−]?\.\d+(?!\d|[.,/-]\d)")
SPACED_SYMBOL = re.compile(
    r"(?<![\w.,/:-])\d+(?:[,.]\d+)*[ \t\u00a0\u2009\u202f]+(?:" + SYMBOL + r")(?![\w’'-])"
)


def extra_checks(line, prose, add):
    prose = SINGLE_QUOTE.sub(lambda match: "_" * len(match.group()), prose)
    for rule, pattern, message in WORD_CHECKS:
        for match in pattern.finditer(prose):
            add("warning", rule, message, prose, match)
    for match in ABBREVIATION.finditer(prose):
        add("warning", "16", ABBREVIATION_MESSAGE, prose, match)
    for match in STRAIGHT_APOSTROPHE.finditer(prose):
        add("warning", "20", "defnyddiwch y collnod crwm (’)", prose, match)

    for match in NUMBER.finditer(prose):
        before = prose[:match.start()].rstrip()
        if REFERENCE_BEFORE.search(before):
            continue
        integer, _, fraction = match.group().lstrip("-−").partition(".")
        if len(integer) == 4 and not fraction and integer.isdigit() and YEAR_BEFORE.search(prose[:match.start()]):
            continue
        quantity = before.endswith("£") or QUANTITY_AFTER.match(prose, match.end())
        if quantity and ("," in fraction or "," in integer and not GROUPED.fullmatch(integer)):
            add("warning", "20", DECIMAL_MESSAGE, prose, match)
        elif quantity and len(integer) >= 4 and "," not in integer:
            add("warning", "20", GROUP_MESSAGE, prose, match)
    for match in LEADING_POINT.finditer(prose):
        if prose[:match.start()].rstrip().endswith("£") or QUANTITY_AFTER.match(prose, match.end()):
            add("warning", "20", DECIMAL_MESSAGE, prose, match)
    for match in SPACED_SYMBOL.finditer(prose):
        add("warning", "20", "yn arddull LLYW.CYMRU, tynnwch y bwlch cyn symbol yr uned (2.5km)", prose, match)


SELF_TESTS = {
    "good": [
        "Agorodd y cyngor y bont ar 2025-03-12. Mae’r bont ar agor. Mae angen i chi lofnodi’r ffurflen.",
        "Yn ôl yr adroddiad, gallai’r cynllun gostio mwy. Dywedodd y swyddog y gallai’r gwaith gymryd wythnos.",
        "Yn ôl y cofnod, cododd prisiau 1.9%. Mae’r ffurflen yn nodi 5,000 o geisiadau.",
        "Mae’r llwybr yn 2.5 cilometr. Mae 2.5km ar ôl. Mae’r bocs yn pwyso 0.125kg.",
        "Yn 2024, cyhoeddodd y cyngor adran 4.3 a thabl 1.2. Mae cod 5000 ar y dudalen.",
        "Cododd prisiau yn 2024 o gymharu â 2023.",
        "Yn 2024 o dan y cynllun newydd, cyflwynodd y cyngor dabl 1.2 a dudalen 1200 o’r adroddiad.",
        "Yn 2025 o fewn tair wythnos, cafodd y cais ei gofrestru.",
        "Y rhif ffôn yw 0800 890 567. Mae 3.9kg o baent yn yr ystafell.",
        "Rhowch y ffurflen wag yn y blwch wrth y tŷ. Mae’r grŵp yn mesur dŵr o’r ffynnon.",
        "Mae’n anfon y cais heb ei gyflwyno a’r ffurflen heb ei chyflwyno. Mae’r ffurflenni heb eu cyflwyno.",
        "Mae’r anturiaethwr yn hy. Disgrifiodd y canllaw yr ardal fel lle tawel.",
        "Dywedodd y swyddog, “Honnodd rhywun mai sgandal oedd hi, e.e. mewn llythyr.”",
        "Dywedodd y swyddog, “Dywedir bod y cynllun\nyn drychineb.” Mae’r cofnod ar gael.",
        "Mae’r hysbysiad yn defnyddio’r gair ‘sgandal’. Teitl y llyfr yw ‘Hanes y tŷ gwag’.",
    ],
    "bad": [
        ("Dywedir bod y bont ar agor.", [("warning", "4")]),
        ("Cyfaddefodd y gweinidog fod gwall yn y gyllideb.", [("warning", "6")]),
        ("Fe fethodd y cyngor â chyrraedd y targed.", [("warning", "6")]),
        ("Roedd yn sgandal. Dim ond 300 o dai a godwyd.", [("warning", "7")]),
        ("Roedd yn drychineb. Mae’r sefyllfa’n gywilyddus a chododd y gost yn ddramatig.", [("warning", "7")]),
        ("Er gwaethaf y costau, parhaodd y gwaith.", [("warning", "7")]),
        ("Bydd y gwaith yn cymryd oddeutu dwy awr.", [("warning", "8")]),
        ("Aeth y cwmni i derfynu’r cytundeb.", [("warning", "8")]),
        ("Mae angen i ti anfon y ffurflen. Rwyt ti’n gallu ei hanfon nawr.", [("warning", "17")]),
        ("Mae’r ffurflen gwag ar y bwrdd.", [("warning", "19")]),
        ("Mae’r cynllun yn barod; mae’r cyngor yn pleidleisio yfory.", [("error", "16")]),
        ("Agorodd y cyngor y bont — a’r ffordd — ddydd Llun.", [("error", "16")]),
        ("Mae’r gyllideb ar gyfer 2020-2024.", [("warning", "16")]),
        ("Mae angen manylion, e.e. enw a rhif ffôn.", [("warning", "16")]),
        ("Mae h.y. yn dalfyriad.", [("warning", "16")]),
        ("Dewiswch ddull, ee talu ar-lein.", [("warning", "16")]),
        ("Nid yw’r llwybr yn barod, hy mae ar gau.", [("warning", "16")]),
        ("Yn cynnwys llyfrau, ayb. neu ddogfennau etc.", [("warning", "16")]),
        ("Llofnododd y ddau gyngor y cytundeb ar 12/03/2024.", [("warning", "18")]),
        ("Cyfarfu’r pwyllgor ar 12 o Fawrth 2024.", [("warning", "18")]),
        ("Bydd y gwaith yn gorffen ar 21ain Ionawr 2025.", [("warning", "18")]),
        ('Dywedodd y swyddog, "Mae’r bont ar agor."', [("warning", "20")]),
        ("Dywedodd y swyddog, “ Mae’r bont ar agor. ”", [("warning", "20")]),
        ("Mae'r ffurflen ar gael.", [("warning", "20")]),
        ("Mae’r llwybr yn 2,5 cilometr.", [("warning", "20")]),
        ("Mae’r llwybr yn .75 cilometr.", [("warning", "20")]),
        ("Mae’r cyfrifon yn nodi gwariant o £5000.", [("warning", "20")]),
        ("Mae’r adroddiad yn nodi 12 500 o ymwelwyr.", [("warning", "20")]),
        ("Cododd prisiau 1.9 %.", [("warning", "20")]),
        ("Mae’r llwybr yn 2.5 km.", [("warning", "20")]),
        (" ".join(["gair"] * 26) + ".", [("warning", "13")]),
    ],
}
