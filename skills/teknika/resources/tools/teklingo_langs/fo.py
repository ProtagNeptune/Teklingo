"""Greitt føroyskt (standard written Faroese) for the Teklingo linter.

Word checks follow rules/GREITT-FOROYSKT.md. The writing conventions use
Málráðið's Stavsetingarreglur and Málslig ráð. See SOURCES.md.

MIT licence, like the rest of Teklingo.
"""

import re

CODE = "fo"
RULES_FILENAME = "GREITT-FOROYSKT"

LEGAL_REVIEW = (
    ("ákærdur", "ákærd", "dømdur fyri", "dømd fyri"),
    "Kanna kelduna, svarið og hvar málið stendur.",
)

WORDS = [
    ("4", r"tað\s+(?:sigst|frættist),?\s+at",
     "Kanna, hvør sigur tað. Nevn kelduna ella tak setningin burtur."),
    ("6", r"viðurkenn(?:a|ir|di|du)|viðurkent|reyp(?:a|ar|aði|aðu|að)|miseydn(?:ast|aðist|að)",
     "Kanna, um sagnorðið leggur eina meting aftrat. Skriva til dømis “segði” ella “rakk ikki málinum”."),
    ("7", r"gøl(?:a|an|u|una|uni|unnar|ur|urnar|um|unum)|skomm(?:in|ina|ini)?|endiliga|bert(?=\s+(?:umleið\s+)?\d)",
     "Kanna, um orðið leggur eina meting aftrat. Gev talið ella sig, hvat hendi."),
    ("8", r"við\s+tí\s+endamáli\s+at|vert\s+er\s+at\s+nevna|framsend(?:a|ir|i|u|t|ur)?",
     "Kanna, um tú kanst brúka færri orð ella eitt vanligari orð."),
    ("17", r"tygum|tygara|(?:umsøkjarin|brúkarin)\s+skal",
     "Brúka “tú”, um boðini eru til tann, sum lesur."),
]

# Rule 16. The spelled-out forms are in the rules file.
ABBREVIATIONS = r"(?i:t\.\s*d\.|t\.\s*e\.|o\.\s*s\.\s*fr\.|m\.\s*a\.)"

MONTHS = "januar|februar|mars|apríl|mai|juni|juli|august|september|oktober|november|desember"
DATES = [
    r"\b\d{1,2}([./-])\d{1,2}\1\d{4}\b",
    r"\b\d{1,2}/\d{1,2}(?:-\s*|\s+)\d{4}\b",
    r"\b\d{1,2}\.?\s+(?:" + MONTHS + r")\s+\d{4}\b",
]

MESSAGES = (
    "Set punktum í staðin fyri semikolon.",
    "Brúka punktum ella bind setningarnar saman við einum orði.",
    "Skriva styttingina út. Til dømis “til dømis” ella “tað er”.",
    "Brúka YYYY-MM-DD til fullar dagfestingar.",
)
RANGE_MESSAGE = "Skriva “frá 2020 til 2024” um tíðarskeiðið."
ITALIC_NOTE = " (í skákskrift. Leiðbeiningin er fyri tín egna tekst)"
SENTENCE_MESSAGE = "Setningurin hevur {count} orð. Být hann sundur, um neyvleikin loyvir tí."  # rule 13
SUMMARY_MESSAGE = "Villur: {errors}. Ávaringar: {warnings}. Eitt tal er ikki ein dómur."

