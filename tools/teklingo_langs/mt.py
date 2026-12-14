"""Malti Ċar, standard written Maltese, for the Teklingo linter.

Word checks follow rules/MALTI-CAR.md. Number and quotation style follows
the EU Interinstitutional Style Guide for general Maltese publications.
See .handoff/mt.md for the spelling and grammar sources.
"""

import re

CODE = "mt"
RULES_FILENAME = "MALTI-CAR"

LEGAL_REVIEW = (
    ("akkużat", "akkużata", "instab ħati", "instabet ħatja"),
    "Iċċekkja s-sors, it-tweġiba u l-istadju tal-każ.",
)

WORDS = [
    ("4", r"jingħad li|skont ix-xnigħat",
     "semmi s-sors. Jekk ma ssibx sors, ħalli l-istqarrija barra"),
    ("6", r"ammett(?:a|iet|ew)|ftaħ(?:ar|ret|ru)|fall(?:a|iet|ew)|għamel dawra ta[’'] 180 grad",
     "iċċekkja jekk il-verb iżidx ġudizzju. Għid x’ġara jew x’qal is-sors"),
    ("7", r"skandl(?:u|i)|diżastr(?:u|i)|tal-mistħija|fl-aħħar nett",
     "iċċekkja jekk il-kliem iżidx ġudizzju. Agħti l-fatt jew iċ-ċifra"),
    ("8", r"[jtn]utilizz(?:a|aw)|approssimattivament|ta[’'] min jinnota li|"
          r"(?:jagħti|tagħti|jagħtu|tagħtu|ta|tat|taw) bidu għa(?:ll|[ċdnrstxżz])-\w+",
     "ara jekk tistax tuża kliem aktar komuni u żżomm l-istess tifsira"),
    ("17", r"l-applikant(?:a|i)? (?:hu|huwa|hi|hija|huma) mitlub(?:a|in)?",
     "jekk qed tagħti struzzjoni lil min jaqra, uża t-tieni persuna tas-singular"),
    ("19", r"rapport(?:i)? lesta|rapport lesti|talba (?:lest|lesti)|talbiet (?:lest|lesta)",
     "iċċekkja l-qbil. Tista’ tikteb rapport lest, talba lesta u rapporti lesti"),
]

ABBREVIATIONS = None
# The style guide accepts these abbreviations, so flag them as suggestions.
PLAIN_LANGUAGE_ABBREVIATIONS = re.compile(r"(?<!\w)(?:eż|eċċ)\.(?!\w)", re.I)
MONTHS = "Jannar|Frar|Marzu|April|Mejju|Ġunju|Lulju|Awwissu|Settembru|Ottubru|Novembru|Diċembru"
DATES = [
    r"\b\d{1,2}([/.-])\d{1,2}\1\d{4}\b",
    r"\b\d{1,2}\s+ta[’']\s+(?:" + MONTHS + r")\s+\d{4}\b",
]

ABBREVIATION_MESSAGE = "ikteb l-espressjoni sħiħa, bħal “pereżempju” jew “u l-bqija”"
MESSAGES = (
    "ikteb żewġ sentenzi minflok tuża l-punt u virgola",
    "ikteb żewġ sentenzi minflok tuża sing biex taqsamhom",
    ABBREVIATION_MESSAGE,
    "ikteb id-data sħiħa fil-format SSSS-XX-JJ",
)
RANGE_MESSAGE = "ikteb il-medda bil-kliem, bħal “mill-2020 sal-2024”"
ITALIC_NOTE = " (jekk dan hu titlu, żommu kif ġie ppubblikat)"
SENTENCE_MESSAGE = "{count} kelma: aqsam is-sentenza, sakemm il-preċiżjoni ma titlobx mod ieħor"  # rule 13
SUMMARY_MESSAGE = "Żbalji: {errors}. Twissijiet: {warnings}. Għadd mhuwiex verdett."

SYMBOL = r"km/h|km|cm|mm|m|kg|mg|g|ha|ml|l|°C"
UNIT_WORD = (r"kilometr[ui]|metr[ui]|kilogramm[ai]|litr[ui]|tunnellat[ai]|"
             r"ewro|miljun[i]?|biljun[i]?|fil-mija|punti? perċentwali")
