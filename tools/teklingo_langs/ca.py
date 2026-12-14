"""Catalan (Català Planer) language module for the Teklingo linter."""
import re

CODE = "ca"
RULES_FILENAME = "CATALA-PLANER"

LEGAL_REVIEW = (
    ("acusat de", "acusada de", "condemnat per", "condemnada per", "culpable"),
    "Comproveu la font, la resposta i la fase del procediment.",
)

WORDS = [
    (
        "4",
        r"(?:hauria|haurien)\s+(?:(?:ja|també|no)\s+)?(?:estat\s+)?(?!estat(?!\w))"
        r"(?:\w+(?:at|ut|it|ït|ès|òs)|fet|dit|escrit|vist|obert|cobert|mort|nat"
        r"|pres|comès|admès|permès|promès|resolt|absolt|dut|tret)"
        r"|segons\s+algunes\s+informacions|segons\s+fonts\s+no\s+confirmades"
        r"|es\s+diu\s+que|pel\s+que\s+sembla|presumptament|suposadament",
        "comprova la notícia i cita la font",
    ),
    (
        "6",
        r"(?:va|van|ha|han|havia|havien)\s+(?:confessar|confessat|admetre|admès"
        r"|reconèixer|reconegut|pretendre|pretès)"
        r"|es\s+(?:va|van)\s+vantar|s['’](?:ha|han)\s+vantat|vantar-se"
        r"|fracass(?:ar|a|en|at|ada|ats|ades|à|aren)|gir\s+de\s+180\s+graus",
        "comprova si el verb expressa un judici",
    ),
    (
        "7",
        r"mentid(?:a|es)|traïci(?:ó|ons)|escàndol(?:s)?|desastr(?:e|es)"
        r"|vergony(?:ós|osa|osos|oses)|mal\s+anomenat(?:s)?|mal\s+anomenad(?:a|es)"
        r"|pretès|pretes(?:a|os|es)|finalment|per\s+fi"
        r"|només(?=\s+(?:(?:el|la|els|les|un|una)\s+)?\d)"
        r"|malgrat|massi(?:u|va|us|ves)|espectacular(?:s)?",
        "comprova si la paraula expressa un judici",
    ),
    (
        "8",
        r"utilitz\w*|procedir\s+a|procedirà\s+a|procediran\s+a"
        r"|dur\s+a\s+terme|duu\s+a\s+terme|duen\s+a\s+terme|portar\s+a\s+terme"
        r"|realitz(?:ar|a|en|at|ada|ats|ades)|aproximadament"
        r"|a\s+fi\s+de|a\s+fi\s+d['’]\w+|posteriorment"
        r"|significati(?:u|va|us|ves|vament)|robust(?:a|os|es)?|crucial(?:s)?"
        r"|cal\s+assenyalar\s+que|val\s+a\s+dir\s+que|emolument(?:s)?|tipologi(?:a|es)",
        "busca una paraula d’ús comú",
    ),
    (
        "15",
        r"(?:aprov|adopt|public|sign|anunci|declar|present|tanc|començ|retall"
        r"|cre|pag|vot|envi|canvi|revis|deman|mostr|don|pass|arrib|baix|puj)(?:à|aren)"
        r"|(?:obr|constru|redu|decid|escriv|reun|establ|compl|imped|sort|mor)(?:í|iren|ïren)"
        r"|fou|foren|digué(?:ren)?|feren|vingué(?:ren)?|tingué(?:ren)?"
        r"|prengué(?:ren)?|nasqué(?:ren)?|hagué(?:ren)?|pogué(?:ren)?"
        r"|volgué(?:ren)?|sabé(?:ren)?|rebé(?:ren)?|prometé(?:ren)?"
        r"|perdé(?:ren)?|caigué(?:ren)?",
        "passat simple: valora si el passat perifràstic manté el sentit",
    ),
    (
        "17",
        r"vostè(?:s)?|es\s+prega|es\s+demana\s+als?\s+\w+"
        r"|el\s+sol·licitant\s+ha\s+(?:de|d['’]\w+)|els\s+sol·licitants\s+han\s+(?:de|d['’]\w+)"
        r"|el\s+sol·licitant\s+està\s+obligat|els\s+sol·licitants\s+estan\s+obligats"
        r"|l['’]usuari\s+ha\s+(?:de|d['’]\w+)|els\s+usuaris\s+han\s+(?:de|d['’]\w+)"
        r"|els\s+interessats\s+han\s+(?:de|d['’]\w+)"
        r"|us\s+preguem|li\s+preguem|els\s+preguem",
        "adreça’t directament a qui llegeix i tracta’l de tu",
    ),
]

