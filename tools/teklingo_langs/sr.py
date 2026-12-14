"""Jasan srpski for the Teklingo linter.

The word checks follow rules/JASAN-SRPSKI.md and cover both Serbian scripts.
The public-service guide informs the plain-word and direct-address choices.
The typography follows the Serbian references listed in .handoff/sr.md.

MIT licence, like the rest of Teklingo.
"""
import re

CODE = "sr"
RULES_FILENAME = "JASAN-SRPSKI"

LEGAL_REVIEW = (
    ("оптужен", "оптужена", "осуђен", "осуђена", "optužen", "optužena", "osuđen", "osuđena"),
    "Проверите извор, одговор и фазу поступка.",
)

WORDS = [
    ("4", r"наводно|navodno|прича\s+се\s+да|priča\s+se\s+da|говори\s+се\s+да|govori\s+se\s+da",
     "проверите извор. Наведите ко је то рекао или изоставите тврдњу"),
    ("6", r"тврди(?:о|ла|ло|ли|ле)|tvrdi(?:o|la|lo|li|le)|призна(?:о|ла|ло|ли|ле)|prizna(?:o|la|lo|li|le)"
          r"|похвали(?:о|ла|ло|ли|ле)\s+се|pohvali(?:o|la|lo|li|le)\s+se"
          r"|се\s+похвали(?:о|ла|ло|ли|ле)|se\s+pohvali(?:o|la|lo|li|le)"
          r"|није\s+успе(?:о|ла|ло)|nije\s+uspe(?:o|la|lo)"
          r"|нису\s+успел[иеа]|nisu\s+uspel[iea]",
     "проверите да ли глагол додаје суд. Напишите „рекао је“ или наведите исход"),
    ("7", r"скандал\w*|skandal\w*|срамн\w*|sramn\w*|дебакл\w*|debakl\w*|катастроф\w*|katastrof\w*"
          r"|такозван\w*|takozvan\w*|коначно|konačno|рекордн\w*|rekordn\w*"
          r"|(?:само|samo)(?=\s+\d)",
     "проверите да ли реч додаје оцену. Наведите чињеницу и задржите ограничење из извора"),
    ("8", r"уколико|ukoliko|отпоч\w*|otpoč\w*|у\s+циљу|u\s+cilju|извршити\s+проверу|izvršiti\s+proveru"
          r"|треба\s+истаћи\s+да|treba\s+istaći\s+da",
     "употребите свакодневне речи, на пример „ако“, „почети“ или „проверити“"),
    ("17", r"корисници\s+су\s+дужни\s+да|korisnici\s+su\s+dužni\s+da"
           r"|подносиоци\s+су\s+дужни\s+да|podnosioci\s+su\s+dužni\s+da",
     "ако пишете упутство, обратите се читаоцу непосредно. Напишите, на пример, „Пошаљите образац“"),
]

ABBREVIATIONS = r"(?i:нпр\.|npr\.|тј\.|tj\.|итд\.|itd\.|и\s*сл\.|i\s*sl\.)"

MONTHS = (
    r"јануара?|фебруара?|марта?|априла?|маја?|јуна?|јула?|августа?|септемб(?:ар|ра)|октоб(?:ар|ра)|новемб(?:ар|ра)|децемб(?:ар|ра)"
    r"|januara?|februara?|marta?|aprila?|maja?|juna?|jula?|avgusta?|septemb(?:ar|ra)|oktob(?:ar|ra)|novemb(?:ar|ra)|decemb(?:ar|ra)"
)
DATES = [
    r"(?<![\w/-])\d{1,2}\.[ \t\u00a0]*\d{1,2}\.[ \t\u00a0]*\d{4}(?![\w/-]|\.\d)",
    r"(?<![\w/.-])\d{1,2}/\d{1,2}/\d{4}(?![\w/-])",
    r"\b\d{1,2}\.\s+(?:" + MONTHS + r")\s+\d{4}\b",
]

MESSAGES = (
    "уместо тачке са зарезом напишите две реченице",
    "уместо црте напишите две реченице или употребите везник",
    "напишите цео израз, на пример „на пример“ или „то јест“",
    "за пун датум користите формат ГГГГ-ММ-ДД",
)
RANGE_MESSAGE = "напишите распон речима, на пример „од 2020. до 2024. године“"
ITALIC_NOTE = " (ако је ово наслов, задржите изворни облик)"
SENTENCE_MESSAGE = "Број речи: {count}. Поделите реченицу, осим ако то захтева тачност"  # rule 13
SUMMARY_MESSAGE = "Грешке: {errors}. Упозорења: {warnings}. Број није пресуда."