QUANTITY_WORD = r"djar|dar|post(?:ijiet)?|persun[ai]|talb(?:a|iet)|proġett(?:i)?|tunnellat[ai]"
REFERENCE = r"taqsima|sezzjoni|kapitolu|artikolu|tabella|paragrafu|regola|lezzjoni|figura|paġna|kodiċi|verżjoni|sena|numru|nru\.?"
GROUP_MESSAGE = "ifred il-gruppi ta’ tliet ċifri bi spazju li ma jinqatax (5 000)"
DECIMAL_MESSAGE = "jekk dan hu deċimali, uża punt (1.9). Għall-eluf uża spazju (5 000)"
TYPOGRAPHY = {
    "quotes": "“”",
    "quote_message": "uża l-virgoletti doppji mgħawġin “…” għall-kwotazzjoni",
    "quote_space_message": "neħħi l-ispazju bejn il-virgoletti u l-kliem",
    "decimal_point": True,
    "decimal_message": DECIMAL_MESSAGE,
    "group_message": GROUP_MESSAGE,
    "percent_message": "uża spazju li ma jinqatax qabel is-sinjal % (1.9 %)",
    "reference": REFERENCE,
    "quantity": UNIT_WORD,
    "spelling": [
        (r"(?:i|fi|bi|mil|ma|ta|sa|għal|lil|bħal|ġo)?l-[ċdnrsxtżz]\w+", "iċċekkja l-artiklu quddiem din il-konsonanti. Ara “it-triq” u “iż-żona”"),
        (r"l[’'](?:uffiċċju|uffiċjali|ewwel|aħħar|iskola|omm)",
         "ikteb l-artiklu quddiem vokali b’sing, bħal “l-uffiċċju”"),
        (r"ghandi|(?:is-)?sahha|(?:iċ-)?cifra|(?:iġ-)?gurnata|(?:iż-)?zieda",
         "iċċekkja l-ittri Maltin. Ikteb “għandi”, “saħħa”, “ċifra”, “ġurnata” jew “żieda”"),
    ],
}
QUOTE_PAIRS = {"“": "”"}

REFERENCE_BEFORE = re.compile(r"(?<!\w)(?:" + REFERENCE + r")\s+(?:[:#]\s*)?$", re.I)
CURRENCY_BEFORE = re.compile(r"(?:€|(?<!\w)EUR)\s*$")
QUANTITY_AFTER = re.compile(
    r"\s*(?:%|€|(?:" + "|".join((SYMBOL, UNIT_WORD, QUANTITY_WORD)) + r")(?![\w’'-]))", re.I
)
NUMBER = re.compile(
    r"(?<![\w.,/:-])[-−]?(?:\d{1,3}(?:[ \t\u00a0\u2009\u202f]\d{3})+(?:[.,]\d+)?|\d+(?:[.,]\d+)*)"
    r"(?!\d|[.,/:-]\d)"
)
ATTACHED_UNIT = re.compile(
    r"(?<![\w.,/:-])\d+(?:[.,]\d+)*(?:" + SYMBOL + r")(?![\w’'-])"
)
# Any straight apostrophe after a letter (ta', f'kamra, jista'), and before "il" ('il ġewwa).
STRAIGHT_APOSTROPHE = re.compile(r"(?<=\w)'|(?<!\w)'(?=il(?!\w))", re.I)
SPACE_BEFORE_MARK = re.compile(r"(?<=\S)[ \t\u00a0\u2009\u202f]+[?!]")


def extra_checks(line, prose, add):
    for match in PLAIN_LANGUAGE_ABBREVIATIONS.finditer(prose):
        add("warning", "16", ABBREVIATION_MESSAGE, prose, match)

    for match in NUMBER.finditer(prose):
        prefix = prose[:match.start()]
        if REFERENCE_BEFORE.search(prefix):
            continue
        if not (CURRENCY_BEFORE.search(prefix) or QUANTITY_AFTER.match(prose, match.end())):
            continue
        number = match.group().lstrip("-−")
        integer = number.split(".", 1)[0]
        if "," in number:
            add("warning", "20", DECIMAL_MESSAGE, prose, match)
        elif (integer.isdigit() and len(integer) >= 4) or re.search(r"[ \t\u2009]", integer):
            add("warning", "20", GROUP_MESSAGE, prose, match)

    for match in ATTACHED_UNIT.finditer(prose):
        add("warning", "20", "ħalli spazju bejn iċ-ċifra u s-simbolu tal-unità (2.5 km)", prose, match)
    for match in STRAIGHT_APOSTROPHE.finditer(prose):
        add("warning", "20", "uża l-apostrofu mgħawweġ (’)", prose, match)
    for match in SPACE_BEFORE_MARK.finditer(prose):
        add("warning", "20", "neħħi l-ispazju qabel is-sinjal tal-mistoqsija jew tal-esklamazzjoni", prose, match)


