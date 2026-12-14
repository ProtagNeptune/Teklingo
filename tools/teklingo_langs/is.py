"""Skýr íslenska (standard written Icelandic) for the Teklingo linter.

See rules/SKYR-ISLENSKA.md and SOURCES.md for the sources and conventions.
The vocabulary checks ask the writer to review the context.

MIT licence, like the rest of Teklingo.
"""

import re

CODE = "is"
RULES_FILENAME = "SKYR-ISLENSKA"

LEGAL_REVIEW = (
    ("ákærður fyrir", "ákærð fyrir", "dæmdur fyrir", "dæmd fyrir"),
    "Athugaðu heimildina, svarið og stöðu málsins.",
)

WORDS = [
    (
        "4",
        r"hermt er að|sagt er að|sögusagnir herma|að sögn ónafngreindra heimildarmanna"
        r"|ku\s+(?:vera|hafa)"
        r"|munu?\s+hafa\s+(?:(?:ekki|líka|einnig|þegar|aldrei|oft|lengi|enn)\s+)?"
        r"(?!(?:samband|samráð|áhrif|eftirlit|umsjón|forgang|umboð|leyfi|tækifæri|aðgang|rétt|kostnað|þörf|gagn|áhuga|í huga)(?!\w))"
        r"\w+(?:ið|t|ð|st)",
        "Athugaðu hvort þetta sé orðrómur. Nefndu hver segir frá eða slepptu fullyrðingunni.",
    ),
    (
        "6",
        r"fullyrt(?:i|ir|irðu|u)|fullyrðir|viðurkenn(?:di(?:r|rðu)?|ir)(?!\s+(?:sjálfstæði|móttöku)\b)"
        r"|montaði(?:r|rðu)? sig|montuðu sig|montar sig|mistókst gjörsamlega"
        r"|kúvent(?:i|ir|irðu|u)|kúvendir",
        "Athugaðu hvort sögnin feli í sér mat. Lýstu því sem gerðist.",
    ),
    (
        "7",
        r"hneyksl\w*|hörmung\w*|svívirðileg\w*|svokölluð\w*|svokallað\w*|svokallaður"
        r"|loksins|(?:aðeins|einungis)(?=\s+\d)",
        "Athugaðu hvort orðið feli í sér mat. Gefðu töluna eða lýstu atvikinu.",
    ),
    (
        "8",
        r"hefja innleiðingu|í því skyni að|rétt er að geta þess|framkvæma greiningu á",
        "Notaðu algengara orðalag ef það heldur merkingunni.",
    ),
    (
        "17",
        r"umsækjendum er gert að|yður|yðar",
        "Notaðu „þú“ eða boðhátt ef setningin ávarpar lesandann.",
    ),
    (
        "19",
        r"tvem(?:ur)?",
        "Athugaðu beyginguna. Þágufall af „tveir“ er „tveim“ eða „tveimur“.",
    ),
]

ABBREVIATIONS = (
    r"[tT]\.\s*[dD]\.|[þÞ]\.\s*[eE]\.(?:\s*[aA]\.\s*[sS]\.)?"
    r"|[oO]\.\s*[sS]\.\s*[fF][rR][vV]\."
    r"|[eE]\.\s*[þÞ]\.\s*[hH]\.|[aA]\.\s*[mM]\.\s*[kK]\."
)
MONTH = (
    r"janúar|febrúar|mars|apríl|maí|júní|júlí|ágúst"
    r"|september|október|nóvember|desember"
)
DATES = [
    r"\b\d{1,2}([/.-])\d{1,2}\1\d{4}\b",
    r"\b\d{1,2}\.\s+(?:" + MONTH + r")\s+\d{4}\b",
]

MESSAGES = (
    "Skiptu semíkommunni út fyrir punkt eða tengiorð.",
    "Skiptu strikinu út fyrir punkt eða tengiorð.",
    "Skrifaðu orðasambandið fullum stöfum.",
    "Skrifaðu fulla dagsetningu á sniðinu ÁÁÁÁ-MM-DD.",
)
RANGE_MESSAGE = "Skrifaðu tímabilið með orðum, til dæmis „frá 2020 til 2024“."
ITALIC_NOTE = " (Ef þetta er heiti rits skaltu halda rithætti heimildarinnar.)"
SENTENCE_MESSAGE = "Setningin er {count} orð. Skiptu henni, nema nákvæmni krefjist þess."  # rule 13
SUMMARY_MESSAGE = "Villur: {errors}. Viðvaranir: {warnings}. Talning er ekki dómur."
GROUP_MESSAGE = "Aðgreindu þriggja stafa hópa í magni með punkti, til dæmis 5.000."