GROUP_MESSAGE = "проверите број. У количинама раздвојте групе цифара тачком, као у 5.000"
TYPOGRAPHY = {
    "quotes": "„“",
    "quote_message": "у свом тексту користите наводнике „…“",
    "quote_space_message": "уклоните размак са унутрашње стране наводника",
    "decimal_message": "за децимале користите зарез, као у 1,9",
    "group_message": GROUP_MESSAGE,
    "group_min_digits": 4,
    "group_separator": ".",
    "percent_message": "испред знака % ставите размак који спречава прелом реда",
    "not_decimal_after": (
        r"одељ(?:ак|ка|ку)|odelj(?:ak|ka|ku)|поглављ[аеу]|poglavlj[aeu]"
        r"|табел[аеуи]|tabel[aeui]|тачк[аеуи]|tačk[aeui]|верзиј[аеуи]|verzij[aeui]"
    ),
    # Clock times (H.MM, HH.MM): a time word after or before them, or a range.
    "time_before": r"u|od|do|у|од|до",
    "time_after": r"час(?:а|ова)?|čas(?:a|ova)?|сат(?:а|и)?|sat(?:a|i)?|h",
    "time_from": r"од|od",
    "time_to": r"до|do",
    "reference": (
        r"одељ(?:ак|ка|ку)|odelj(?:ak|ka|ku)|поглављ[аеу]|poglavlj[aeu]"
        r"|члан(?:а|у|ом)?|član(?:a|u|om)?|став(?:а|у|ом)?|stav(?:a|u|om)?"
        r"|табел[аеуи]|tabel[aeui]|тачк[аеуи]|tačk[aeui]|верзиј[аеуи]|verzij[aeui]"
        r"|правил[аоу]|pravil[aou]|лекциј[аеуи]|lekcij[aeui]|одредниц[аеуи]|odrednic[aeui]"
        r"|шифр[аеуи]|šifr[aeui]|код(?:а|у)?|kod(?:a|u)?|број(?:а|у)?|broj(?:a|u)?"
        r"|образац|obrazac|обрас(?:ца|цу)|obras(?:ca|cu)|§"
    ),
    "list_join": r"и|или|i|ili",  # a reference word covers a list: 2.1 и 2.2
    "quantity": (
        r"динар(?:а|е)?|dinar(?:a|e)?|евр[ао]|evr[ao]|милион(?:а|е)?|milion(?:a|e)?"
        r"|милијард[аеуи]|milijard[aeui]|мет(?:ар|ра|ара)|met(?:ar|ra|ara)"
        r"|километ(?:ар|ра|ара)|kilomet(?:ar|ra|ara)|килограм(?:а|е)?|kilogram(?:a|e)?"
        r"|посто|posto|процен(?:ат|та|ата)|procen(?:at|ta|ata)|места|mesta|путника|putnika"
    ),
}

# The upper-right form also occurs in Serbian sources. The core warns on the
# edition's preferred shape, but still masks the quoted text for both forms.
QUOTE_PAIRS = {"„": "“”"}

SPACED_GROUP = re.compile(r"(?<![\w.,/-])\d{1,3}(?:[ \u00a0\u202f\u2009]\d{3})+(?!\w|[.,/-]\d)")
ATTACHED_UNIT = re.compile(r"(?<![\w.,/-])[-−]?\d+(?:\.\d{3})*(?:,\d+)?(?:mm|cm|km|mg|kg|m|g)(?![\w-])")
SHORT_ALI = re.compile(r"(?<![\w’'])(?:ал|al)['’](?![\w’'])", re.I)
JOINED_NEGATION = re.compile(r"(?<!\w)(?:незнам(?:о)?|незнаш|незнате|neznam(?:o)?|neznaš|neznate)(?!\w)", re.I)
CAPITAL_ADDRESS = re.compile(
    r"(?<!\w)(?:Ви|Вас|Вам(?:а)?|Ваш(?:а|е|и|у|ег|ега|ем|ему|ој|ом|их|им|има)?"
    r"|Vi|Vas|Vam(?:a)?|Vaš(?:a|e|i|u|eg|ega|em|emu|oj|om|ih|im|ima)?)(?!\w)"
)
LIST_OR_BLOCK_PREFIX = re.compile(r"(?:^|\|)\s*(?:[#>*+-]+|\d+[.)])$")