SELF_TESTS = {
    "good": [
        "Il-kunsill approva l-pjan fl-2025-03-12. Il-ġnien jiftaħ kuljum. Imla l-formola.",
        "Skont ir-rapport, il-pjan jista’ jiswa aktar. Il-ministru qal li forsi x-xogħol jieħu xahar.",
        "Ir-rapport isemmi 1.9 % u 5 000 persuna. Il-kumpanija nefqet 40 000.50 ewro.",
        "It-triq twila 2.5 km. Hemm triq oħra ta’ 2.5 kilometri. Il-kaxxa tiżen 2 kg.",
        "Il-bieb wiesa’ 0.9 m u jinfetaħ ’il ġewwa.",
        "Fis-sena 2024 inbnew 60 dar. Ara t-taqsima 4.3 u t-tabella 1.2. Daħħal il-kodiċi 5000.",
        "It-taqsima 5000 tirreferi għat-tabella 1.2. Fl-2024 inbnew 122 dar.",
        "L-uffiċċju jiftaħ fid-09.30 ta’ filgħodu. Iċ-ċifra tidher fil-figura 4.3.",
        "Għandi bżonn il-formola f’kamra ħdejn iż-żona tal-ġbir. Ara ċ-ċavetta.",
        "Il-kunsill talab rapport lest, talba lesta u żewġ rapporti lesti. Talba oħra għadha fil-kju.",
        "Il-vann ipparkja. L-iskrin juri n-numru. Tista’ tuża screen ieħor.",
        "Il-ministru qal “Jingħad li l-pjan falla; kien diżastru, eż. fil-bidu.”",
        "Il-kumitat qal “Jingħad li l-pjan falla.\nIr-rapport jgħid ‘diżastru’.” It-test jinsab fl-uffiċċju.",
        "Il-kap qal “L-uffiċċju jiftaħ.” Fejn tinsab il-formola?",
        "Il-kodiċi sahha123 jidher fuq il-formola. L-uffiċċju kiteb iċ-ċifra fuq it-tabella.",
        "Fis-sena 2024 mort għad-dar tas-sindku, lill-uffiċċju u ġot-triq. Ir-rapport ta’ Al-Nasr ħareġ.",
    ],
    "bad": [
        ("JINGĦAD li l-pjan se jieqaf.", [("warning", "4")]),
        ("Il-ministru FTAĦAR bir-riżultat.", [("warning", "6")]),
        ("Il-programm kien diżastru.", [("warning", "7")]),
        ("Il-kunsill ta bidu għall-kors. Kien hemm approssimattivament 60 persuna.", [("warning", "8")]),
        ("Il-kumpanija tat bidu għat-taħriġ.", [("warning", "8")]),
        ("L-applikanti huma mitluba jibagħtu l-formola.", [("warning", "17")]),
        ("Nirreferu għal talba lest.", [("warning", "19")]),
        ("Il-pjan hu lest; il-kunsill se jivvota għada.", [("error", "16")]),
        ("Il-kunsill — skont ir-rapport — se jiftaħ it-triq.", [("error", "16")]),
        ("Ir-rapport ikopri l-2020-2024.", [("warning", "16")]),
        ("Ibgħat kopja, eż. tal-formola.", [("warning", "16")]),
        ("Ibgħat id-data, il-ħin, EĊĊ.", [("warning", "16")]),
        ("Il-kunsill iltaqa’ fit-12/03/2024.", [("warning", "18")]),
        ("Il-kunsill iltaqa’ fit-12 ta’ Ġunju 2024.", [("warning", "18")]),
        ('Il-kap qal "L-uffiċċju jiftaħ."', [("warning", "20")]),
        ("Il-kap qal “ L-uffiċċju jiftaħ. ”", [("warning", "20")]),
        ("L-uffiċċju ħa nota ta' dak li ġara.", [("warning", "20")]),
        ("Daħħal il-formola f'kaxxa.", [("warning", "20")]),
        ("Il-kunsill jista' jiddeċiedi.", [("warning", "20")]),
        ("Il-bieb jinfetaħ 'il barra.", [("warning", "20")]),
        ("L-uffiċċju qiegħed f’il-żona.", [("warning", "20")]),
        ("Ejja l’uffiċċju.", [("warning", "20")]),
        ("Ir-rapport ħareġ fil-sena 2024.", [("warning", "20")]),
        ("Mort għall-dar tal-sindku.", [("warning", "20")]),
        ("GHANDI bżonn kopja.", [("warning", "20")]),
        ("Il-kors hu dwar is-sahha.", [("warning", "20")]),
        ("It-triq twila 2,5 kilometri.", [("warning", "20")]),
        ("Skont ir-rapport, ġew 5,000 persuna.", [("warning", "20")]),
        ("L-ispiża kienet €5000.", [("warning", "20")]),
        ("Skont ir-rapport, ġew 5 000 persuna.", [("warning", "20")]),
        ("Is-sehem tela’ għal 1.9%.", [("warning", "20")]),
        ("It-triq twila 2.5km.", [("warning", "20")]),
        ("Fejn hu r-rapport ?", [("warning", "20")]),
    ],
}
