"""Provençau Clar (Provençal Occitan, classical spelling) linter module.

Written variety: General Provençal Occitan in classical spelling
(oc-provenc-grclass), based on Lo Congrès permanent de la lenga occitana
and the Preconizacions del Conselh de la Lenga Occitana (2007, section 18).

Standard library only. MIT licence, like the rest of Teklingo.
"""
import re

CODE = "oc-provenc-grclass"
RULES_FILENAME = "PROVENCAU-CLAR"

LEGAL_REVIEW = (
    ("acusat de", "acusada de", "condamnat", "condamnada"),
    "Verificatz la fònt, la respònsa e l’estat de l’afaire.",
)

WORDS = [
    (
        "4",
        r"(?:auriá|aurián|seriá|serián)\s+(?:(?:ja|tanben|puei|pas)\s+)?"
        r"(?:estat(?:s)?\s+|estad(?:a|as)\s+)?"
        r"(?!estat(?:s)?(?!\w))(?!estad(?:a|as)(?!\w))"
        r"(?:\w+(?:at|ada|ats|adas|it|ida|its|idas|ut|uda|uts|udas)"
        r"|fach(?:a|s|as)?|dich(?:a|s|as)?|escrich(?:a|s|as)?|reduch(?:a|s|as)?"
        r"|dubèrt(?:a|s|as)?|dobèrt(?:a|s|as)?|cobèrt(?:a|s|as)?|cubèrt(?:a|s|as)?"
        r"|mes(?:a|es|as)?|pres(?:a|es|as)?|vist(?:a|s|as)?|mòrt(?:a|s|as)?)"
        r"|segon\s+(?:de\s+|d['’])?(?:certaneis?\s+|quauqueis?\s+)?informacions"
        r"|segon\s+de\s+fònts\s+non\s+confirmadas"
        r"|se\s+ditz\s+que|se\s+parla\s+que|a\s+çò\s+que\s+se\s+ditz"
        r"|presumptament|supausadament",
        "verificatz la novèla e citatz la fònt",
    ),
    (
        "6",
        r"pretend(?:re|ent|ut|uda|uts|udas)?|pretengu(?:èt|èron|t|da|ts|das)"
        r"|avo(?:ar|a|an|at|ada|ats|adas|èt|èron)"
        r"|se\s+vant(?:ar|a|an|èt|èron)|s['’]es\s+vantat|se\s+son\s+vantats"
        r"|mau\s+capit(?:ar|a|an|at|ada|ats|adas|èt|èron)"
        r"|vira-vòut(?:a|as)|fach\s+falhida|faguèt\s+falhida",
        "verificatz se lo vèrbe exprimís un jutjament",
    ),
    (
        "7",
        r"messòrg(?:a|as)|traïson(?:s)?|escàndol(?:s)?|desastr(?:e|es)|catastròf(?:a|as)"
        r"|vergonh(?:ós|osa|oses|osas)|pretendut|pretendud(?:a|as)|pretenduts"
        r"|enfin|(?:solament|sonque)(?=\s+(?:(?:lo|la|lei|leis|un|una)\s+)?\d)"
        r"|malgrat|maugrat|mass(?:ís|issa|isses|issas)|espectacular(?:a|s|as)?|dramatic(?:a|s|as)?",
        "verificatz se lo mot exprimís un jutjament",
    ),
    (
        "8",
        r"utiliz\w*|inici(?:ar|a|an|at|ada|ats|adas)"
        r"|aproximativament|a\s+fin\s+de|a\s+fin\s+d['’]\w+"
        r"|ulteriorament|posteriorament|facilit(?:ar|a|an|at|ada|ats|adas)"
        r"|significati(?:u|va|us|vas|vament)|robust(?:a|es|as)?|crucia(?:u|la|us|las)"
        r"|cau\s+notar\s+que|fau\s+notar\s+que|val\s+la\s+pena\s+de\s+notar"
        r"|procedir\s+a\s+l['’]\w+",
        "cercatz un mot d’usatge corrent",
    ),
    (
        "15",
        r"(?:adopt|aprov|public|publiqu|sign|anunci|declar|present|tamp|comenc|començ"
        r"|cre|vot|cambi|mand|don|pass|arrib|baiss|mont|revis|demand|mostr)(?:èt|èron)"
        r"|(?:bastig|redug|decidig|establig|complig|escrig|dubrig|durbig|dobrig|veng|preng"
        r"|fag|dig|fog|ag|pog|volg|sab|receb)(?:uèt|uèron|èt|èron)",
        "preterit literari: verificatz se lo passat compausat garda lo sens",
    ),
    (
        "17",
        r"tu|ton|ta|tei|teis"
        r"|lo\s+demandaire\s+(?:dèu|es\s+tengut)|lei\s+demandaires\s+(?:devon|son\s+tenguts)"
        r"|l['’]usatgier\s+(?:dèu|es\s+tengut)|leis\s+usatgiers\s+(?:devon|son\s+tenguts)"
        r"|es\s+demandat\s+a(?:i|is|u)?\b|s['’]invita\s+a\b",
        "adreçatz-vos dirèctament au legeire amb «vos»",
    ),
]