TYPOGRAPHY = {
    "quotes": "„“",
    "quote_message": "Notaðu íslenskar gæsalappir, „svona“.",
    "quote_space_message": "Taktu bilin innan við gæsalappirnar út.",
    "decimal_message": "Notaðu kommu í tugabroti, til dæmis 1,9.",
    "group_message": GROUP_MESSAGE,
    "group_min_digits": 4,
    "group_separator": ".",
    "year_before": r"árið|árin|ársins",
    "percent_message": "Settu prósentumerkið beint á eftir tölunni, til dæmis 1,9%.",
    "percent_attached": True,
    "reference": (
        r"kafl(?:i|a|ar|anum)|grein(?:in|ar|inni)?|gr\."
        r"|t(?:afl(?:a|an)|öfl(?:u|unni|ur|um))|mynd(?:in|inni|ir)?"
        r"|regl(?:a|u|ur)|lið(?:ur|num|ir)?|útgáf(?:a|u|an|ur)|nr\.|kóði|auðkenni|§"
        r"|köfl(?:um|unum)|kafl(?:ana|anna|arnir)|greinum|töflum|liðum|myndum"
        r"|kt\.|kennitöl(?:u|una)|kennitala|sím(?:i|a|anúmer(?:i|ið)?)|reikningsnúmer(?:i|ið)?"
    ),
    # Clock times: kl. 8.30, klukkan 14.00, frá 8.30 til 16.00.
    "time_before": r"kl\.|klukkan",
    "time_from": r"frá",
    "time_to": r"til",
    "list_join": r"og|eða",  # a reference word covers a list: 2.1 og 2.2
    "quantity": (
        r"kr(?:ón(?:a|ur|u|um|na))?|evr(?:a|u|ur)|milljón(?:ir|um|a)?"
        r"|milljarð(?:ur|ar|a|i|inum|num)?|metrar?|metr(?:i|a|um)|prósent(?:a|u|ur|um|ustig)?"
    ),
    "spelling": [
        (r"þad|þvi|thad|þjod", "Athugaðu íslensku stafina og broddana. Dæmi eru „það“, „því“ og „þjóð“."),
    ],
}
QUOTE_PAIRS = {"„": "“"}

# The handbook's style uses a point. Space grouping also occurs in Icelandic.
SPACE_GROUP = re.compile(r"(?<![\w.,/+-])\d{1,3}(?:[ \u00a0\u2009\u202f]\d{3})+(?!\w|[./-]\d)")
ATTACHED_UNIT = re.compile(r"(?<=\d)(?:km|cm|mm|kg|mg|ha|°[CF])\b(?![-’'])")
STRAIGHT_ELISION = re.compile(r"(?<!\w)'\d{2}\b")
GROUPED_YEAR = re.compile(r"\b(?:árið|ársins)\s+\d\.\d{3}(?!\w|[.,/-]\d)", re.IGNORECASE)
PUNCT_SPACE = re.compile(r"(?<=[\w“”»%])[ \t\u00a0\u202f]+[?!](?![?!])")


def extra_checks(line, prose, add):
    for match in SPACE_GROUP.finditer(prose):
        add("warning", "20", GROUP_MESSAGE, prose, match)
    for match in ATTACHED_UNIT.finditer(prose):
        add("warning", "20", "Hafðu bil á milli tölu og mælieiningar.", prose, match)
    for match in STRAIGHT_ELISION.finditer(prose):
        add("warning", "20", "Notaðu bogið úrfellingarmerki (’).", prose, match)
    for match in GROUPED_YEAR.finditer(prose):
        add("warning", "20", "Skrifaðu tölustafi ártals án punktaskila.", prose, match)
    for match in PUNCT_SPACE.finditer(prose):
        add("warning", "20", "Taktu bilið á undan spurningarmerki eða upphrópunarmerki út.", prose, match)


