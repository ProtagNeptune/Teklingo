"""Provençal Occitan, Mistralian spelling (Prouvençau Clar) module for the Teklingo linter."""
import re

CODE = "oc-provenc-grmistr"
RULES_FILENAME = "PROUVENCAU-CLAR"

LEGAL_REVIEW = (
    ("acusa de", "acusado de", "coundana", "coundanado"),
    "Verificas la font, la responso e l’estat de l’afaire.",
)

WORDS = [
    (
        "4",
        r"(?:aurié|aurien|sarié|sarien)\s+(?:(?:deja|tambèn|pas)\s+)?(?:esta(?:do)?\s+)?(?!esta(?:do)?(?!\w))"
        r"(?:recebu(?:do)?|aprouva(?:do)?|signa(?:do)?|escoundu(?:do)?|vouta(?:do)?|basti(?:do)?"
        r"|paga(?:do)?|manda(?:do)?|coupa(?:do)?|sarra(?:do)?|dubert(?:o)?|perdu(?:do)?"
        r"|tengu(?:do)?|chausi(?:do)?|cambia(?:do)?|decida(?:do)?|publica(?:do)?"
        r"|retarda(?:do)?|passa(?:do)?|vengu(?:do)?|fa(?:cho)?|di(?:cho)?|escri(?:cho)?"
        r"|pres(?:o)?|mes(?:o)?|degu(?:do)?|pouscu(?:do)?|vougu(?:do)?|fissa(?:do)?"
        r"|anouncia(?:do)?|declara(?:do)?|establi(?:do)?|suprema(?:do)?|baissa(?:do)?|mounta(?:do)?)"
        r"|segound\s+d['’]ùnis?\s+enfourmacioun|segound\s+de\s+brut"
        r"|se\s+dis\s+que|parèis\s+que|presumadamen|supousadamen",
        "verificas lou fa e endicas la font",
    ),
    (
        "6",
        r"pretènd\w*|pretend\w*"
        r"|avou(?:a|o|on|an|as|e|es|ère(?:s)?|è|èron)"
        r"|(?:a|an|avié|avien)\s+(?:ames|recouneigu|fali)"
        r"|se\s+vant\w*|s['’](?:es|èro)\s+vanta(?:do)?|se\s+soun\s+vanta(?:do)?"
        r"|falis(?:s\w*)?|faligu\w*|virado\s+de\s+bordo|viro-vòuto",
        "verificas se lou verbe esprimo un jujamen",
    ),
    (
        "7",
        r"mess[oò]rg[oa]|mentido|traïsoun|escandale|escàndou|desastre"
        r"|vergougnous(?:o|amen)?|pretendu(?:do)?|soi-disant|enfin"
        r"|soulamen(?=\s+(?:(?:lou|la|li|lis|un|uno|de|d['’])\s+)?\d)"
        r"|maugrat|massiéu|massivo|espetaclous(?:o)?|espetaculàri",
        "verificas se lou mot esprimo un jujamen",
    ),
    (
        "8",
        r"utilis\w*|aprouximativamen|aprouchemativamen"
        r"|afin\s+de|afin\s+d['’]\w+|ulteriouramen|poustèriouramen"
        r"|significatiéu|significativo|roubust[eo]?|cruciau|crucialo"
        r"|couvèn\s+de\s+nouta\s+que|vau\s+la\s+peno\s+de\s+nouta\s+que"
        r"|proucedi\s+à|proucedis\s+à|meso\s+en\s+obro",
        "cercas un mot courènt",
    ),
    (
        "15",
        r"siguère|siguères|siguè|siguerian|siguerias|siguèron"
        r"|aguère|aguères|aguè|aguerian|aguerias|aguèron"
        r"|diguère|diguères|diguè|diguerian|diguerias|diguèron"
        r"|faguère|faguères|faguè|faguerian|faguerias|faguèron"
        r"|venguè(?:re|res|ron)?|prenguè(?:re|res|ron)?|escriguè(?:re|res|ron)?"
        r"|pousquè(?:re|res|ron)?|vouguè(?:re|res|ron)?|deguè(?:re|res|ron)?"
        r"|\w+iguè(?:re|res|ron)?|\w+èron"
        r"|(?:aprouv|vout|public|sign|anounci|declar|present|sarr|acoumenc"
        r"|coup|cre|pag|mand|cambi|revis|demand|moustr|doun|pass|arrib"
        r"|baiss|mount|parl|retir|decid)è(?:re|res)?",
        "passat simple: verificas se lou passat coumpausa gardo lou sèns",
    ),
    (
        "17",
        r"tu|es\s+prega\s+de|es\s+demanda\s+i"
        r"|l['’]usagié\s+dèu|lis\s+usagié\s+dèvon"
        r"|lou\s+demandaire\s+dèu|li\s+demandaire\s+dèvon",
        "adreissas-vous direitamen au leitour emé «vous»",
    ),
]