ABBREVIATIONS = r"[pP]\.\s*ex\.|[cC]\.-à-d\.|[vV]\.\s*a\.\s*d\.|[eE]tc\.|[cC]fr?\.|[eE]\.\s*g\.|[iI]\.\s*e\."

MONTHS = (
    r"genier|genoier|genièr|febrier|febrièr|març|abriu|abril|mai|junh"
    r"|julhet|julh|agost|avost|setembre|octòbre|novembre|decembre"
)

DATES = [
    r"\b\d{1,2}([/.])\d{1,2}\1\d{4}\b",
    r"\b\d{1,2}-\d{1,2}-\d{4}\b",
    r"\b\d{1,2}(?:[èe]r|er)?\s+(?:de\s+|d['’])?(?:" + MONTHS + r")\s+(?:de\s+|dau\s+)?\d{4}\b",
]

MESSAGES = (
    "remplaçatz lo ponch-virgula per un ponch",
    "tiret usat coma signe de ponctuacion",
    "escrivètz l’expression en entier",
    "usatz AAAA-MM-JJ per una data completa",
)

RANGE_MESSAGE = "escrivètz l’interval en entier, per exemple «de 2020 a 2024»"
ITALIC_NOTE = " (en italica. Ignoratz l’avís s’es un títol)"
SENTENCE_MESSAGE = "{count} mots: talhatz la frasa, levat se la precision o demanda"  # rule 13
SUMMARY_MESSAGE = "Errors: {errors}. Avertiments: {warnings}. Un comptatge es pas un verdicte."

TYPOGRAPHY = {
    "quotes": "«»",
    "quote_message": "usatz de guilhemets «…» per lei citacions de premier nivèu",
    "quote_space_message": "tiratz leis espacis dedins lei guilhemets",
    "decimal_message": "usatz la virgula per lei decimaus",
    "group_message": "dins lei quantitats separatz lei grops de tres chifras amb un espaci insecable",
    "group_min_digits": 4,
    "year_before": r"en|dins|de|d['’]|dau|au|dempuei|fins\s+a|fins\s+en|l['’]an|an|annada",
    "percent_message": "verificatz l’espaci insecable avans %",
    "spelling": [
        (
            r"aquéleis?|tóteis?|d['’]úneis?",
            "en nòrma classica, lei pluraus en -ei/-eis prenon ges d’accent (aquelei, totei, d’unei)",
        ),
        (
            r"ambé",
            "escrivètz «amb» sens accent (Preconizacions dau CLO)",
        ),
        (
            r"prouvençau\w*|gouvèr\w*|coumun[oa]s?",
            "verificatz la grafia classica (provençau, govèrn, comuna)",
        ),
        (
            r"pòples?|dimenches?|memes?|memas?",
            "verificatz la forma classica (pòble, dimenge, meteis/mesme)",
        ),
        (
            r"\w+'\w+",
            "usatz l’apostròf tipografic (’)",
        ),
    ],
    "reference": (
        r"seccion(?:s)?|article(?:s)?|paragraf(?:e|es)|capítol(?:s)?|ponch(?:s)?|punt(?:s)?"
        r"|règl(?:a|as)|liçon(?:s)?|version(?:s)?|annèx(?:a|as|e|es)"
        r"|taul(?:a|as)|tablèu(?:s)?|linh(?:a|as)|figur(?:a|as)|còdi(?:s)?|pagin(?:a|as)"
    ),
    "list_join": r"e|o",  # a reference word covers a list: 2.1 e 2.2
    "quantity": r"èuros?|euros?|dòlars?|milions?|miliards?|plaç(?:a|as)|lotjaments?|person(?:a|as)|pòstes?",
}

QUOTE_PAIRS = {"«": "»", "“": "”"}

MISTRAL_HYPHENS = re.compile(r"(?<!\w)à-[zn]-[a-zà-üç]+", re.I)
STRAIGHT_APOSTROPHE_QUOTE = re.compile(r"(?<![\w'’])[ldmtnsc]'(?=[«“])", re.I)


