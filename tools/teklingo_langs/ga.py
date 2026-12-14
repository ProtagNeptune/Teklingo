"""Gaeilge Shoiléir (Irish, An Caighdeán Oifigiúil): the linter module.

The rules are in rules/GAEILGE-SHOILEIR.md. The word lists follow that file.
It is based on "Treoir maidir le Gaeilge Shoiléir a Scríobh" (Rannóg an
Aistriúcháin, Tithe an Oireachtais, 2023), on An Caighdeán Oifigiúil (2017)
and on the Irish part of the EU Interinstitutional Style Guide (sections 6.5,
10.1 and 10.3). The sources are listed in SOURCES.md. Every word check is a
warning: a person decides.

Irish words change their first letter after some words (initial mutations):
bréag, bhréag, mbréag. The helper mut() writes a pattern that accepts each
mutated form, so that a word list catches "an bhréag" as well as "bréag".

Irish quotes with “…” (as An Caighdeán Oifigiúil does), with ‘…’ inside. The
shared linter masks “…”, so no word check applies inside a quote. The
apostrophe is ’ (d’fhéadfadh), the same mark that closes ‘…’.

Irish writes a decimal point (1.9) and groups thousands with a no-break
space from five digits (40 000), as the EU style guide does. "decimal_point"
turns the shared decimal-comma and digit-group checks off, so extra_checks
checks numbers itself. Every number finding is a warning, because An
Caighdeán Oifigiúil groups thousands with a comma (10,000).

Standard library only. MIT licence, like the rest of Teklingo.
"""
import re

CODE = "ga"
RULES_FILENAME = "GAEILGE-SHOILEIR"

LEGAL_REVIEW = (
    ("cúisíodh", "ciontach i", "ciontaíodh"),
    "Seiceáil an fhoinse, an freagra agus céim an cháis.",
)

VOWELS = "aeiouáéíóú"
MUTATIONS = {
    "b": "(?:b|bh|mb)", "c": "(?:c|ch|gc)", "d": "(?:d|dh|nd)", "f": "(?:f|fh|bhf)", "g": "(?:g|gh|ng)",
    "m": "(?:m|mh)", "p": "(?:p|ph|bp)", "s": "(?:s|sh|ts)", "t": "(?:t|th|dt)",
}


def mut(word):
    """A pattern for a word and its mutated forms: séimhiú, urú, h, n- and t-."""
    first, rest = word[0].lower(), word[1:]
    if first in VOWELS:
        return "(?:h|n-|t-)?" + word
    return MUTATIONS.get(first, first) + rest


# The months, with the lenited forms used after "de" (an 12ú lá de Mhárta).
MONTHS = (r"Eanáir|Fh?eabhra|Mh?árta|Aibreán|Bh?ealtaine|Mh?eitheamh|Iúil|Lúnasa"
          r"|Mh?eán\s+Fómhair|Dh?eireadh\s+Fómhair|Sh?amhain|Nollaig")

