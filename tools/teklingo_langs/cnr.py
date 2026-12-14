"""Jasan crnogorski (standard Montenegrin) for the Teklingo linter.

The edition is written in Latin script. Checks also cover Cyrillic.
The rules and source notes are in rules/JASAN-CRNOGORSKI.md and .handoff/cnr.md.
"""
import re

CODE = "cnr"
RULES_FILENAME = "JASAN-CRNOGORSKI"

MONTHS = (
    r"januar(?:a)?|februar(?:a)?|mart(?:a)?|april(?:a)?|maj(?:a)?|jun(?:a)?"
    r"|jul(?:a)?|avgust(?:a)?|septemb(?:ar|ra)|oktob(?:ar|ra)|novemb(?:ar|ra)|decemb(?:ar|ra)"
    r"|јануар(?:а)?|фебруар(?:а)?|март(?:а)?|април(?:а)?|мај(?:а)?|јун(?:а)?"
    r"|јул(?:а)?|август(?:а)?|септемб(?:ар|ра)|октоб(?:ар|ра)|новемб(?:ар|ра)|децемб(?:ар|ра)"
)

WORDS = [
    ("4", r"navodn[oa]|po glasinama|priča se da|priča se,\s*da"
          r"|наводн[оа]|по гласинама|прича се да|прича се,\s*да",
     "provjeri izvor tvrdnje pa ga navedi ili izostavi tvrdnju"),
    ("6", r"tvrd(?:i|e|io|ila|ili|ile)|prizna(?:je|ju|o|la|lo|li|le|ti)"
          r"|(?:po)?hval(?:i|e|io|ila|ilo|ili|ile|iti)\s+se|se\s+(?:po)?hval(?:i|e|io|ila|ilo|ili|ile)"
          r"|podbaci(?:o|la|lo|li|le|ti)"
          r"|тврд(?:и|е|ио|ила|или|иле)|призна(?:је|ју|о|ла|ло|ли|ле|ти)"
          r"|(?:по)?хвал(?:и|е|ио|ила|ило|или|иле|ити)\s+се|се\s+(?:по)?хвал(?:и|е|ио|ила|ило|или|иле)"
          r"|подбаци(?:о|ла|ло|ли|ле|ти)",
     "provjeri dodaje li glagol sud. Navedi šta je osoba uradila ili rekla"),
    ("7", r"skandal\w*|katastrof\w*|srama?n\w*|takozvan\w*|konačno|laž|izdaj(?:a|om|nik\w*)|rekord\w*"
          r"|(?:svega|samo)(?=\s+\d)|uprkos"
          r"|скандал\w*|катастроф\w*|срама?н\w*|такозван\w*|коначно|лаж|издај(?:а|ом|ник\w*)|рекорд\w*"
          r"|(?:свега|само)(?=\s+\d)|упркос",
     "provjeri izražava li riječ sud. Daj činjenicu ili brojku"),
    ("8", r"otpoč\w*|aproksimativno|u cilju|implementacij\w*|izvrš\w* provjer\w*|važno je napomenuti da"
          r"|отпоч\w*|апроксимативно|у циљу|имплементациј\w*|изврш\w* провјер\w*|важно је напоменути да",
     "probaj riječ iz svakodnevnog govora"),
    ("17", r"mol(?:i|e) se (?:podnosioci|korisnici)|мол(?:и|е) се (?:подносиоци|корисници)",
     "ako se obraćaš čitaocu, koristi drugo lice jednine"),
]

# The shared loader compiles this pattern without re.I.
ABBREVIATIONS = r"(?i:npr\.|tj\.|itd\.|i[ \t\u00a0]+sl\.|нпр\.|тј\.|итд\.|и[ \t\u00a0]+сл\.)"

DATES = [
    r"\b\d{1,2}([/.])\s*\d{1,2}\s*\1\s*\d{4}\b",
    r"\b\d{1,2}-\d{1,2}-\d{4}\b",
    r"\b\d{1,2}\.?\s+(?:" + MONTHS + r")\s+\d{4}\b",
]

MESSAGES = (
    "tačka sa zarezom. Napiši dvije rečenice",
    "crta između djelova rečenice. Odvoji rečenice ili ih poveži riječima",
    "napiši pune riječi, kao u izrazu „na primjer“",
    "za pun datum koristi format GGGG-MM-DD",
)
RANGE_MESSAGE = "napiši raspon riječima, kao u izrazu „od 2020. do 2024. godine“"
ITALIC_NOTE = " (preskoči upozorenje ako je izraz dio naslova)"