ABBREVIATIONS = r"[pP]\.\s*ex\.|[pP]\.\s*es\.|[cC]\.-à-d\.|[eE]tc\.|[cC]fr?\.|[iI]\.\s*e\.|[eE]\.\s*g\."

MONTHS = (
    r"janvié|febrié|mars|abriéu|mai|jun|juliet|avoust|agoust|setèmbre|outobre|nouvèmbre|desèmbre"
)

DATES = [
    r"\b\d{1,2}([/.])\d{1,2}\1\d{4}\b",
    r"\b\d{1,2}-\d{1,2}-\d{4}\b",
    r"\b\d{1,2}(?:er|ié)?\s+(?:de\s+|d['’])?(?:" + MONTHS + r")\s+(?:de\s+)?\d{4}\b",
]

MESSAGES = (
    "ramplaças lou pount-virgulo pèr un pount",
    "tiret emplega coume pountuacioun",
    "escrivès l’espressioun entiero",
    "emplegas AAAA-MM-JJ pèr uno dato coumpleto",
)

RANGE_MESSAGE = "escrivès l’intervale entié, pèr eisèmple «de 2020 à 2024»"
ITALIC_NOTE = " (en itali. Leissas l’avis de cousta s’es un titre)"
SENTENCE_MESSAGE = "{count} mot: coupas la fraso, franc se l’eisatitudo lou demando"  # rule 13
SUMMARY_MESSAGE = "Errour: {errors}. Avis: {warnings}. Un comte es pas un jujamen."

TYPOGRAPHY = {
    "quotes": "«»",
    "quote_message": "emplegas li guihéumet «…» pèr li citacioun de proumié nivèu",
    "quote_space_message": "levas lis espàci dedins li guihéumet",
    "decimal_message": "emplegas la virgulo pèr li decimau",
    "group_message": "pèr li quantita separas li group de tres chifro emé un espàci insecable",
    "group_min_digits": 4,
    "year_before": r"en|dóu|despièi|fin\s+qu['’]à|jusqu['’]à|l['’]an|an|annado|dins|de",
    "percent_message": "verificas l’espàci insecable davans %",
    "spelling": [
        (
            r"lo|los|dels|als|amb|per|dou|provençau|provencau|\w+(?:acion|icion|ucion|ccion)",
            "verificas la grafìo mistralenco (lou, li, di, i, emé, pèr, dóu, prouvençau, -cioun)",
        ),
        (r"[^\W\d_]+'[^\W\d_]+", "emplegas l’apoustrofo tipougrafico (’)"),
    ],
    "reference": (
        r"seicioun|article|paragrafo|capìtou|pount|règlo|leiçoun"
        r"|versioun|anèisse|tablèu|ligno|figuro|code|pajo"
    ),
    "list_join": r"e|o",  # a reference word covers a list: 2.1 e 2.2
    "quantity": r"éuro|dòlar|milioun|miliard|plaço|loujamen|persouno|emplé|proujèt",
}

QUOTE_PAIRS = {"«": "»", "“": "”"}

STRAIGHT_APOSTROPHE_QUOTE = re.compile(r"(?<![\w'’])[ldmtnsc]'(?=[«“])", re.I)