WORDS = [
    ("4", r"deirtear\s+(?:go|gur|nach|nár)|maítear\s+(?:go|gur|nach|nár)|creidtear\s+(?:go|gur|nach|nár)"
          r"|líomhnaítear|líomhnaíodh|líomhnaithe|de\s+réir\s+tuairiscí|de\s+réir\s+dealraimh|más\s+fíor",
     "seiceáil an ráfla é: luaigh foinse ainmnithe, nó fág ar lár é"),
    ("6", r"mhaígh|maíonn|maíodh|ag\s+maíomh|d['’]admhaigh|admhaigh|admhaíonn|admhaíodh|ghéill|géilleann"
          r"|" + mut("teip") + r"(?:eann|fidh)?|U-chasadh|cúlchasadh",
     "seiceáil an dtugann an briathar breithiúnas: scríobh “dúirt”, “níor bhain … an sprioc amach”, “d’athraigh … a sheasamh”"),
    ("7", mut("bréag") + r"\w*|" + mut("feall") + r"\w*|\w*scannal\w*|" + mut("tubaiste") + r"\w*|náir\w*"
          r"|mar\s+dhea|faoi\s+dheireadh\s+thiar|faoi\s+dheireadh(?=\s*[,.!?:]|\s*$)"
          r"|(?<=\w\s)ach(?=\s+(?:thart\s+ar\s+)?\d)|in\s+ainneoin|d['’]ainneoin|" + mut("ollmhór") + r"\w*"
          r"|" + mut("drámatúil") + r"|" + mut("curiarracht") + r"\w*|" + mut("uafásach"),
     "seiceáil an dtugann an focal breithiúnas: tabhair an figiúr nó an fhíric"),
    ("8", r"leas\s+a\s+bhaint\s+as|ag\s+baint\s+leasa\s+as|tionscain|thionscain|dtionscain|tionscnaíodh|tionscnóidh"
          r"|d['’]fhonn|i\s+dtaca\s+le(?:is)?|" + mut("suntasach") + r"|" + mut("cuimsitheach")
          + r"|" + mut("ríthábhachtach") + r"|is\s+fiú\s+a\s+(?:lua|thabhairt\s+faoi\s+deara)\s+(?:go|gur|nach|nár)"
          r"|ba\s+(?:cheart|chóir)\s+a\s+thabhairt\s+faoi\s+deara",
     "úsáid focal laethúil"),
    ("17", r"(?:le\s+|más\s+é\s+)(?:do\s+thoil|bhur\s+dtoil)|ní\s+mór\s+don\s+iarratasóir",
     "má tá treoir don léitheoir anseo, labhair go díreach leis an léitheoir"),
]

# Rule 15: check whether a date just after the verb gives the time of the action.
# A verbal adjective with bí can give a state in a year, so leave that to the reader.
PERFECT_AFTER = re.compile(
    r"(?<![\w-])(?:tá|bhí)\s+(?:[^\s.!?]+\s+){1,4}?tar\s+éis\s+[^.!?]{0,60}?\ba\s+\w+\s+"
    r"(?:in\s+|sa\s+bhliain\s+|an\s+(?=\d{4}-\d{2}-\d{2}))(?:19|20)\d{2}(?!\d)", re.I)
PERFECT_MESSAGE = "má thugann an dáta am an ghnímh, úsáid an aimsir chaite"

# Rule 20, warnings. Case-sensitive: an upper-case letter matters here.
REFERENCE_WORDS = (r"alt|ailt|roinn|cuid|caibidil|caibidle|tábla|táblaí|riail|rialacha|ceacht|leagan"
                   r"|iarscríbhinn|uimh\.|uimhir|lch\.|leathanach|pointe|mír|cód")
REFERENCE = re.compile(r"(?<!\w)(?:" + REFERENCE_WORDS + r")\s+$", re.I)
SPELLING = [
    (re.compile(r"(?<![\w-])[nt]-[A-ZÁÉÍÓÚ]"),
     "ná cuir fleiscín roimh cheannlitir: “an tAthair”, “na nÉireannach”"),
    (re.compile(r"(?<![\w-])h-[aeiouáéíóúAEIOUÁÉÍÓÚ]"),
     "ná cuir fleiscín i ndiaidh h: “na hÉireann”, “a hiníon”"),
    # Match known place-name forms because an unknown name can begin with Ng or Mb.
    (re.compile(r"\b[iI]\s+(?:Mbaile(?=\s+[A-ZÁÉÍÓÚ])|Mbéal(?=\s+Átha)|Ngaillimh\b|Ndoire\b)"),
     "scríobh litir an urú i gcás íochtair: “i mBaile Átha Cliath”, “i nGaillimh”"),
    (re.compile(r"(?<![\w-])[hn]?Eir(?:e|inn|eann(?:ach\w*)?)(?!\w)"),
     "coinnigh an síneadh fada ar an gceannlitir: “Éire”, “na hÉireann”"),
    (re.compile(r"(?<![\w-])(?:[bmd]'(?=[fFaeiouáéíóúAEIOUÁÉÍÓÚ])|[BMD]'(?=[faeiouáéíóú]))"),
     "úsáid an uaschamóg chló: “d’fhoilsigh”, “b’fhéidir”"),
    (re.compile(r"(?<![\w.,/-])\d+\.\d+\s+(?:mhilliún|bhilliún|mhéadar|chileagram|chiliméadar|thona|"
                r"mbilliún|gcileagram|gciliméadar|dtona)\b", re.I),
     "ná cuir athrú tosaigh ar an ainmfhocal i ndiaidh uimhir dheachúlach: “1.5 milliún”, “6.3 méadar”"),
]
DECIMAL_COMMA = re.compile(r"(?<![\w.,/-])\d+,\d{1,2}(?![\d,])")
DECIMAL_MESSAGE = "úsáid pointe deachúlach: 1.9"
UNGROUPED = re.compile(r"(?<![\w.,/-])[-−]?\d{5,}(?!\w|[.,/-]\d)")
# Groups with an ordinary or thin space, which can break at the end of a line.
SPACED = re.compile(r"(?<![\w.,/-])[-−]?\d{1,3}(?:[ \u2009\u00a0\u202f]\d{3})+(?!\w|[./-]\d)")
GROUP_MESSAGE = "cuir spás crua idir na grúpaí de thrí dhigit ó chúig dhigit ar aghaidh: 40 000"
SINGLE_QUOTE = re.compile(r"‘(?:[^‘’\n]|’(?=\w))+’(?!\w)")
SINGLE_QUOTE_MESSAGE = "úsáid comharthaí athfhriotail dúbailte “…”, agus ‘…’ laistigh d’athfhriotal amháin"