ABBREVIATIONS = r"[pP]\.\s*ex\.|[eE]tc\.|[cC]fr?\.|[iI]\.\s*e\.|[eE]\.\s*g\."

MONTHS = (
    "gener|febrer|març|abril|maig|juny|juliol|agost|setembre|octubre|novembre|desembre"
)

DATES = [
    r"\b\d{1,2}([/.])\d{1,2}\1\d{4}\b",
    r"\b\d{1,2}-\d{1,2}-\d{4}\b",
    r"\b\d{1,2}\s+(?:de\s+|d['’])(?:" + MONTHS + r")\s+(?:de|del)\s+\d{4}\b",
]

MESSAGES = (
    "substitueix el punt i coma per un punt",
    "guió usat com a signe de puntuació",
    "escriu l’expressió sencera",
    "usa AAAA-MM-DD per a una data completa",
)

RANGE_MESSAGE = "escriu l’interval sencer, per exemple «del 2020 al 2024»"
ITALIC_NOTE = " (en cursiva. Ignora l’avís si és un títol)"
SENTENCE_MESSAGE = "{count} paraules: divideix la frase, tret que la precisió ho demani"  # rule 13
SUMMARY_MESSAGE = "Errors: {errors}. Avisos: {warnings}. Un recompte no és un veredicte."

TYPOGRAPHY = {
    "quotes": "«»",
    "quote_message": "usa cometes baixes «…» per a les citacions de primer nivell",
    "quote_space_message": "treu els espais dins les cometes",
    "decimal_message": "usa la coma per als decimals",
    # Clock times (H.MM, HH.MM): a time word after or before them, or a range.
    "time_before": r"a les|a la",
    "time_after": r"h(?:ores)?",
    "time_from": r"de|des\s+de|entre",
    "time_to": r"a|fins\s+a|i",
    # UB allows a decimal point where a system cannot write a comma: a point before a unit is a warning.
    "decimal_unit_level": "warning",
    "group_message": "en les quantitats separa els grups de tres xifres amb un espai inseparable",
    "group_min_digits": 4,
    "year_before": r"el|del|al|des\s+del|fins\s+al|fins\s+el|l['’]any|any|en|d['’]",
    "percent_message": "comprova l’espai inseparable abans de %",
    "spelling": [
        (
            r"dóna|dónes|sóc|vénen|véns|fóra|nét|néta|néts|nétes",
            "revisa els diacrítics vigents de l’IEC (dona, soc, venen, fora, net)",
        ),
        (
            r"l['’](?:universitat\w*|indústri\w*|informaci\w*|igualtat\w*|unió"
            r"|històri\w*|humitat\w*|hipòtesi\w*|imatge\w*|iniciativ\w*|instituci\w*"
            r"|investigaci\w*|infraestructur\w*|implementaci\w*|inversi\w*"
            r"|incidènci\w*|independènci\w*|identitat\w*|il·lusió|urgènci\w*)",
            "davant de i o u àtones femenines no s’apostrofa (la universitat, la informació)",
        ),
        (r"\w+'\w+", "usa l’apòstrof tipogràfic (’)"),
    ],
    "reference": (
        r"secci(?:[oó]|ons)|articles?|apartats?|paràgrafs?|capítols?|punts?"
        r"|regl(?:a|es)|lliç(?:[oó]|ons)|versi(?:[oó]|ons)|annex(?:os|a|es)?"
        r"|taul(?:a|es)|figur(?:a|es)|codis?|pàgin(?:a|es)"
    ),
    "list_join": r"i|o",  # a reference word covers a list: 2.1 i 2.2
    "quantity": r"euros?|dòlars?|mili(?:[oó]|ons)|miliards?|pla(?:ça|ces)|habitatges?|person(?:a|es)|llocs?",
}

QUOTE_PAIRS = {"«": "»", "“": "”"}

OPENING_MARKS = re.compile(r"[¿¡]")
BAD_ELA_GEMINADA = re.compile(r"(?<=[a-zà-üç])l[.\-•‧∙]l(?=[a-zà-üç])", re.I)
STRAIGHT_APOSTROPHE_QUOTE = re.compile(r"(?<![\w'’])[ldmtnsc]'(?=[«“])", re.I)


def extra_checks(line, prose, add):
    for m in OPENING_MARKS.finditer(prose):
        add("warning", "20", "en Català Planer, usa els signes d’interrogació i d’exclamació al final", prose, m)
    for m in BAD_ELA_GEMINADA.finditer(prose):
        add("warning", "20", "usa el punt volat (·) en la ela geminada (l·l)", prose, m)
    for m in STRAIGHT_APOSTROPHE_QUOTE.finditer(prose):
        add("warning", "20", "usa l’apòstrof tipogràfic (’)", prose, m)


