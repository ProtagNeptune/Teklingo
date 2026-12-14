"""Latina Plana (Classical Latin for readers with basic grammar): the linter module.

The rules are in rules/LATINA-PLANA.md. This style follows
Quintilian, Institutio oratoria 8.2
(clarity), the Dickinson College Commentaries core vocabulary (common words)
and Allen and Greenough's grammar on the Dickinson site (spelling, tenses).

No modern authority fixes Latin typography. Teklingo chose “…” quotes (as
Vatican News uses in its Latin bulletin), a decimal comma, groups of three
digits with a no-break space from five digits, and a no-break space before %.
Because no source states these number conventions for Latin, every number
check here is a warning. The core decimal and thousands checks are switched
off ("decimal_point": True) so that a decimal point is never an error.

Standard library only. MIT licence, like the rest of Teklingo.
"""
import re

CODE = "la"
RULES_FILENAME = "LATINA-PLANA"

LEGAL_REVIEW = (
    ("accusatus est", "accusata est", "damnatus est", "damnata est"),
    "Fontem, responsum et statum causae inspice.",
)

# (rule, pattern, message). Case-insensitive, whole words, outside quotes.
WORDS = [
    # Hearsay. "dicitur" can also mean "is called": the warning asks to check.
    ("4", r"dicitur|dicuntur|dicebatur|dicebantur|fertur|feruntur|ferebatur|traditur|traduntur|perhibetur|perhibentur"
          r"|ut\s+aiunt|ut\s+ferunt|fama\s+est|fama\s+fert|rumor\s+est",
     "fortasse rumor est: rem fonti nominato tribue aut omitte"),
    ("6", r"fass(?:us|a|um|i|ae)\s+(?:est|sunt)|fatetur|fatentur|confess(?:us|a|um|i|ae)\s+(?:est|sunt)|confitetur|confitentur"
          r"|gloriat(?:us|a|um|i|ae)\s+(?:est|sunt)|gloriatur|gloriantur|iactavit|iactaverunt|defecit|defecerunt"
          r"|tergiversat(?:us|a|um|i|ae)\s+(?:est|sunt)|asseveravit",
     "verbum fortasse iudicat: scribe “dixit”, “propositum non attigit”, “sententiam mutavit”"),
    ("7", r"mendaci(?:um|a|i|o|is|orum)|mentit(?:us|a|um|i|ae)|proditio(?:nem|nis|ne)?|prodidit|scelus|sceler(?:is|e|a|um|ibus)"
          r"|flagiti(?:um|a|i|o|is|orum)|clades|clade[ms]?|cladi(?:bus|um)?|turpi(?:s|ter|bus|um)?|turpe[ms]?|turpia"
          r"|tandem|ingen(?:s|tem|tis|ti|te|tes|tia|tium|tibus)|immens(?:us|a|um|i|ae|o|am|os|as|is)"
          r"|(?:tantum|solum|modo|tantummodo)(?=\s+(?:circiter\s+|fere\s+)?\d)|maxim(?:us|a|um|i|ae|o|am)\s+umquam"
          r"|numquam\s+antea|scandal\w*",
     "verbum fortasse iudicat: numerum aut factum da"),
    ("8", r"quapropter|quocirca|quamobrem|nihilominus|quandoquidem|utpote|proinde"
          r"|notandum\s+est|animadvertendum\s+est|operae\s+pretium\s+est|magni\s+momenti|ut\s+ita\s+dicam",
     "verbo communi utere (itaque, tamen, quia) aut verbum inane omitte"),
    ("17", r"vos|vobis|vester|vestra|vestrum|vestri|vestro|vestram|vestros|vestras|vestris|vestrae",
     "unum lectorem “tu” appella"),
]

# Rule 16: always errors. Case-sensitive: [eE] matches both.
ABBREVIATIONS = (r"[eE]\.\s*g\.|[iI]\.\s*e\.|[eE]tc\.|[cC]f\.|[sS]c\.|[vV]iz\.|[vV]\.\s*g\.|et\s+al\.|[iI]bid\.")