# Rule 16: source guides use some of these abbreviations. The course spells them out.
ABBREVIATIONS = None
PROSE_ABBREVIATIONS = re.compile(r"(?<!\w)(?:m\.\s*sh\.|e\.\s*g\.|i\.\s*e\.|\.i\.|srl\.|etc\.)(?!\w)", re.I)
ABBREVIATION_MESSAGE = "scríobh na focail ina n-iomláine, mar shampla “mar shampla” nó “is é sin”"

# Rule 18: dates that are not ISO.
DATES = [
    r"\b\d{1,2}([/.])\d{1,2}\1\d{4}\b",
    r"\b\d{1,2}/\d{1,2}/\d{2}\b",
    r"\b\d{1,2}(?:ú)?\s+(?:lá\s+de\s+)?(?:" + MONTHS + r")\s+\d{4}\b",
]
DATE_PREPOSITION = re.compile(r"\bar\s+\d{4}-\d{2}-\d{2}\b", re.I)

MESSAGES = (
    "leathstad: scríobh dhá abairt",
    "dais mar phoncaíocht: scríobh dhá abairt nó úsáid camóg",
    ABBREVIATION_MESSAGE,
    "dáta cruinn: scríobh BBBB-MM-LL",
)
RANGE_MESSAGE = "réimse: scríobh “ó 2020 go 2024”"
ITALIC_NOTE = " (i gcló iodálach: ná bac leis más teideal é)"
SENTENCE_MESSAGE = "{count} focal: roinn an abairt, mura n-éilíonn an cruinneas í"  # rule 13
SUMMARY_MESSAGE = "Earráidí: {errors}. Rabhaidh: {warnings}. Ní breithiúnas é comhaireamh."

TYPOGRAPHY = {
    "quotes": "“”",
    "quote_message": "úsáid comharthaí athfhriotail dúbailte: “…”",
    "quote_space_message": "bain na spásanna taobh istigh de na comharthaí athfhriotail: “…”",
    "decimal_point": True,  # 1.9: the module checks numbers in extra_checks
    "decimal_message": DECIMAL_MESSAGE,
    "group_message": GROUP_MESSAGE,
    "group_min_digits": 5,
    "percent_message": "scríobh spás crua roimh %: 1.9 %",
    "reference": REFERENCE_WORDS,
    "quantity": r"euro|milliún|mhilliún|billiún|bhilliún|cileagram|ciliméadar|méadar|tona|faoin\s+gcéad",
}

# A quote can wrap onto the next line of a paragraph.
QUOTE_PAIRS = {"“": "”"}