SELF_TESTS = {
    "good": [
        # Clock times, references in a list, codes and nested quotes (core options).
        'L’oficina obre de 9.00 a 14.00 h.',
        "L’assemblea va aprovar la llei el 2024-03-12. El pla afecta 40\u00a0000 habitatges. "
        "La quota és de l’1,9\u00a0%. La sol·licitud del col·legi és a la taula 1.2.",
        "La universitat dona la informació a la secció 4.3. El codi 5000 surt a la pàgina 1423.",
        "El text diu «La dada “Estat ‘Complerta’” surt a la taula». Necessites un compte gratuït.",
        "L’informe cita «¿No va fracassar; etc.?» i afegeix «Malgrat el retard;\nhem assolit l’objectiu».",
        "El pla podria costar més. Hauria de revisar les dades. Seria més car.",
        "El sac pesa 1,5 kg i la distància és de 10 km. El pressupost és de 5\u00a0000 euros.",
        "El 2024 el govern va aprovar el pla. L’informe compara els resultats del 2020 al 2024.",
        "Els veïns del país beuen aigües netes i venen a la reunió. ÉS una dada pública.",
        "L’unionista va assistir a l’actuació de l’il·lusionista el 2026-03-14.",
        "La reunió començarà a les 14.30 h. Està previst que duri 1,5 hores.",
    ],
    "bad": [
        (
            "El ministre hauria rebut l’informe; va admetre el desastre. L’ajuntament aprovà el pla. "
            "Vostè pot utilitzar el formulari. La taxa és de l’1.9\u00a0%, p. ex. des del 12 de març de 2024.",
            [
                ("warning", "4"),
                ("error", "16"),
                ("warning", "6"),
                ("warning", "7"),
                ("warning", "15"),
                ("warning", "17"),
                ("warning", "8"),
                ("warning", "20"),
                ("warning", "18"),
            ],
        ),
        (
            "¿Què diu l’informe?",
            [("warning", "20")],
        ),
        (
            "¡El pla és obert!",
            [("warning", "20")],
        ),
        # UB allows a decimal point where a system cannot write a comma: a warning, not an error.
        (
            "El sac pesa 1.5 kg.",
            [("warning", "20")],
        ),
        ("El pla és vigent; la taxa es manté.", [("error", "16")]),
        ("El pla —que va anunciar el govern— és vigent.", [("error", "16")]),
        ("Hi ha ajuts, p. ex. per als llibres.", [("error", "16")]),
        ("El pont es va obrir el 20 de maig de 2025.", [("warning", "18")]),
        ("El pont es va obrir el 20-05-2025.", [("warning", "18")]),
        ("La sol.licitud és al calaix.", [("warning", "20")]),
        ("El col-legi és obert.", [("warning", "20")]),
        ("L'oficina és oberta.", [("warning", "20")]),
        ("L’autor d'«El riu» signarà llibres.", [("warning", "20")]),
        ("L’unió manté les quotes.", [("warning", "20")]),
        ("L’il·lusió es va acabar.", [("warning", "20")]),
        ("El camí dura 1.5 hores.", [("warning", "20")]),
        ("La universitat dóna la informació.", [("warning", "20")]),
        ("El cost és de 5.000 euros.", [("warning", "20")]),
        ("El cost és de 5000 euros.", [("warning", "20")]),
        ("El cost és de 5 000 euros.", [("warning", "20")]),
        ("La taxa és del 30%.", [("warning", "20")]),
        ("La nota diu « sí ».", [("warning", "20")]),
        ('La nota diu "sí".', [("warning", "20")]),
        ("L’universitat és oberta.", [("warning", "20")]),
        (
            "El director es va vantar, presumptament, i va dir \"sí\" el 1 d’abril del 2024.",
            [
                ("warning", "4"),
                ("warning", "6"),
                ("warning", "18"),
                ("warning", "20"),
            ],
        ),
        (
            "Els sol·licitants han d’enviar el text — amb 5000 places — abans del 12/03/2024, etc.",
            [
                ("warning", "17"),
                ("error", "16"),
                ("warning", "20"),
                ("warning", "18"),
            ],
        ),
        (
            "El govern va procedir a revisar només 30\u00a0000 casos, cf. 2020–2024.",
            [
                ("warning", "8"),
                ("warning", "7"),
                ("error", "16"),
                ("warning", "16"),
            ],
        ),
        (
            " ".join(["paraula"] * 28) + ".",
            [("warning", "13")],
        ),
    ],
}