def extra_checks(line, prose, add):
    for match in SPACED_GROUP.finditer(prose):
        add("warning", "20", GROUP_MESSAGE, prose, match)
    for match in ATTACHED_UNIT.finditer(prose):
        add("warning", "20", "одвојте број од ознаке мерне јединице размаком који спречава прелом реда", prose, match)
    for match in SHORT_ALI.finditer(prose):
        add("warning", "20", "у свом тексту напишите „али“ у пуном облику", prose, match)
    for match in JOINED_NEGATION.finditer(prose):
        add("error", "20", "напишите „не“ одвојено од облика глагола „знати“", prose, match)
    for match in CAPITAL_ADDRESS.finditer(prose):
        before = prose[:match.start()].rstrip()
        trimmed = before.rstrip(" \u00a0*_”\"“»)]")
        if trimmed and trimmed[-1] not in ".!?:|>#-+([„" and not LIST_OR_BLOCK_PREFIX.search(before):
            add("warning", "17", "у тексту за јавност пишите „ви“, „вам“ и „ваш“ малим словом усред реченице", prose, match)


SELF_TESTS = {
    "good": [
        # Clock times, references in a list, codes and nested quotes (core options).
        'Шалтер ради од 8.00 до 16.00. Sastanak traje od 9.30 do 11.00 časova.',
        "Према извештају, радови могу да поскупе. Општина је рекла да би рок могао да се помери ако падне снег.",
        "Prema izveštaju, radovi mogu da poskupe. Opština je rekla da bi rok mogao da se pomeri ako padne sneg.",
        "Према подацима, у 2024. години поправљено је 5.000 возила. Удео је 1,9 %. Стаза је дуга 2,5 km.",
        "Prema podacima, u 2024. godini popravljeno je 5.000 vozila. Udeo je 1,9 %. Staza je duga 2,5 km.",
        "Одељак 2.4 и табела 3.2 наводе извор. Рад почиње у 8.00 часова. Шифра 5000 је на обрасцу 12345.",
        "Odeljak 2.4 i tabela 3.2 navode izvor. Rad počinje u 8.00 časova. Šifra 5000 je na obrascu 12345.",
        "Ђаци чекају превоз. Међу њима су и млађи ученици. Љиља држи карту у џепу. Упис је почео 2025-05-20.",
        "Đaci čekaju prevoz. Među njima su i mlađi učenici. Ljilja drži kartu u džepu. Upis je počeo 2025-05-20.",
        "Пошаљите образац. Ви бирате термин. Треба вам потврда. Образац је на страници ауто-пута.",
        "Pošaljite obrazac. Vi birate termin. Treba vam potvrda. Obrazac je na stranici auto-puta.",
        "Он не зна датум. Она нема извештај. Нећете морати да чекате. Немојте да журите. Нисам добио позив.",
        "On ne zna datum. Ona nema izveštaj. Nećete morati da čekate. Nemojte da žurite. Nisam dobio poziv.",
        "Извештај преноси речи „Наводно је то скандал, ал’ ја незнам“. Ознака је „У току“.",
        "Izveštaj prenosi reči „Navodno je to skandal, al’ ja neznam“. Oznaka je „U toku“.",
        "Извештај наводи „Признала је грешку\nи наводно је поднела пријаву“. Упис је трајао два дана.",
        "Izveštaj navodi „Priznala je grešku\ni navodno je podnela prijavu“. Upis je trajao dva dana.",
        "На табли пише „Ознака ’У току’ остаје иста“. Одобрене пријаве су у списку.",
        "Na tabli piše „Oznaka ’U toku’ ostaje ista“. Odobrene prijave su u spisku.",
        "Састанак у Вашингтону почиње у 8.30 сати и траје до 14.00 часа.",
        "Sastanak u Vašingtonu počinje u 8.30 sati i traje do 14.00 časa.",
        "- Ви бирате термин.\n**После.** Ви шаљете образац. Рекла је „Да.“ Ви можете да наставите.",
        "- Vi birate termin.\n**Posle.** Vi šaljete obrazac. Rekla je „Da.“ Vi možete da nastavite.",
    ],
    "bad": [
        ('Пут траје 2.5 сата.', [('warning', '20')]),
        ("Наводно је стигао извештај.", [("warning", "4")]),
        ("Navodno je stigao izveštaj.", [("warning", "4")]),
        ("Рекла је „План је спреман“, па је признала грешку.", [("warning", "6")]),
        ("Rekla je „Plan je spreman“, pa je priznala grešku.", [("warning", "6")]),
        ("Предузеће се похвалило резултатом.", [("warning", "6")]),
        ("Preduzeće se pohvalilo rezultatom.", [("warning", "6")]),
        ("Коначно су отворили школу.", [("warning", "7")]),
        ("Konačno su otvorili školu.", [("warning", "7")]),
        ("Стигло је само 30 пријава.", [("warning", "7")]),
        ("Stiglo je samo 30 prijava.", [("warning", "7")]),
        ("Пошаљите пријаву уколико имате налог.", [("warning", "8")]),
        ("Pošaljite prijavu ukoliko imate nalog.", [("warning", "8")]),
        (" ".join(["реч"] * 26) + ".", [("warning", "13")]),
        (" ".join(["reč"] * 26) + ".", [("warning", "13")]),
        ("Образац је стигао; рок је прошао.", [("error", "16")]),
        ("Obrazac je stigao; rok je prošao.", [("error", "16")]),
        ("Образац — каже општина — можете да пошаљете данас.", [("error", "16")]),
        ("Obrazac — kaže opština — možete da pošaljete danas.", [("error", "16")]),
        ("За децу постоје радионице, нпр. цртање.", [("error", "16")]),
        ("Za decu postoje radionice, npr. crtanje.", [("error", "16")]),
        ("Радови су трајали 2020–2024.", [("warning", "16")]),
        ("Radovi su trajali 2020–2024.", [("warning", "16")]),
        ("Корисници су дужни да пошаљу образац.", [("warning", "17")]),
        ("Korisnici su dužni da pošalju obrazac.", [("warning", "17")]),
        ("Треба Вам налог.", [("warning", "17")]),
        ("Treba Vam nalog.", [("warning", "17")]),
        ("Пошаљите Ваш захтев.", [("warning", "17")]),
        ("Pošaljite Vaš zahtev.", [("warning", "17")]),
        ("Упис је почео 20. маја 2025.", [("warning", "18")]),
        ("Upis je počeo 20. maja 2025.", [("warning", "18")]),
        ("Први дан уписа био је 20. новембар 2025.", [("warning", "18")]),
        ("Prvi dan upisa bio je 20. novembar 2025.", [("warning", "18")]),
        ("Упис је почео 20. 5. 2025.", [("warning", "18")]),
        ("Upis je počeo 20. 5. 2025.", [("warning", "18")]),
        ("Упис је почео 20/05/2025.", [("warning", "18")]),
        ("Upis je počeo 20/05/2025.", [("warning", "18")]),
        ('Означите "У току".', [("warning", "20")]),
        ('Označite "U toku".', [("warning", "20")]),
        ("Означите „ У току“.", [("warning", "20")]),
        ("Označite „U toku “.", [("warning", "20")]),
        ("Извештај наводи „Наводно је то скандал”.", [("warning", "20")]),
        ("Izveštaj navodi „Navodno je to skandal”.", [("warning", "20")]),
        ("Стаза је дуга 2.5 километра.", [("error", "20")]),
        ("Staza je duga 2.5 kilometra.", [("error", "20")]),
        ("Мерење је дало 2.5.", [("warning", "20")]),
        ("Merenje je dalo 2.5.", [("warning", "20")]),
        ("Општина је платила 5000 динара.", [("warning", "20")]),
        ("Opština je platila 5000 dinara.", [("warning", "20")]),
        ("Према плану, биће 5000 места.", [("warning", "20")]),
        ("Prema planu, biće 5000 mesta.", [("warning", "20")]),
        ("Општина је платила 5 000 динара.", [("warning", "20")]),
        ("Opština je platila 5 000 dinara.", [("warning", "20")]),
        ("Општина је превезла 12000 људи.", [("warning", "20")]),
        ("Opština je prevezla 12000 ljudi.", [("warning", "20")]),
        ("Удео је 1,9%.", [("warning", "20")]),
        ("Udeo je 1,9%.", [("warning", "20")]),
        ("Стаза је дуга 2,5km.", [("warning", "20")]),
        ("Staza je duga 2,5km.", [("warning", "20")]),
        ("Почећу, ал’ прво читам пријаву.", [("warning", "20")]),
        ("Počeću, al' prvo čitam prijavu.", [("warning", "20")]),
        ("Незнам датум.", [("error", "20")]),
        ("Neznam datum.", [("error", "20")]),
    ],
}
