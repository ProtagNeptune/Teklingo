"""Jasan bosanski (standard Bosnian in Latin script) for the Teklingo linter.

The wording and conventions follow rules/JASAN-BOSANSKI.md. The sources and
editorial choices are recorded in .handoff/bs.md.
"""
import re

CODE = "bs"
RULES_FILENAME = "JASAN-BOSANSKI"

LEGAL_REVIEW = (
    ("optužen", "optužena", "osuđen", "osuđena"),
    "Provjerite izvor, odgovor i fazu postupka.",
)

WORDS = [
    ("4", r"navodno|navodn(?:i|a|e|og|oga|om|ome|oj|im|ima|ih|u)|priča se da|kako se priča|prema neslužbenim informacijama",
     "provjerite ima li tvrdnja izvor ili je izostavite"),
    ("6", r"prizna(?:o|la|li|le|je|ju)|pohvali(?:o|la|li|le) se|se pohvali(?:o|la|li|le)",
     "provjerite dodaje li glagol ocjenu. Prenesite ono što je osoba rekla"),
    ("7", r"skandal(?:a|u|om|i|ima)?|katastrof[aeiou]|takozvan[aeio]|napokon"
          r"|samo(?=\s+\d)|rekord(?:a|u|om|i|ima)?",
     "provjerite izražava li riječ sud. Navedite podatak i izvor"),
    ("8", r"naknadno|važno je napomenuti da|provesti provjeru|izvršiti provjeru",
     "provjerite možete li upotrijebiti kraći izraz ili glagol"),
]

ABBREVIATIONS = r"[nN][pP][rR]\.|[tT][jJ]\.|[iI][tT][dD]\.|[iI]\s+[sS][lL]\."

MONTHS = (r"januara|februara|marta|aprila|maja|juna|jula|augusta|septembra"
          r"|oktobra|novembra|decembra")
DATES = [
    r"\b\d{1,2}\.\s*\d{1,2}\.\s*\d{4}\b",
    r"\b\d{1,2}([/-])\d{1,2}\1\d{4}\b",
    r"\b\d{1,2}\.?\s+(?:" + MONTHS + r")\s+\d{4}\b",
]

MESSAGES = (
    "tačku sa zarezom zamijenite tačkom ili veznikom",
    "crtu u rečenici zamijenite tačkom ili veznikom",
    "napišite izraz u punom obliku",
    "za pun datum koristite GGGG-MM-DD",
)
RANGE_MESSAGE = "napišite raspon riječima, kao u „od 2020. do 2024. godine“"
ITALIC_NOTE = " (zanemarite upozorenje ako je izraz dio naslova)"
SENTENCE_MESSAGE = "Broj riječi: {count}. Podijelite rečenicu, osim ako tačnost traži drugačije"  # rule 13
SUMMARY_MESSAGE = "Greške: {errors}. Upozorenja: {warnings}. Broj nije presuda."

GROUP_MESSAGE = "ako je riječ o količini, odvojite hiljade tačkom (25.000)"
REFERENCES = (r"poglavl(?:je|ja|ju)|odjelja(?:k|ka|ku)|član(?:a|u|om)?|tačk[aeiou]"
              r"|tabel[aeiou]|slik[aeiou]|prilo(?:g|ga|gu)|verzij[aeiou]"
              r"|pravil[ao]|lekcij[aeiou]|broj(?:a|u|em)?|oznaka|šifra|§")

TYPOGRAPHY = {
    "quotes": "„“",
    "quote_message": "ovo izdanje koristi navodnike „…“",
    "quote_space_message": "uklonite razmak s unutrašnje strane navodnika",
    "decimal_message": "za decimalni broj koristite zarez (2,4)",
    "group_message": GROUP_MESSAGE,
    "group_separator": ".",
    "percent_message": "pišite znak % odmah iza broja (2,4%)",
    "percent_attached": True,
    # Clock times (H.MM, HH.MM): a time word after or before them, or a range.
    "time_before": r"u|od|do",
    "time_after": r"sat(?:i|a)?|h|časova?",
    "time_from": r"od",
    "time_to": r"do",
    # Require an address boundary. A capital can also start a demonym (70000 Bošnjaka).
    "number_exempt": r"(?:^|,|:)\s*[78]\d{4}(?=\s+[A-ZČĆĐŠŽ][a-zčćđšž]+(?:\s+[A-ZČĆĐŠŽ][a-zčćđšž]+)*[.,]?$)",
    "spelling": [(r"kur'(?:an(?:a|u|om)?|ansk\w*)",
                  "u ovom izdanju koristite apostrof ’ u riječi Kur’an i njenim oblicima")],
    "reference": REFERENCES,
    "list_join": r"i|ili",  # a reference word covers a list: 2.1 i 2.2
    "quantity": r"m²|m³|kwh|hz|post[oa]|procen(?:t|ta|ata|tu)|mar(?:ka|ke|aka)|eura?|milion(?:a)?",
}

QUOTE_PAIRS = {"„": "“”", "“": "”", "«": "»", "»": "«"}

