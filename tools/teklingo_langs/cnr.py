"""Jasan crnogorski (standard Montenegrin) for the Teklingo linter.

The edition is written in Latin script. Checks also cover Cyrillic.
The rules and source notes are in rules/JASAN-CRNOGORSKI.md and .handoff/cnr.md.
"""
import re

CODE = "cnr"
RULES_FILENAME = "JASAN-CRNOGORSKI"

LEGAL_REVIEW = (
    ("optužen", "optužena", "osuđen", "osuđena", "оптужен", "оптужена", "осуђен", "осуђена"),
    "Provjerite izvor, odgovor i fazu postupka.",
)

MONTHS = (
    r"januar(?:a)?|februar(?:a)?|mart(?:a)?|april(?:a)?|maj(?:a)?|jun(?:a)?"
    r"|jul(?:a)?|avgust(?:a)?|septemb(?:ar|ra)|oktob(?:ar|ra)|novemb(?:ar|ra)|decemb(?:ar|ra)"
    r"|јануар(?:а)?|фебруар(?:а)?|март(?:а)?|април(?:а)?|мај(?:а)?|јун(?:а)?"
    r"|јул(?:а)?|август(?:а)?|септемб(?:ар|ра)|октоб(?:ар|ра)|новемб(?:ар|ра)|децемб(?:ар|ра)"
)

WORDS = [
    ("4", r"navodn[oa]|po glasinama|priča se da|priča se,\s*da"
          r"|наводн[оа]|по гласинама|прича се да|прича се,\s*да",
     "provjerite izvor tvrdnje pa ga navedite ili izostavite tvrdnju"),
    ("6", r"tvrd(?:i|e|io|ila|ili|ile)|prizna(?:je|ju|o|la|lo|li|le|ti)"
          r"|(?:po)?hval(?:i|e|io|ila|ilo|ili|ile|iti)\s+se|se\s+(?:po)?hval(?:i|e|io|ila|ilo|ili|ile)"
          r"|podbaci(?:o|la|lo|li|le|ti)"
          r"|тврд(?:и|е|ио|ила|или|иле)|призна(?:је|ју|о|ла|ло|ли|ле|ти)"
          r"|(?:по)?хвал(?:и|е|ио|ила|ило|или|иле|ити)\s+се|се\s+(?:по)?хвал(?:и|е|ио|ила|ило|или|иле)"
          r"|подбаци(?:о|ла|ло|ли|ле|ти)",
     "provjerite dodaje li glagol sud. Navedite šta je osoba uradila ili rekla"),
    ("7", r"skandal\w*|katastrof\w*|srama?n\w*|takozvan\w*|konačno|laž|izdaj(?:a|om|nik\w*)|rekord\w*"
          r"|(?:svega|samo)(?=\s+\d)|uprkos"
          r"|скандал\w*|катастроф\w*|срама?н\w*|такозван\w*|коначно|лаж|издај(?:а|ом|ник\w*)|рекорд\w*"
          r"|(?:свега|само)(?=\s+\d)|упркос",
     "provjerite izražava li riječ sud. Dajte činjenicu ili brojku"),
    ("8", r"otpoč\w*|aproksimativno|u cilju|implementacij\w*|izvrš\w* provjer\w*|važno je napomenuti da"
          r"|отпоч\w*|апроксимативно|у циљу|имплементациј\w*|изврш\w* провјер\w*|важно је напоменути да",
     "probajte riječ iz svakodnevnog govora"),
    # Rule 17: impersonal requests and informal "ti" address to the reader.
    # Bare "ti" is also the plural demonstrative ("ti zakoni"), so match it only
    # after "treba" or before a 2sg verb. The imperatives listed have no
    # homonymous present-tense form. Quoted text is masked before this runs.
    ("17", r"mol(?:i|e) se (?:podnosioci|korisnici)|мол(?:и|е) се (?:подносиоци|корисници)",
     "obratite se čitaocu u drugom licu množine („pošaljite“, „treba vam“)"),
    ("17", r"tvoj\w*|tebi|tebe|tobom|treba\s+ti|ti\s+(?:si|imaš|trebaš|moraš|možeš|želiš)"
           r"|(?:mo[žr]|im|treb|žel|zn|hoć|neć|piš|čit|rad|šalj|vid|nađ|pošalj|provjer|popun)(?:aš|eš|iš)"
           r"|napiši|upiši|pošalji|pročitaj|pogledaj|sačuvaj|izaberi|navedi|unesi|preuzmi|klikni"
           r"|твој\w*|теби|тебе|тобом|треба\s+ти|ти\s+(?:си|имаш|требаш|мораш|можеш|желиш)"
           r"|(?:мо[жр]|им|треб|жел|зн|хоћ|нећ|пиш|чит|рад|шаљ|вид|нађ|пошаљ|провјер|попун)(?:аш|еш|иш)"
           r"|напиши|упиши|пошаљи|прочитај|погледај|сачувај|изабери|наведи|унеси|преузми|кликни",
     "u tekstu za javnost obratite se čitaocu sa „vi“ („pošaljite“, „treba vam“, „vaš“)"),
]