def extra_checks(line, prose, add):
    for m in PERFECT_AFTER.finditer(prose):
        add("warning", "15", PERFECT_MESSAGE, prose, m)
    for m in PROSE_ABBREVIATIONS.finditer(prose):
        add("warning", "16", ABBREVIATION_MESSAGE, prose, m)
    for m in DATE_PREPOSITION.finditer(prose):
        add("warning", "18", "scríobh “an” roimh an dáta, gan “ar”", prose, m)
    for rx, message in SPELLING:
        for m in rx.finditer(prose):
            add("warning", "20", message, prose, m)
    for m in DECIMAL_COMMA.finditer(prose):
        add("warning", "20", DECIMAL_MESSAGE, prose, m)
    for m in UNGROUPED.finditer(prose):
        if not REFERENCE.search(prose[:m.start()]):
            add("warning", "20", GROUP_MESSAGE, prose, m)
    for m in SPACED.finditer(prose):
        if re.search(r"[ \u2009]", m.group()) and sum(c.isdigit() for c in m.group()) >= 5:
            add("warning", "20", GROUP_MESSAGE, prose, m)
    for m in SINGLE_QUOTE.finditer(prose):  # “…” is masked, so a ‘…’ inside it is not seen
        add("warning", "20", SINGLE_QUOTE_MESSAGE, prose, m)