TYPOGRAPHY = {
    "semicolon_level": "warning",  # Málráðið permits it. Teklingo prefers two sentences.
    "quotes": "“”",
    "quote_message": "Brúka gásareyguni “…” í hesum sniðinum.",
    "quote_space_message": "Tak millumrúmið innan fyri gásareyguni burtur.",
    "decimal_message": "Brúka komma í desimaltølum. Skriva 1,9.",
    "group_message": "Být nøgdina í bólkar við trimum siffrum. Skriva til dømis 40.000.",
    # Málráðið accepts both a dot and a space between groups of digits.
    "group_separator": ".",
    "group_min_digits": 4,
    "year_before": r"ár|árið|í|frá|til|síðan|síðani|undan|eftir",
    "percent_message": "Kanna, at millumrúmið framman fyri % heldur tali og prosenttekni á somu linju. Skriva 1,9 %.",
    "spelling": [
        (r"trýggir|trýggjar", "Brúka í í bendingunum “tríggir” og “tríggjar”."),
    ],
    "reference": (
        r"partur|part(?:i|inum|urin)?|kapittul|kapitli|brot(?:ið|i)?|regl(?:a|u|an|uni|urnar)"
        r"|talv(?:a|u|an|uni)|mynd(?:in|ini)?|grein(?:in|ini)?|síða|síðu|punkt(?:ið|i)?"
        r"|útgáv(?:a|u|an|uni)|nummar(?:ið)?|nr\.|kot(?:a|u|an|uni)|kl\.|klokkan|§"
    ),
    "list_join": r"og|ella",  # a reference word covers a list: 2.1 og 2.2
    "quantity": (
        r"kr|krón(?:a|u|ur)|millión(?:ir)?|milljarð(?:ur|ar)?|prosent(?:stig)?"
        r"|met(?:ur|rar)|kilomet(?:ur|rar)|kilogramm|litur|litrar|tons?|eintøk|fólk|hús|ljós|pláss"
    ),
}

# Include the straight pair for verbatim quotes that wrap onto another line.
QUOTE_PAIRS = {"“": "”", '"': '"'}

UNIT_WITHOUT_SPACE = re.compile(r"(?<![\w.,/-])\d+(?:,\d+)?(?:kg|km|cm|mm|mg|g|m|l)(?![\w’'/])")
STRAIGHT_APOSTROPHE = re.compile(r"(?<![\w’'])(?:\d+|[A-Z]{2,}|sms)'[a-záðíóúýæø]+(?![\w’'])")
SPACE_BEFORE_END_MARK = re.compile(r"(?<=[\w)”])[^\S\n]+(?=[?!])")


def extra_checks(line, prose, add):
    for match in UNIT_WITHOUT_SPACE.finditer(prose):
        add("warning", "20", "Set millumrúm millum talið og mátið. Skriva til dømis 3,5 km.", prose, match)
    for match in STRAIGHT_APOSTROPHE.finditer(prose):
        add("warning", "20", "Brúka burturfalsmerkið ’, tá ið tú setur eina ending á.", prose, match)
    for match in SPACE_BEFORE_END_MARK.finditer(prose):
        add("warning", "20", "Tak millumrúmið framman fyri spurnarteknið ella rópiteknið burtur.", prose, match)