# Warn on spaced thousands with at least five digits. Four-digit quantities
# and identifiers need a writer's judgement. Other guides allow spaced groups.
SPACE_GROUP = re.compile(r"(?<![\w.,/-])[-−]?(?:\d{2,3}(?:[ \u00a0\u2009\u202f]\d{3})+"
                         r"|\d(?:[ \u00a0\u2009\u202f]\d{3}){2,})(?!\w|[./-]\d)")
REFERENCE_BEFORE = re.compile(r"(?<!\w)(?:" + REFERENCES + r")\s+$", re.I)
ATTACHED_UNIT = re.compile(r"(?<![\w.,/-])\d+(?:[.,]\d+)*(?:km|cm|mm|ml|mg|kg|Hz|kW|kWh|MW|m²|m³)(?!\w)")
FORMAL_ADDRESS = re.compile(r"(?<=[a-zčćđšž0-9,] )(?:Vi|Vas|Vam|Vaš(?:a|e|eg|em|im|ih|oj|u)?)(?![\w’-])")


def extra_checks(line, prose, add):
    for match in SPACE_GROUP.finditer(prose):
        if not REFERENCE_BEFORE.search(prose[:match.start()]):
            add("warning", "20", GROUP_MESSAGE, prose, match)
    for match in ATTACHED_UNIT.finditer(prose):
        add("warning", "20", "provjerite razmak između broja i oznake jedinice", prose, match)
    for match in FORMAL_ADDRESS.finditer(prose):
        add("warning", "17", "u uputi za javnost pišite oblike zamjenice „vi“ malim slovom (u dopisu jednoj osobi veliko slovo je dopušteno)", prose, match)


SELF_TESTS = {
    "good": [
        # Clock times, references in a list, codes and nested quotes (core options).
        'Ured radi od 8.00 do 16.00. Adresa je Titova 7, 71000 Sarajevo.',
        "Vijeće je donijelo odluku 2025-02-14. Odluka vrijedi od danas.",
        "Isporuka može kasniti ako potraje snijeg, prema procjeni službe.",
        "Prema računu, stiglo je 4500 kg opreme vrijedne 25.000 maraka.",
        "Šećer ima masu od 2,4 kg po vreći. Udio je 2,4% mase.",
        "U tabeli 1.2 je raspored. Poglavlje 3.4 opisuje uslove. Oznaka 25437 je na dnu.",
        "Služba radi od 2024. godine. Pogledajte tabelu 2026.",
        "U čitaonici su izdanja Kur’ana i časopisa. Građa uključuje i članke o džematu.",
        "Vi možete poslati i sken. Služba će vam odgovoriti.",
        "Voz polazi u 14.30 sati. Ured radi od 8.00 h. Voz polazi u 14.30.",
        "Ovo izdanje koristi navodnike „…“ i navodnik u paru.",
        "Ured je rekao „navodno“. U zapisniku stoji „Priznala je grešku; bila je to katastrofa.“",
        "U izvještaju piše „Navodno su\npriznali grešku.“ Služba je objavila izvještaj.",
    ],
    "bad": [
        ("U gradu živi 70000 Bošnjaka.", [("warning", "20")]),
        ("Radovi navodno kasne.", [("warning", "4")]),
        ("Navodni prekršaj nije dokazan.", [("warning", "4")]),
        ("Uprava je priznala grešku.", [("warning", "6")]),
        ("Rezultat je katastrofa.", [("warning", "7")]),
        ("Služba će izvršiti provjeru računa.", [("warning", "8")]),
        ("Pošaljite Vaš zahtjev.", [("warning", "17")]),
        ("Služba radi; ured je otvoren.", [("error", "16")]),
        ("Služba – kaže plan – otvara novi ured.", [("error", "16")]),
        ("Plan je vrijedio 2020-2024.", [("warning", "16")]),
        ("Navedite npr. račun.", [("error", "16")]),
        ("To je naknada, tj. cijena usluge.", [("error", "16")]),
        ("Uzmite račun itd.", [("error", "16")]),
        ("Ponesite potvrdu i sl.", [("error", "16")]),
        ("Plan je objavljen 14. 2. 2025.", [("warning", "18")]),
        ("Plan je objavljen 14.02.2025.", [("warning", "18")]),
        ("Plan je objavljen 14/02/2025.", [("warning", "18")]),
        ("Plan je objavljen 14-02-2025.", [("warning", "18")]),
        ("Plan je objavljen 14. februara 2025.", [("warning", "18")]),
        ('U zapisu je oznaka "u obradi".', [("warning", "20")]),
        ("U zapisu je oznaka „ u obradi “.", [("warning", "20")]),
        ("U pakovanju ima 2.4 kg.", [("error", "20")]),
        ("Udio je 2.4 prema izvještaju.", [("warning", "20")]),
        ("Udio je 2,4 %.", [("warning", "20")]),
        ("Grupa je sakupila 25000 potpisa.", [("warning", "20")]),
        ("Grupa je sakupila 25 000 potpisa.", [("warning", "20")]),
        ("U pakovanju ima 2,4kg šećera.", [("warning", "20")]),
        ("Put je dug 12km.", [("warning", "20")]),
        ("Polazak: 14.30.", [("warning", "20")]),
        ("U čitaonici je izdanje Kur'ana.", [("warning", "20")]),
    ],
}