TYPOGRAPHY = {
    "quotes": "„“",
    "quote_message": "u ovom izdanju koristi navodnike „…“",
    "quote_space_message": "ukloni razmak s unutrašnje strane navodnika",
    "decimal_message": "za decimalni broj koristi zarez (1,9)",
    "group_message": "provjeri broj. U velikim količinama koristi tačku između grupa cifara (40.000)",
    "group_min_digits": 4,
    "group_separator": ".",
    "year_before": r"godina|godine|godini|od|do|tokom|година|године|години|од|до|током",
    "percent_attached": True,
    "percent_message": "piši znak % uz broj (32%)",
    "reference": (
        r"član(?:u|a)?|stav(?:u|a)?|odjeljak|odjeljku|poglavl(?:je|ju|ja)|stran(?:a|i|u)"
        r"|pravil(?:o|u|a)|tačk(?:a|i|u)|tabel(?:a|i|u)|slik(?:a|i|u)|verzij(?:a|i|u)|broj(?:u|a)?|šifr(?:a|i|u)"
        r"|члан(?:у|а)?|став(?:у|а)?|одјељак|одјељку|поглављ(?:е|у|а)|стран(?:а|и|у)"
        r"|правил(?:о|у|а)|тачк(?:а|и|у)|табел(?:а|и|у)|слик(?:а|и|у)|верзиј(?:а|и|у)|број(?:у|а)?|шифр(?:а|и|у)"
    ),
    "quantity": (
        r"eur(?:o|a)|milion(?:a)?|milijard(?:a|e|i)|procen(?:at|ta|ata)|met(?:ar|ra|ara)|litar(?:a)?|litr[ai]"
        r"|еур(?:о|а)|милион(?:а)?|милијард(?:а|е|и)|процен(?:ат|та|ата)|мет(?:ар|ра|ара)|литар(?:а)?|литр[аи]"
        r"|kilomet(?:ar|ra|ara)|километ(?:ар|ра|ара)|км|цм|мм|м|кг|мг|г|т|л|ха"
    ),
    "not_decimal_after": r"čas(?:ova|a)?|sat(?:i|a)?|час(?:ова|а)?|сат(?:и|а)?",
    "spelling": [
        (r"nezna(?:mo|m|š|te|ju)?|незна(?:мо|м|ш|те|ју)?", "provjeri odrični oblik. Piši „ne znam“ odvojeno"),
    ],
}

# Mask both standard typesetting variants as well as straight quotes.
QUOTE_PAIRS = {"„": "“”", "«": "»", '"': '"'}

FORMAL_ADDRESS = re.compile(r"\b(?:Vi|Vas|Vam|Vaš\w*|Ви|Вас|Вам|Ваш\w*)\b")
STRAIGHT_APOSTROPHE = re.compile(r"(?<=\w)'(?:\w)?")
SPACED_GROUP = re.compile(r"(?<![\w.,/-])\d{1,3}(?:[ \u00a0\u2009\u202f]\d{3})+(?!\w|[./-]\d)")
ATTACHED_UNIT = re.compile(r"(?<=\d)(?:km|cm|mm|kg|mg|ha|m|g|l|L|°C|км|цм|мм|кг|мг|ха|м|г|л)(?!\w)")
SPACE_BEFORE_MARK = re.compile(r"(?<=[\w%)“”»])[^\S\n]+[?!]")


def extra_checks(line, prose, add):
    for match in FORMAL_ADDRESS.finditer(prose):
        add("warning", "17", "provjeri obraćanje. Čitaocu se obrati u drugom licu jednine", prose, match)
    for match in STRAIGHT_APOSTROPHE.finditer(prose):
        add("warning", "20", "za apostrof koristi znak ’. Sačuvaj izvorni oblik imena", prose, match)
    for match in SPACED_GROUP.finditer(prose):
        add("warning", "20", TYPOGRAPHY["group_message"], prose, match)
    for match in ATTACHED_UNIT.finditer(prose):
        add("warning", "20", "ako je riječ o mjernoj jedinici, odvoji oznaku razmakom (5 km)", prose, match)
    for match in SPACE_BEFORE_MARK.finditer(prose):
        add("warning", "20", "upitnik ili uzvičnik prisloni uz prethodnu riječ", prose, match)


SELF_TESTS = {
    "good": [
        "Opština je usvojila plan 2024-03-12. Plan važi još dvije godine. Pošalji obrazac.",
        "Општина је усвојила план 2024-03-12. План важи још двије године. Пошаљи образац.",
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
        "Čitaj naglas. Čuješ li riječ?",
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
        ("Poslali smo Vam obrazac.", [("warning", "17")]),
        ("Послали смо Вам образац.", [("warning", "17")]),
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