def extra_checks(line, prose, add):
    for m in MISTRAL_HYPHENS.finditer(prose):
        add("warning", "20", "en grafia classica, escrivètz «a» o «as» sens jonhents (a Ais, a eu)", prose, m)
    for m in STRAIGHT_APOSTROPHE_QUOTE.finditer(prose):
        add("warning", "20", "usatz l’apostròf tipografic (’)", prose, m)


NB = "\u00a0"
SELF_TESTS = {
    "good": [
        # Plain facts, ISO date, thousands with NBSP, decimal comma, NBSP before %.
        "L’assemblada a aprovat la lèi lo 2024-03-12. Lo plan pertòca 40" + NB + "000 lotjaments. "
        "La part es de 1,9" + NB + "%. La fònt es a la taula 1.2. La linha 4.2 dona lo còdi 5000.",
        # Section/table references, years, codes, nested quotes, polite address.
        "La seccion 4.3 dona lei chifras de l’annada 2024. Lo còdi 5000 es a la pagina 1423. "
        "Lo tèxte ditz «La linha “Estat ‘Tenguda’” es dins lo tablèu». Vos fau un còmpte gratuit.",
        # Quotations: no word check inside quotes, including wrapped quotes.
        "Lo rapòrt cita «Avèm mau capitat; etc.» e apond «Maugrat lo retard;\navèm atengut l’objectiu».",
        # Valid uncertainty stated by a source (rule 4 / rule 5).
        "Segon la comuna, lo plan poiriá costar mai. Auriá besonh de mai de temps. Seriá mai car.",
        # Units next to words and quantities with NBSP.
        "Lo sac pesa 1,5" + NB + "kg de pan e la rota fa 10" + NB + "km de long. Lo budget es de 5" + NB + "000 èuros.",
        # Years with prepositions, classical Provençal letters, diacritics and apostrophes.
        "En 2024 lo govèrn a adoptat lo plan. Dempuei 2020 fins a 2024 totei lei donadas son publicas. "
        "ÇÒ que ditz l’oficina d’estatistica de Provença pertòca leis usatgiers a Ais e a Marselha.",
        "La lista dona lei noms de Soïssa e de La Reünion. Perqué? Lo tablèu dona leis originas dei personas.",
    ],
    "bad": [
        (
            "Lo ministre auriá recebut lo rapòrt; a avoat lo desastre. La comuna aprovèt lo plan. "
            "Tu pòdes utilizar lo formulari. Lo taus es de 1.9" + NB + "%, p. ex. lo 12 de març de 2024.",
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
            "Lo sac pesa 1.5" + NB + "kg.",
            [("error", "20")],
        ),
        (
            "Lo sac pesa 1.5kg.",
            [("error", "20")],
        ),
        (
            "L'oficina a publicat lo rapòrt.",
            [("warning", "20")],
        ),
        (
            "Lo rapòrt parla d'«electricitat».",
            [("warning", "20")],
        ),
        (
            "Lo rapòrt es accessible à-z-Ais.",
            [("warning", "20")],
        ),
        (
            "Lo rapòrt indica tótei leis ans.",
            [("warning", "20")],
        ),
        (
            "Lo rapòrt compara la chifra ambé una autra.",
            [("warning", "20")],
        ),
        (
            "Lo prouvençau es ensenhat dins l’escòla.",
            [("warning", "20")],
        ),
        (
            "La festa dau pòple es diluns.",
            [("warning", "20")],
        ),
        (
            "Lo director se vantèt, presumptament, e a dich \"òc\" lo 1èr d’abriu de 2024.",
            [
                ("warning", "4"),
                ("warning", "6"),
                ("warning", "18"),
                ("warning", "20"),
            ],
        ),
        (
            "Lei demandaires devon mandar lo tèxte — amb 5000 plaças — avans lo 12/03/2024, v. a. d. etc.",
            [
                ("warning", "17"),
                ("error", "16"),
                ("warning", "20"),
                ("warning", "18"),
            ],
        ),
        (
            "Lo govèrn a bastit solament 30" + NB + "000 lotjaments, cfr. 2020–2024.",
            [
                ("warning", "7"),
                ("error", "16"),
                ("warning", "16"),
            ],
        ),
        (
            "Lo rapòrt ditz « òc ».",
            [("warning", "20")],
        ),
        (
            "Lo govèrn dona 5.000 èuros.",
            [("warning", "20")],
        ),
        (
            "A la fin de l’an, la part es de 30% dau totau.",
            [("warning", "20")],
        ),
        (
            "Lo conseu durbiguèt lo pònt.",
            [("warning", "15")],
        ),
        (
            " ".join(["mot"] * 28) + ".",
            [("warning", "13")],
        ),
    ],
}