def extra_checks(line, prose, add):
    for m in STRAIGHT_APOSTROPHE_QUOTE.finditer(prose):
        add("warning", "20", "emplegas l’apoustrofo tipougrafico (’)", prose, m)


SELF_TESTS = {
    "good": [
        "L’assemblado a vouta la lèi lou 2024-03-12. Lou plan touco 40\u00a0000 loujamen. "
        "La part es de 1,9\u00a0%. La chifro es dins lou tablèu 1.2.",
        "L’oufice douno la chifro dins la seicioun 4.3. Lou code 5000 es à la pajo 1423. La ligno 4.2 douno lou titre.",
        "Lou tèste dis «La ligno “Estat ‘Tengudo’” es dins lou tablèu». Avès besoun d’un comte gratuit.",
        "Lou raport cito «Pretènd que lou desastre; etc. es verai» e apound «Maugrat lou retard;\n"
        "avèn ajoun la toco».",
        "Lou plan poudrié cousta mai. Sarié mai car. Aurié besoun d’uno revisioun.",
        "Lou sac peso 1,5\u00a0kg e la distànci es de 10\u00a0km. Lou budget es de 5\u00a0000 éuro.",
        "En 2024 lou gouvernamen a aprouva lou plan. De 2020 à 2024 li dounado mostron li resultat.",
        "Tóuti li règlo dóu prouvençau roudanen emplègon li chifro emé la font. À, È, É, Ò, Ó, ì, ù, ç.",
        "Dos proumesso tengudo e dous engajamen tengu soun dins la listo d’abriéu. Li coumuno s’aissòcion pèr durbi uno biblioutèco.",
    ],
    "bad": [
        (
            "Lou menistre aurié recebu lou raport; a avoua lou desastre. Lou counsèu aprouvè lou plan. "
            "Tu podes utilisa lou fourmulàri. Lou taus es de 1.9\u00a0%, p. ex. despièi lou 12 de mars de 2024.",
            [
                ("warning", "4"),
                ("error", "16"),
                ("warning", "6"),
                ("warning", "7"),
                ("warning", "15"),
                ("warning", "17"),
                ("warning", "8"),
                ("error", "20"),
                ("warning", "18"),
            ],
        ),
        (
            "Lou sac peso 1.5 kg.",
            [("error", "20")],
        ),
        (
            "Lou taux es de 1.5.",
            [("warning", "20")],
        ),
        (
            "L'oufice a recebu lou raport.",
            [("warning", "20")],
        ),
        (
            "Lou raport parlo d'«electricita».",
            [("warning", "20")],
        ),
        (
            "Lo raport per 2024 amb la declaracion dou provençau.",
            [("warning", "20")],
        ),
        (
            "Lou raport dis \"oui\".",
            [("warning", "20")],
        ),
        (
            "Lou raport dis « noun ».",
            [("warning", "20")],
        ),
        (
            "Lou counsèu a douna 5.000 éuro.",
            [("warning", "20")],
        ),
        (
            "Lou raport endico 4 000 plaço.",
            [("warning", "20")],
        ),
        (
            "La part es de 30%.",
            [("warning", "20")],
        ),
        (
            "Se dis que lou direitour s’es vanta, e lou 1er d’abriéu 2024 a fali.",
            [("warning", "4"), ("warning", "6"), ("warning", "18")],
        ),
        (
            "Li demandaire dèvon manda lou tèste — emé 5000 plaço — davans lou 12/03/2024, etc.",
            [("warning", "17"), ("error", "16"), ("warning", "20"), ("warning", "18")],
        ),
        (
            "Lou gouvernamen vai proucedi à revisa soulamen 30\u00a0000 cas, cf. 2020–2024.",
            [("warning", "8"), ("warning", "7"), ("error", "16"), ("warning", "16")],
        ),
        (
            "Lou counsèu municipau durbiguè lou pont lou 12-04-2024.",
            [("warning", "15"), ("warning", "18")],
        ),
        (
            " ".join(["mot"] * 28) + ".",
            [("warning", "13")],
        ),
    ],
}