# The shared loader compiles this pattern without re.I.
ABBREVIATIONS = r"(?i:npr\.|tj\.|itd\.|i[ \t\u00a0]+sl\.|нпр\.|тј\.|итд\.|и[ \t\u00a0]+сл\.)"

DATES = [
    r"\b\d{1,2}([/.])\s*\d{1,2}\s*\1\s*\d{4}\b",
    r"\b\d{1,2}-\d{1,2}-\d{4}\b",
    r"\b\d{1,2}\.?\s+(?:" + MONTHS + r")\s+\d{4}\b",
]

MESSAGES = (
    "tačka sa zarezom. Napišite dvije rečenice",
    "crta između djelova rečenice. Odvojite rečenice ili ih povežite riječima",
    "napišite pune riječi, kao u izrazu „na primjer“",
    "za pun datum koristite format GGGG-MM-DD",
)
RANGE_MESSAGE = "napišite raspon riječima, kao u izrazu „od 2020. do 2024. godine“"
ITALIC_NOTE = " (preskočite upozorenje ako je izraz dio naslova)"
SENTENCE_MESSAGE = "Broj riječi: {count}. Podijelite rečenicu, osim ako to traži tačnost"  # rule 13
SUMMARY_MESSAGE = "Greške: {errors}. Upozorenja: {warnings}. Broj nije presuda."

TYPOGRAPHY = {
    "quotes": "„“",
    "quote_message": "u ovom izdanju koristite navodnike „…“",
    "quote_space_message": "uklonite razmak s unutrašnje strane navodnika",
    "decimal_message": "za decimalni broj koristite zarez (1,9)",
    "group_message": "provjerite broj. U velikim količinama koristite tačku između grupa cifara (40.000)",
    "group_min_digits": 4,
    "group_separator": ".",
    "year_before": r"godina|godine|godini|od|do|tokom|година|године|години|од|до|током",
    "percent_attached": True,
    "percent_message": "pišite znak % uz broj (32%)",
    "reference": (
        r"član(?:u|a)?|stav(?:u|a)?|odjeljak|odjeljku|poglavl(?:je|ju|ja)|stran(?:a|i|u)"
        r"|pravil(?:o|u|a)|tačk(?:a|i|u)|tabel(?:a|i|u)|slik(?:a|i|u)|verzij(?:a|i|u)|broj(?:u|a)?|šifr(?:a|i|u)"
        r"|члан(?:у|а)?|став(?:у|а)?|одјељак|одјељку|поглављ(?:е|у|а)|стран(?:а|и|у)"
        r"|правил(?:о|у|а)|тачк(?:а|и|у)|табел(?:а|и|у)|слик(?:а|и|у)|верзиј(?:а|и|у)|број(?:у|а)?|шифр(?:а|и|у)"
    ),
    "list_join": r"i|ili",  # a reference word covers a list: 2.1 i 2.2
    "quantity": (
        r"eur(?:o|a)|milion(?:a)?|milijard(?:a|e|i)|procen(?:at|ta|ata)|met(?:ar|ra|ara)|litar(?:a)?|litr[ai]"
        r"|еур(?:о|а)|милион(?:а)?|милијард(?:а|е|и)|процен(?:ат|та|ата)|мет(?:ар|ра|ара)|литар(?:а)?|литр[аи]"
        r"|kilomet(?:ar|ra|ara)|километ(?:ар|ра|ара)|км|цм|мм|м|кг|мг|г|т|л|ха"
    ),
    # Clock times (H.MM, HH.MM): a time word after or before them, or a range.
    "time_before": r"u|od|do|у|од|до",
    "time_after": r"čas(?:ova|a)?|sat(?:i|a)?|час(?:ова|а)?|сат(?:и|а)?|h",
    "time_from": r"od|од",
    "time_to": r"do|до",
    "spelling": [
        (r"nezna(?:mo|m|š|te|ju)?|незна(?:мо|м|ш|те|ју)?", "provjerite odrični oblik. Pišite „ne znam“ odvojeno"),
    ],
}