MONTHS = (r"ian(?:uarii|uarias|uariis|\.)?|febr(?:uarii|uarias|uariis|\.)?|mart(?:ii|ias|iis|\.)?|april(?:is|es|ibus|\.)?"
          r"|mai(?:i|as|is|\.)?|iun(?:ii|ias|iis|\.)?|iul(?:ii|ias|iis|\.)?|sext(?:ilis|iles|ilibus|\.)?|aug(?:usti|ustas|ustis|\.)?"
          r"|sept(?:embris|embres|embribus|\.)?|oct(?:obris|obres|obribus|\.)?|nov(?:embris|embres|embribus|\.)?"
          r"|dec(?:embris|embres|embribus|\.)?")
# Rule 18: dates that are not ISO. Warnings, case-insensitive.
DATES = [
    r"\b\d{1,2}([/.])\d{1,2}\1\d{4}\b",
    # die 12 mensis Martii (anno 2024)
    r"\bdie\s+\d{1,2}\.?\s+(?:mensis\s+)?(?:" + MONTHS + r")(?!\w)",
    r"\b\d{1,2}\.?\s+(?:mensis\s+)?(?:" + MONTHS + r")\s+(?:anni\s+|anno\s+)?\d{4}\b",
    # The Roman calendar: Kalendis Martiis, a. d. XII Kal. Iun., Idibus Martiis.
    r"\b(?:a\.\s*d\.\s*[IVXL]+\s+)?(?:Kal(?:endis|endas|endae|\.)?|Non(?:is|as|ae|\.)|Id(?:ibus|us|\.))\s+(?:" + MONTHS + r")(?!\w)",
    r"\bpridie\s+(?:Kalendas|Nonas|Idus|Kal\.|Non\.|Id\.)(?!\w)",
    # A year in Roman numerals: anno MMXXIV.
    r"\b(?:anno|annus|anni|annum)\s+(?=[MDCLXVI]+\b)M{0,3}(?:CM|CD|D?C{0,3})(?:XC|XL|L?X{0,3})(?:IX|IV|V?I{0,3})\b",
]

MESSAGES = (
    "signum “;”: duas sententias scribe",
    "lineola pro interpunctione: duas sententias scribe aut virgulam pone",
    "nota: verba integra scribe, ut “exempli gratia” aut “id est”, aut omnia enumera",
    "dies certus: scribe AAAA-MM-DD",
)
RANGE_MESSAGE = "spatium temporis: scribe “ab anno 2020 ad annum 2024”"
ITALIC_NOTE = " (litteris obliquis: omitte monitionem si titulus est)"
SENTENCE_MESSAGE = "{count} verba: sententiam divide, nisi accuratio eam postulat"  # rule 13
SUMMARY_MESSAGE = "Errata: {errors}. Monitiones: {warnings}. Numerus non est iudicium."

DECIMAL_MESSAGE = "si numerus est, virgulam decimalem scribe: 1,9"
GROUP_MESSAGE = "a quinque notis numerum in ternas notas spatio non frangibili divide: 40 000"
REFERENCE = (r"cap(?:ut|itis|ite|ita|itibus)|sectio(?:nem|nis|ne|nes)?|paragraph(?:us|um|i|o)|regul(?:a|ae|am|is|as)"
             r"|lectio(?:nem|nis|ne|nes)?|tabul(?:a|ae|am|is)|figur(?:a|ae|am)|versio(?:nem|nis|ne)?|articul(?:us|um|i|o)"
             r"|liber|libri|libro|librum|pars|parte|partis|numer(?:us|o|um)|§")
QUANTITY = (r"euro|euronum|€|homines|hominum|domos|domus|domuum|dies|annos|annis|menses|mensibus|milia|milium"
            r"|centesim\w*|chiliometr\w*|kilometr\w*|metr\w*|libr(?:a|ae|as|arum|is)|currus|operarios|operariorum")
TYPOGRAPHY = {
    "quotes": "“”",
    "quote_message": "verba aliena inter “…” pone, intra ea ‘…’",
    "quote_space_message": "spatia intra signa “…” dele",
    "decimal_point": True,  # Latin number checks run in extra_checks, as warnings only
    "decimal_message": DECIMAL_MESSAGE,
    "group_message": GROUP_MESSAGE,
    "percent_message": "ante % spatium non frangibile pone: 1,9 %",
    "reference": REFERENCE,
    "quantity": QUANTITY,
}