SELF_TESTS = {
    "good": [
        # Clock times, references in a list, codes and nested quotes (core options).
        'Í köflum 2.1 og 2.2 er sama talan. Opið er frá 8.30 til 16.00.',
        "Bæjarráðið samþykkti áætlunina 2024-03-12. Nú gildir hún um 5.000 erindi.",
        "Samkvæmt skýrslu gæti verkið kostað meira. Nefndin segir að kostnaður geti aukist ef verkið tefst.",
        "Kafli 4.3 og tafla 1.2 sýna mælinguna. Í töflu 2.4 er sama tala. Opnað er kl. 8.30.",
        "Árið 2024 var vegurinn 1,9 km. Skammturinn vegur 2,5 kg og hitinn mælist 4 °C. Hlutfallið er 2,4%.",
        "Kóði 5000 á við. Á milli stöðva eru 3,5 km. Einingin er metrar.",
        "Í köflum 2.1 og töflum 3.4 er fjallað um gjöldin. Sími 5451000 og kt. 5501692829 eiga við.",
        "Þú þarft að skrá þig. Sendu eyðublaðið. Ég þakka þér.",
        "Skrifstofan svaraði tveim beiðnum og sendi tveimur teymum afrit.",
        "Skrifstofan mun hafa samband við þig. Nefndin mun hafa samráð við íbúa.",
        "Þjóð, þjóð, ÆFING, ÖFLUN og skráning. Talan ’86 merkir stytt ártal. O’Neil er nafn.",
        "Hvað sagði nefndin? Komdu inn! Dagsetningin var 1842 (?).",
        "„Sagt er að áætlunin hafi loksins verið samþykkt; hún var kynnt t.d. í gær,“ sagði ráðherrann.",
        "Skýrslan segir „Áætlunin mistókst gjörsamlega;\nráðherrann viðurkenndi það“. Nefndin las skýrsluna.",
    ],
    "bad": [
        ("Hermt er að brúnni hafi verið lokað.", [("warning", "4")]),
        ("Ráðherrann viðurkenndi villuna.", [("warning", "6")]),
        ("Þingmennirnir fullyrtu að tillagan væri tilbúin.", [("warning", "6")]),
        ("Ráðherrann mun hafa fengið skýrsluna.", [("warning", "4")]),
        ("Loksins var áætlunin samþykkt.", [("warning", "7")]),
        ("Nefndin kom saman í því skyni að ræða tillöguna.", [("warning", "8")]),
        ("Umsækjendum er gert að senda eyðublaðið.", [("warning", "17")]),
        ("Skrifstofan svaraði tvemur beiðnum.", [("warning", "19")]),
        ("Ráðið sér um skráninguna; skrifstofan svarar.", [("error", "16")]),
        ("Tillagan – sem nefndin samdi – er tilbúin.", [("error", "16")]),
        ("Notaðu t.d. fyrstu síðu skjalsins.", [("error", "16")]),
        ("Notaðu þ.e. rétta útgáfu.", [("error", "16")]),
        ("Notaðu þ.e.a.s. rétta útgáfu.", [("error", "16")]),
        ("Hér eru gögn o.s.frv.", [("error", "16")]),
        ("Hér eru vottorð e.þ.h.", [("error", "16")]),
        ("Hér eru a.m.k. þrjú skjöl.", [("error", "16")]),
        ("Áætlunin gilti 2020–2024.", [("warning", "16")]),
        ("Verkið hófst 12.03.2024.", [("warning", "18")]),
        ("Verkið hófst 12. mars 2024.", [("warning", "18")]),
        ('Fundargerðin segir "já".', [("warning", "20")]),
        ("Fundargerðin segir „ já “.", [("warning", "20")]),
        ("Töf er skráð í „fundargerðinni“. Ráðið montaði sig.", [("warning", "6")]),
        ("Hæðin er 1.9 m.", [("error", "20")]),
        ("Fjarlægðin er 1.9 samkvæmt kortinu.", [("warning", "20")]),
        ("Vegurinn er 1,9km.", [("warning", "20")]),
        ("Kostnaðurinn var 5000 krónur.", [("warning", "20")]),
        ("Í salnum voru 5 000 gestir.", [("warning", "20")]),
        ("Skráin var gefin út árið 2.024.", [("warning", "20")]),
        ("Hlutfallið er 2,4 %.", [("warning", "20")]),
        ("Verkinu lauk '86.", [("warning", "20")]),
        ("Þad segir skýrslan.", [("warning", "20")]),
        ("Hvað segir nefndin ?", [("warning", "20")]),
        (" ".join(["orð"] * 26) + ".", [("warning", "13")]),
    ],
}