# Mask both standard typesetting variants as well as straight quotes.
QUOTE_PAIRS = {"„": "“”", "«": "»", '"': '"'}

CAPITAL_ADDRESS = re.compile(
    r"(?<=[a-zčćđšžа-яјљњћђџ0-9,] )(?:Vi|Vas|Vam(?:a)?|Vaš(?:a|e|i|u|eg|ega|em|emu|oj|om|ih|im|ima)?"
    r"|Ви|Вас|Вам(?:а)?|Ваш(?:а|е|и|у|ег|ега|ем|ему|ој|ом|их|им|има)?)(?![\w’-])"
)
STRAIGHT_APOSTROPHE = re.compile(r"(?<=\w)'(?:\w)?")
SPACED_GROUP = re.compile(r"(?<![\w.,/-])\d{1,3}(?:[ \u00a0\u2009\u202f]\d{3})+(?!\w|[./-]\d)")
ATTACHED_UNIT = re.compile(r"(?<=\d)(?:km|cm|mm|kg|mg|ha|m|g|l|L|°C|км|цм|мм|кг|мг|ха|м|г|л)(?!\w)")
SPACE_BEFORE_MARK = re.compile(r"(?<=[\w%)“”»])[^\S\n]+[?!]")


def extra_checks(line, prose, add):
    for match in CAPITAL_ADDRESS.finditer(prose):
        add("warning", "17", "u tekstu za javnost pišite „vi“ i „vaš“ malim slovom", prose, match)
    for match in STRAIGHT_APOSTROPHE.finditer(prose):
        add("warning", "20", "za apostrof koristite znak ’. Sačuvajte izvorni oblik imena", prose, match)
    for match in SPACED_GROUP.finditer(prose):
        add("warning", "20", TYPOGRAPHY["group_message"], prose, match)
    for match in ATTACHED_UNIT.finditer(prose):
        add("warning", "20", "ako je riječ o mjernoj jedinici, odvojite oznaku razmakom (5 km)", prose, match)
    for match in SPACE_BEFORE_MARK.finditer(prose):
        add("warning", "20", "upitnik ili uzvičnik prislonite uz prethodnu riječ", prose, match)