# A quote can wrap onto the next line of a paragraph.
QUOTE_PAIRS = {"“": "”"}

REFERENCE_BEFORE = re.compile(r"(?<!\w)(?:" + REFERENCE + r")\s+$", re.I)
DOTTED = re.compile(r"(?<![\w.,/-])[-−]?\d+\.\d+(?!\d|[.,/-]\d)")
# A single comma can introduce three decimal places (12,375 km).
GROUPED_WRONG = re.compile(r"(?<![\w.,/-])\d{1,3}(?:(?:\.\d{3})+|(?:,\d{3}){2,})(?![\w.,/-]?\d)")
LONG_NUMBER = re.compile(r"(?<![\w.,/-])\d{5,}(?![\w.,/-]?\d)")
SPACE_GROUP = re.compile(r"(?<![\w.,/-])\d{1,3}(?:[  ]\d{3})+(?!\w|[./-]\d)")
FOUR_SPACED = re.compile(r"(?<![\w.,/-])\d[    ]\d{3}(?![\w.,/-]?\d|[    ]\d)")

# Rule 20 spelling: warnings. Lower-case j (names such as Jacob keep their spelling).
J_LETTER = re.compile(r"(?<![\w'’-])[a-z]*j[a-z]*(?![\w'’])")
# A consonant written u: at the start of a word before a vowel (uita, uos), or between vowels (nouus, ciuis).
U_CONSONANT = re.compile(r"(?<![\w'’-])(?:[uU](?=[aeiou])|[uU]u(?=[aeiou]))\w*|(?<![\w'’-])\w*[aeiou]u[aeiou]\w*", re.I)
U_NOT_CONSONANT = re.compile(r"(?:tuu|suu|uu[mns]?$|^uu?s$)", re.I)
MACRON = re.compile(r"\w*[āēīōūȳĀĒĪŌŪȲ]\w*")
LATE_SPELLING = re.compile(r"(?<![\w-])(?:quum|coen(?:a|ae|am|is))(?![\w-])", re.I)
# Capitalized Latin words such as Jam and Jus. Names such as Julia keep their spelling.
CAPITAL_J = re.compile(r"(?<![\w'’-])J(?:am|us|ure|uris|udex|udices|udici\w*|anuari\w*|uven\w*|ussit|ubet|ussu)(?![\w'’])")


def extra_checks(line, prose, add):
    # Numbers: warnings only, because no source fixes Latin number style.
    for m in DOTTED.finditer(prose):
        if REFERENCE_BEFORE.search(prose[:m.start()]) or GROUPED_WRONG.fullmatch(m.group()):
            continue
        if not re.match(r"\w", prose[m.end():]):
            add("warning", "20", DECIMAL_MESSAGE, prose, m)
    for rx in (GROUPED_WRONG, LONG_NUMBER, SPACE_GROUP):
        for m in rx.finditer(prose):
            if REFERENCE_BEFORE.search(prose[:m.start()]):
                continue
            if rx is SPACE_GROUP and sum(c.isdigit() for c in m.group()) < 5:
                continue
            add("warning", "20", GROUP_MESSAGE, prose, m)
    for m in FOUR_SPACED.finditer(prose):
        add("warning", "20", "numerum quattuor notarum sine spatio scribe: 5000", prose, m)
    # Spelling.
    for rx in (J_LETTER, CAPITAL_J):
        for m in rx.finditer(prose):
            add("warning", "20", "litteram “i” scribe, non “j”: iam, eius (nomina sua forma manent)", prose, m)
    for m in U_CONSONANT.finditer(prose):
        word = m.group()
        if U_NOT_CONSONANT.search(word.lower()):
            continue
        add("warning", "20", "consonantem “v” scribe: vita, novus, civis (nisi “u” vocalis est)", prose, m)
    for m in MACRON.finditer(prose):
        add("warning", "20", "macra et accentus in textu omitte", prose, m)
    for m in LATE_SPELLING.finditer(prose):
        add("warning", "20", "formam classicam scribe: “cum”, “cena”", prose, m)