SELF_TESTS = {
    "good": [
        "Býráðið samtykti fíggjarætlanina 2025-03-12. Lógin ásetur eitt gjald. Tú skalt senda oyðublaðið.",
        "Sambært frágreiðingini kann arbeiðið kosta meira. Stjórin segði, at arbeiðið møguliga verður seinkað.",
        "Í 2025 brúkti kommunan 40.000 krónur. Roknskapurin vísir 5.000 kr. í inntøku og 1,9 % í vøkstri.",
        "Frágreiðingin gevur eitt tal á 40 000. Málið er 5 000 eintøk.",
        "Leiðin er 3,5 km long. Sekkurin vigar 1,9 kg. Ein 7’ari stendur á skeltinum.",
        "Partur 2.3 og talva 1.2 vísa kelduna. Fundurin byrjar kl. 10.30. Málið er nevnt í talvu 2.1.",
        "Í 2025 fekk skjalið nummar 5000. Býráðið hevur havt hesa skrá síðan 2020.",
        "Áðrenn tú fert úr húsunum, kanst tú lesa sms’ið. Skriva tríggjar bøkur og trý kort.",
        "Høllin er opin. Á skeltinum stendur “NÝTT” og “Í GILDI”. Skúlans bókasavn er opið.",
        "Er høllin opin? Kom inn! Uppgerðin vísir 2025 (?) við talvuna.",
        "Á skránni er eitt sms-boð um 1970-árini. Vit hava tvey kort og tvær tekningar.",
        "Ráðharrin segði “Tað sigst, at tað var ein skomm, og at nevndin miseydnaðist”.",
        "Frágreiðingin sigur “Tað frættist,\nat nevndin endiliga kom”. Eg havi lisið hana.",
        "Høllin kostar 1,9 milliónir krónur. Tað er kalt, og í 2025 var 1,5 km av vegnum opin.",
    ],
    "bad": [
        ("Tað sigst, at brúgvin er opin.", [("warning", "4")]),
        ("Tað frættist, at brúgvin er opin.", [("warning", "4")]),
        ("Stjórin viðurkendi brekið og reypaði av søluni.", [("warning", "6")]),
        ("Býráðið samtykti endiliga ætlanina.", [("warning", "7")]),
        ("Bert 3 % av plássunum vórðu brúkt.", [("warning", "7")]),
        ("Tað var ein skomm.", [("warning", "7")]),
        ("Ráðið skrivaði við tí endamáli at fáa viðmerkingar.", [("warning", "8")]),
        ("Vit kunnu framsenda boðini.", [("warning", "8")]),
        ("Vert er at nevna, at gjaldið er hækkað.", [("warning", "8")]),
        ("Umsøkjarin skal senda oyðublaðið.", [("warning", "17")]),
        ("Tygum kunnu senda oyðublaðið.", [("warning", "17")]),
        ("Roknskapurin er liðugur; hann er tøkur.", [("warning", "16")]),
        ("Ætlanin – sambært nevndini – er liðug.", [("error", "16")]),
        ("Ætlanin var í gildi 2020–2024.", [("warning", "16")]),
        ("T.d. stendur tað í frágreiðingini.", [("error", "16")]),
        ("T.e. dagurin, tá ið arbeiðið byrjar.", [("error", "16")]),
        ("Her eru skúlarnir, hallirnar o.s.fr.", [("error", "16")]),
        ("Býráðið samtykti m.a. fíggjarætlanina.", [("error", "16")]),
        ("Býráðið hevði fund 12/03/2025.", [("warning", "18")]),
        ("Býráðið hevði fund 12/3-2025.", [("warning", "18")]),
        ("Býráðið hevði fund 12. mars 2025.", [("warning", "18")]),
        ('Hon skrivaði "Í gildi".', [("warning", "20")]),
        ("Hon skrivaði “ Í gildi ”.", [("warning", "20")]),
        ("Er høllin opin ? Kom inn !", [("warning", "20")]),
        ("Leiðin er 1.5km long.", [("error", "20")]),
        ("Sambært roknskapinum er talið 1.9.", [("warning", "20")]),
        ("Leiðin er 3,5km long.", [("warning", "20")]),
        ("Roknskapurin vísir 25%.", [("warning", "20")]),
        ("Roknskapurin vísir 25 %.", [("warning", "20")]),
        ("Tað kostar 45000 krónur.", [("warning", "20")]),
        ("Tað kostar 5000 krónur.", [("warning", "20")]),
        ("Skrivstovan sendi sms'ið í gjár.", [("warning", "20")]),
        ("Á skeltinum stendur ein 7'ari.", [("warning", "20")]),
        ("HB'arin skoraði tvey mál.", [("warning", "20")]),
        ("Vit hava trýggjar bøkur.", [("warning", "20")]),
        ("Nevndin skrivaði “tað var ein skomm” í frágreiðingini. Endiliga kom hon út.", [("warning", "7")]),
        (" ".join(["orð"] * 26) + ".", [("warning", "13")]),
    ],
}