SELF_TESTS = {
    "good": [
        # Clock times, references in a list, codes and nested quotes (core options).
        'Šalter radi od 8.00 do 16.00. Sastanak počinje u 10.30 sati.',
        "Opština je usvojila plan 2024-03-12. Plan važi još dvije godine. Pošaljite obrazac.",
        "Општина је усвојила план 2024-03-12. План важи још двије године. Пошаљите образац.",
        "Treba vam besplatan nalog. Upišite vaš broj. Vi i vaše komšije možete pogledati raspored.",
        "Треба вам бесплатан налог. Упишите ваш број. Ви и ваше комшије можете погледати распоред.",
        "Molim vas da mi odgovorite. Ti zakoni važe od 2024. godine.",
        "Молим вас да ми одговорите. Ти закони важе од 2024. године. Ко зна ко ће доћи.",
        "U poruci piše „Pošalji mi tvoj broj. Treba ti nalog“. Poruka je stigla u petak.",
        "Prema izvještaju, radovi mogu trajati duže ako poraste nivo rijeke.",
        "Према извјештају, радови могу трајати дуже ако порасте ниво ријеке.",
        "U tabeli 2.3 i odjeljku 1.2 naveden je izvor. Uputstvo ima šifru 5000. Plan važi od 2024. godine.",
        "У табели 2.3 и одјељку 1.2 наведен је извор. Упутство има шифру 5000. План важи од 2024. године.",
        "Staza je duga 2,4 km. Urađeno je 5.000 mjerenja. Prema izvještaju, udio iznosi 32%.",
        "Стаза је дуга 2,4 км. Урађено је 5.000 мјерења. Према извјештају, удио износи 32%.",
        "Стаза је дуга 2,4 km. Урађено је 5.000 мјерења. Према извјештају, удио износи 32%.",
        "Prema planu, sastanak počinje u 8.30 časova. Preduzeće je potrošilo 1.234,56 eura.",
        "U obrascu piše „Navodno je konačno priznao grešku; nastao je skandal“.",
        "У обрасцу пише „Наводно је коначно признао грешку; настао је скандал“.",
        "U poruci piše „Navodno su podbacili.\nTo bi bio skandal“. Poruka je stigla u petak.",
        "U poruci stoji „Je l’ stigla prijava?“ Primjer riječi sa ś je śekira. Pravopis dopušta i sjekira.",
        "Čuvar je našao śekiru. Na slici je źenica. U drugom tekstu piše zjenica.",
        "Чувар је нашао с́екиру. На слици је з́еница. У другом тексту пише зјеница.",
        "Čitajte naglas. Čujete li riječ?",
    ],
    "bad": [
        ("Radovi navodno kasne.", [("warning", "4")]),
        ("Радови наводно касне.", [("warning", "4")]),
        ("Preduzeće je priznalo grešku.", [("warning", "6")]),
        ("Предузеће је признало грешку.", [("warning", "6")]),
        ("Preduzeće se pohvalilo dobiti.", [("warning", "6")]),
        ("Предузеће се похвалило добити.", [("warning", "6")]),
        ("Dobili su svega 3% glasova.", [("warning", "7")]),
        ("Добили су свега 3% гласова.", [("warning", "7")]),
        ("To je sraman postupak.", [("warning", "7")]),
        ("То је сраман поступак.", [("warning", "7")]),
        ("Predlažu implementaciju plana.", [("warning", "8")]),
        ("Предлажу имплементацију плана.", [("warning", "8")]),
        ("Mole se podnosioci da pošalju obrazac.", [("warning", "17")]),
        ("Моле се подносиоци да пошаљу образац.", [("warning", "17")]),
        ("Molim Vas da mi odgovorite.", [("warning", "17")]),
        ("Молим Вас да ми одговорите.", [("warning", "17")]),
        ("Treba ti besplatan nalog.", [("warning", "17")]),
        ("Треба ти бесплатан налог.", [("warning", "17")]),
        ("Upiši tvoj broj u obrazac.", [("warning", "17")]),
        ("Упиши твоје име у образац.", [("warning", "17")]),
        ("Obrazac možeš poslati i poštom.", [("warning", "17")]),
        ("Образац можеш послати и поштом.", [("warning", "17")]),
        ("Napiši broj zahtjeva.", [("warning", "17")]),
        ("Пошаљи образац до петка.", [("warning", "17")]),
        ("Poslali smo tebi obrazac.", [("warning", "17")]),
        ("Plan je gotov; opština ga je usvojila.", [("error", "16")]),
        ("План је готов — општина га је усвојила.", [("error", "16")]),
        ("Pošalji npr. račun, potvrdu i sl.", [("error", "16")]),
        ("Пошаљи НПР. рачун, потврду и сл.", [("error", "16")]),
        ("Plan je važio 2020–2024.", [("warning", "16")]),
        ("Radovi su počeli 12. 3. 2024.", [("warning", "18")]),
        ("Radovi su počeli 12/03/2024 i 12-03-2024.", [("warning", "18")]),
        ("Радови су почели 12. марта 2024.", [("warning", "18")]),
        ("Staza je duga 2.4 km.", [("error", "20")]),
        ("Стаза је дуга 2.4 км.", [("error", "20")]),
        ("Udio iznosi 32 %.", [("warning", "20")]),
        ("Удио износи 32 %.", [("warning", "20")]),
        ("Urađeno je 40000 mjerenja.", [("warning", "20")]),
        ("Staza je duga 5000 m.", [("warning", "20")]),
        ("Урађено је 40 000 мјерења.", [("warning", "20")]),
        ("Prema izvještaju, staza je duga 2,4km.", [("warning", "20")]),
        ("Према извјештају, стаза је дуга 2,4км.", [("warning", "20")]),
        ("Koliko je prijava stiglo ?", [("warning", "20")]),
        ("Da li je udio 32% ?", [("warning", "20")]),
        ("U izvještaju piše «U obradi».", [("warning", "20")]),
        ("У извјештају пише „ У обради “.", [("warning", "20")]),
        ("Je l' blizu?", [("warning", "20")]),
        ("Је л' близу?", [("warning", "20")]),
        ("Neznam odgovor.", [("warning", "20")]),
        ("Незнамо одговор.", [("warning", "20")]),
        ("U obrascu piše „Navodno kasni“, a opština je podbacila.", [("warning", "6")]),
        (" ".join(["riječ"] * 26) + ".", [("warning", "13")]),
    ],
}