NB = " "
SELF_TESTS = {
    "good": [
        # Plain facts, ISO dates, a no-break space before % and in groups.
        "Senatus legem die 2024-03-12 probavit. Lex propositum de energia ponit. Libellum mittere debes.",
        "Ut in relatione scriptum est, civitas 40" + NB + "000 domos aedificavit.",
        # A quote: no word check inside it, also when it wraps onto the next line.
        "Minister dixit: “Dicitur consilium cladem fuisse, et tandem\nid probavimus, e.g. heri.” Relatio id scribit.",
        "Relatio consilium “scelus” appellat.",
        # Uncertainty that a source states.
        "Ut officium statisticum scribit, consilium fortasse plus constabit. Pretia circiter 10" + NB + "% creverunt.",
        # Units next to words, years, sections and tables.
        "Via 12,5 km longa est. Opera 9" + NB + "000" + NB + "000 € constiterunt. Anno 2024 civitas 5000 libros emit.",
        "Caput 8.2 et tabula 1.2 fontem dant. Regula 4.3 manet. Lex anni 2020 valet.",
        # Latin letters: i for the consonant, v for the consonant, u for the vowel.
        "Iam Iulius vivit. Civis novus suum librum et tuum habet. Unio Europaea eius opus probavit.",
        "Fluvius magnus est. Aevum longum fuit. Iuvenes cotidie veniunt. Cuius est? Huius est.",
        "Societas Julia Carter nominavit. Fons est Vatican News.",
        "Quamquam pluvia cadebat, via aperta mansit. Via 12,375 km longa est.",
        "Pridie idem fecit. Perfectum tempus praeteritum etiam sine anno indicat.",
        "Minister “tu” scribit. Relatio 3" + NB + "% dicit et usque ad 5000 operarios.",
    ],
    "bad": [
        ("Minister relationem accepisse dicitur. Ut aiunt, consilium paratum est.", [("warning", "4")]),
        ("Minister fassus est errorem fuisse. Societas gloriata est.", [("warning", "6")]),
        ("Clades erat. Factio tandem libellum edidit. Tantum 3" + NB + "% probaverunt.", [("warning", "7")]),
        ("Quapropter civitas, quod notandum est, consilium mutavit.", [("warning", "8")]),
        ("Libellum vobis mittimus. Vos mittere debetis.", [("warning", "17")]),
        ("Consilium paratum est; senatus id probavit.", [("error", "16")]),
        ("Consilium — ut minister dixit — paratum est.", [("error", "16")]),
        ("Civitas multa fecit, e.g. scholas, vias etc.", [("error", "16")]),
        ("Lex ab anno 2020–2024 valuit.", [("warning", "16")]),
        ("Lex die 12 mensis Martii anno 2024 lata est. Pons Kalendis Iuniis apertus est.", [("warning", "18")]),
        ("Pons a. d. XII Kal. Iun. apertus est.", [("warning", "18")]),
        ("Pons pridie Kalendas Iunias apertus est.", [("warning", "18")]),
        ("Lex anno DCCC lata est.", [("warning", "18")]),
        ("Foedus 12/03/2024 signatum est.", [("warning", "18")]),
        ("Via 1.5 km longa est. Pretia 1.9" + NB + "% creverunt.", [("warning", "20")]),
        ("Civitas 40000 domos habet.", [("warning", "20")]),
        ("Civitas 40.000 libros habet.", [("warning", "20")]),
        ("Civitas 1,000,000 libros habet.", [("warning", "20")]),
        ("Civitas 40 000 currus habet.", [("warning", "20")]),
        ("Sunt 5" + NB + "000 homines.", [("warning", "20")]),
        ("Pretia 25% creverunt. Pretia 25 % creverunt.", [("warning", "20")]),
        ("Ejus major pars venit.", [("warning", "20")]),
        ("Ciuis nouus uiuit.", [("warning", "20")]),
        ("Jus civile valet.", [("warning", "20")]),
        ("Rōma magna est.", [("warning", "20")]),
        ("Quum venit, cenam edit.", [("warning", "20")]),
        ("Coenam edit.", [("warning", "20")]),
        ("Minister dixit “ nihil ”.", [("warning", "20")]),
        ('Minister dixit "nihil". Relatio «nihil» scribit. Lex „nihil“ dicit.', [("warning", "20")]),
    ],
}