NB = " "
SELF_TESTS = {
    "good": [
        # Rules 14, 15, 17 and 18: active voice, past tense, "tú", ISO date with the article.
        "Rith an Pharlaimint an dlí an 2024-03-12. Leagann an dlí síos sprioc 32" + NB + "%. Teastaíonn cuntas saor in aisce uait.",
        "De réir na tuarascála, thóg an rialtas 40" + NB + "000 teach. Ba é 100" + NB + "000 teach an sprioc.",
        # Quotations: no word check inside quotes, a single quote inside a double one, a quote that wraps.
        "Dúirt an tAire: “Theip orainn; ba scannal é, m.sh. níor tógadh ach 3 theach.”",
        "Deir an tuarascáil: “Tá an lipéad ‘Comhlíonta’ ar 5 ghealltanas.”",
        "Dúirt sí “ba thubaiste\né sin” inné. Tá an plean réidh.",
        # Valid uncertainty that a source states.
        "De réir na comhairle contae, d’fhéadfadh an costas a bheith níos airde. D’fhéadfadh an plean níos mó a chosaint.",
        # Units next to words, money, decimals with no mutation, years and decades.
        "Tá an bóthar 10" + NB + "km ar fad agus cosnaíonn sé 1.9 milliún euro. Tá sé sin fíor in 2024.",
        "Chosain an scoil 6.3 milliún euro sna 1990í. Fuair 5000 duine obair in 2025.",
        "1.9" + NB + "% an ráta in 2024 (2.1" + NB + "% in 2023). Scríobhann An Caighdeán Oifigiúil 10,000.",
        # Section and table numbers, a time of day, a number with Uimh.
        "Tugann alt 4.3 agus tábla 1.2 an fhoinse. Tosaíonn an cruinniú ar 10.30. Féach Iarscríbhinn Uimh. 3.",
        # Mutations, the hyphen, the apostrophe and the fada, also on capitals.
        "Tá muintir na hÉireann agus an tAontas Eorpach i mBaile Átha Cliath. D’fhoilsigh an t-údarás an plean i nGaillimh.",
        "Bunaíodh an tseirbhís in 1990. Tá an plean bunaithe ar shonraí ó 2023. ÁBHAR: na n-éan agus an tAthair.",
        # Words that look like a listed word but are not one.
        "Tá an plean réidh, ach níl an buiséad réidh. Críochnóidh an obair faoi dheireadh na bliana.",
        "Seol an fhoirm chugainn. Is féidir leat an freagra a fháil ar ríomhphost.",
        # A state in a past year need not be the date of the action.
        "Bhí an doras dúnta in 2024.",
        "Bhí 40" + NB + "000 duine fostaithe in 2024.",
        "Tá an gléas ag obair ag brú 6.5" + NB + "mbar.",
        "D’fhoilsigh Ngozi Byrne an tuarascáil an 2024-06-07. Chuir Liam O'Connor a ainm léi.",
        "Níl an t-iarratasóir sa seomra fós.",
        "Tháinig an bus isteach, ach 3 nóiméad ina dhiaidh sin d’imigh sé arís.",
    ],
    "bad": [
        ("Deirtear go bhfuair an tAire an tuarascáil. Líomhnaítear gur chaill an chomhairle an t-airgead.", [("warning", "4")]),
        ("Mhaígh an tAire go raibh an buiséad mícheart agus d’admhaigh sé an botún.", [("warning", "6")]),
        ("Theip ar an rialtas an sprioc a bhaint amach.", [("warning", "6")]),
        ("Ba scannal é. D’fhoilsigh an páirtí a chlár faoi dheireadh. Níor éirigh ach 3" + NB + "% sa scrúdú.", [("warning", "7")]),
        ("Ba thubaiste é don rialtas.", [("warning", "7")]),
        ("Rinneadh é d’fhonn leas a bhaint as an gciste. Bhí ardú suntasach ann.", [("warning", "8")]),
        ("Ná déan dearmad an fhoirm a sheoladh, le do thoil.", [("warning", "17")]),
        ("Níor tógadh ach 3 theach.", [("warning", "7")]),
        ("Ní mór don iarratasóir an fhoirm a sheoladh.", [("warning", "17")]),
        ("Tá an rialtas tar éis an plean a cheadú in 2024.", [("warning", "15")]),
        ("Tá an plean i bhfeidhm; cuirfidh an scoil i bhfeidhm é.", [("error", "16")]),
        ("Baineann an plean le roinnt seirbhísí, m.sh. seirbhísí oiliúna.", [("warning", "16")]),
        ("Tá roinnt seirbhísí ann, e.g. seirbhísí oiliúna.", [("warning", "16")]),
        ("Baineann an plean le scoileanna, ionaid oiliúna, etc.", [("warning", "16")]),
        ("Seo an tagairt, .i. uimhir an ailt.", [("warning", "16")]),
        ("Baineann sé le scoileanna, srl.", [("warning", "16")]),
        ("Seo an fhoinse, i.e. tuarascáil an chiste.", [("warning", "16")]),
        ("Tá an plean i bhfeidhm – dar leis an Aire – do chách.", [("error", "16")]),
        ("Bhí an plean i bhfeidhm 2020–2024.", [("warning", "16")]),
        ("Ritheadh an dlí an 12 Márta 2024.", [("warning", "18")]),
        ("Tiocfaidh an plean i bhfeidhm ón 1/7/2024.", [("warning", "18")]),
        ("Ritheadh an dlí an 12.3.2024.", [("warning", "18")]),
        ("Ritheadh an dlí an 12/03/24.", [("warning", "18")]),
        ("Ritheadh an dlí an 12ú lá de Mhárta 2024.", [("warning", "18")]),
        ("Shínigh siad an comhaontú ar 2024-03-12.", [("warning", "18")]),
        ("Bhí an ráta 25%.", [("warning", "20")]),
        ("Bhí 40000 teaghlach ann.", [("warning", "20")]),
        ("Bhí 40 000 duine ann.", [("warning", "20")]),
        ('Dúirt an tAire "tá".', [("warning", "20")]),
        ("Dúirt sí ‘níl’.", [("warning", "20")]),
        ("Dúirt sé “ b’fhéidir ”.", [("warning", "20")]),
        ("Tá muintir na h-Éireann anseo.", [("warning", "20")]),
        ("Tá an t-Aontas i mbun oibre.", [("warning", "20")]),
        ("Tá sé i Mbaile Átha Cliath.", [("warning", "20")]),
        ("Ba é 1,9 an ráta.", [("warning", "20")]),
        ("Fuair sé 1.5 mhilliún euro.", [("warning", "20")]),
        ("Tá sé in Eirinn.", [("warning", "20")]),
        ("D'fhoilsigh sí an plean.", [("warning", "20")]),
    ],
}
