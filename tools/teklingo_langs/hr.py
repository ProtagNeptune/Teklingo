"""Jasan hrvatski (hr): standard Croatian in Latin script.

The word lists and checks follow rules/JASAN-HRVATSKI.md. The sources are
the Croatian ministry clear-communication guide (Uputa o upotrebi jezika i
terminologije, 2015), Hrvatski pravopis (pravopis.hr) and Hrvatska školska
gramatika (gramatika.hr) of the Institute of Croatian Language, the Croatian
part of the EU Interinstitutional Style Guide (style-guide.europa.eu/hr),
and gov.hr (Postanite e-Građanin). See .handoff/hr.md.

Standard library only. MIT licence, like the rest of Teklingo.
"""
import re

CODE = "hr"
RULES_FILENAME = "JASAN-HRVATSKI"

LEGAL_REVIEW = (
    ("optužen", "optužena", "osuđen", "osuđena"),
    "Provjerite izvor, odgovor i fazu postupka.",
)

MID_SENTENCE = r"(?<=[^\s.!?:]\s)"  # a capital letter that does not start a sentence

WORDS = [
    # Rule 4: hearsay.
    ("4", r"navodno|tobož\w*|priča\s+se(?:,\s*|\s+)da|govori\s+se(?:,\s*|\s+)da|šuška\s+se(?:,\s*|\s+)da"
          r"|prema\s+neslužbenim\s+(?:informacijama|izvorima|podatcima|podacima)"
          r"|iz\s+neslužbenih\s+izvora|neslužbeno\s+se\s+doznaje",
     "provjerite je li riječ o glasini: navedite imenovani izvor ili izostavite tvrdnju"),
    # Rule 6: verbs that judge. "Tvrdi" and "tvrde" can also be adjectives.
    ("6", r"tvrdi(?:o|la|lo|li|le|ti|m|š|mo|te)|tvrdeći|(?:tvrdi|tvrde)(?=\s+(?:da|kako)\b)"
          r"|prizna(?:o|la|lo|li|le|ti|je|ju|jemo|jete|jem|ješ)?"
          r"|se\s+(?:po)?hvali(?:o|la|lo|li|le|ti|m|š|mo|te)?|se\s+hval(?:i|e)"
          r"|(?:po)?hvali(?:o|la|lo|li|le|ti)?\s+se|hval(?:i|e)\s+se"
          r"|doživi(?:o|la|lo|li|le|ti)\s+neuspjeh|doživljava\w*\s+neuspjeh"
          r"|(?:napravi(?:o|la|lo|li|le|ti)|načini(?:o|la|lo|li|le|ti))\s+zaokret"
          r"|zaokret\s+od\s+180\s+stupnjeva",
     "provjerite izriče li glagol sud: napišite „rekao je”, „nije ostvario cilj” ili „promijenio je stajalište”"),
    # Rule 7: words that judge. "samo" and "tek" only before a figure.
    ("7", r"laž(?:i|u|ima|an|n\w*)?|lagao|lagala|lagali|lažac|lažljiv\w*"
          r"|izdaj(?:a|i|om|ama|nik\w*|nič\w*)|za\s+izdaju"
          r"|skandal\w*|afer\w*|katastrof\w*|fijask\w*|sramot\w*|takozvan\w*"
          r"|napokon|konačno|(?:samo|tek)(?=\s+(?:otprilike\s+|oko\s+|do\s+)?\d)"
          r"|unatoč|usprkos|masovn\w*|ogromn\w*|dramatičn\w*|spektakularn\w*|rekord\w*",
     "provjerite izriče li riječ sud: navedite broj ili činjenicu"),
    # Rule 8: formal words, anglicisms, bureaucratic verb+noun pairs and pleonasms
    # from the Croatian ministry guide (Uputa o upotrebi jezika i terminologije).
    ("8", r"aproksimativn\w*|otpoče\w*|implementacij\w*|implementira\w*|evaluacij\w*|evaluira\w*|monitoring\w*"
          r"|uslijed|tokom|ukoliko|po\s+pitanju|na\s+(?:dnevnoj|tjednoj|mjesečnoj|godišnjoj)\s+bazi"
          r"|no\s+međutim|čak\s+štoviše|čak\s+dapače|često\s+puta|vremenski\s+period|vremensko\s+razdoblje"
          r"|međusobna\s+suradnja|potencijalna\s+mogućnost|daljnji\s+rast"
          r"|donije(?:ti|o|la|lo|li|le)\s+odluku|donosi(?:ti|o|la|li)?\s+odluku"
          r"|da(?:ti|o|la|lo|li|le)\s+izjavu|daje\s+izjavu"
          r"|značajn\w*|ključn\w*|robust\w*|sveobuhvatn\w*|vrijedi\s+napomenuti|treba\s+napomenuti|valja\s+istaknuti",
     "rabite svakodnevnu riječ ili izraz"),
    # Rule 14: passive agent with "od strane" (EU style guide 10.2.2).
    ("14", r"od\s+strane",
     "izbjegavajte „od strane” uz pasiv: napišite rečenicu u aktivu i imenujte vršitelja"),
    # Rule 15: distinctive literary past forms and redundant aspect prefixes (EU 10.2.1).
    # "Donese" can be present, and an imperfective perfect can describe repeated action.
    ("15", r"bijaše|bijahu|bješe|bjehu|reče|rekoše|donesoše|usvojiše|potpisaše|objaviše|otvoriše|odlučiše"
           r"|ispoštova\w*|prokomentira\w*",
     "provjerite glagolsko vrijeme i vid. Za završeni događaj rabite perfekt (usvojio je, donio je)"),
    # Rule 17: impersonal bureaucratic formulas and informal "ti" forms.
    # Bare "ti" is also the plural demonstrative ("ti zakoni"), so only match it before 2sg verbs.
    ("17", r"potrebno\s+je\s+\w+(?:ti|ći)|dužn[aioe]\s+(?:je|su)\s+\w+(?:ti|ći)"
           r"|obvez[an]\w*\s+(?:je|su)\s+\w+(?:ti|ći)"
           r"|podnositelj(?:i)?\s+(?:zahtjeva\s+)?(?:je|su)\s+(?:dužan|dužni|obvezan|obvezni)"
           r"|korisnik\s+je\s+(?:dužan|obvezan)|moli\s+se\s+(?:korisnik|podnositelj|čitatelj)\w*"
           r"|tvoj\w*|tebi|tebe|tobom|ti\s+(?:si|imaš|trebaš|moraš|možeš|želiš|pišeš|čitaš|radiš)",
     "obratite se čitatelju izravno malim „vi” („treba vam”, „pošaljite”)"),
]

# Rule 16: always errors. Case-sensitive. "i sl." and "i dr." require "i " so "dr. sc." passes.
ABBREVIATIONS = (r"[nN]pr\.|[tT]j\.|[iI]td\.|[iI]\s+sl\.|[iI]\s+dr\.|[tT]zv\.|[uU]sp\.|[oO]dn\."
                 r"|[eE]\.g\.|[iI]\.e\.|[eE]tc\.")

MONTHS = (r"siječnja|veljače|ožujka|travnja|svibnja|lipnja|srpnja|kolovoza|rujna|listopada|studenoga|studenog|prosinca"
          r"|siječanj|veljača|ožujak|travanj|svibanj|lipanj|srpanj|kolovoz|rujan|listopad|studeni|prosinac")

DATES = [
    r"\b\d{1,2}\.\s*\d{1,2}\.\s*\d{4}\.?",
    r"\b\d{1,2}/\d{1,2}/\d{4}\b",
    r"\b\d{1,2}-\d{1,2}-\d{4}\b",
    r"\b\d{1,2}\.\s+(?:" + MONTHS + r")\s+\d{4}\.?",
    r"\b\d{1,2}\.\s*(?-i:I|II|III|IV|V|VI|VII|VIII|IX|X|XI|XII)\.\s*\d{4}\.?",
]

MESSAGES = (
    "točka sa zarezom: napišite dvije rečenice",
    "crtica uporabljena kao rečenični znak: napišite dvije rečenice",
    "kratica: napišite puni izraz, na primjer „na primjer” ili „to jest”",
    "točan datum: rabite oblik GGGG-MM-DD",
)
RANGE_MESSAGE = "raspon: napišite „od 2020. do 2024. godine”"
ITALIC_NOTE = " (kurziv: zanemarite ako je naslov)"
SENTENCE_MESSAGE = "Broj riječi: {count}. Podijelite rečenicu, osim ako to traži točnost"  # rule 13
SUMMARY_MESSAGE = "Pogreške: {errors}. Upozorenja: {warnings}. Broj nije presuda."

TYPOGRAPHY = {
    "quotes": "„”",
    "quote_message": "rabite hrvatske navodnike „…”",
    "quote_space_message": "uklonite razmake unutar navodnika",
    "decimal_message": "rabite decimalni zarez (1,9)",
    # Hrvatski pravopis (pravopis.hr/pravilo/bjelina/54/) groups thousands from 10 000
    # with a space; 4-digit numbers stay ungrouped (5000).
    "group_message": "tisućice od pet znamenaka odvajajte nedjeljivim razmakom (40 000), ne točkom ni običnim razmakom."
                     " Ako je decimalni broj, rabite zarez",
    "group_min_digits": 5,
    "percent_message": "ispred % stavite nedjeljivi razmak (32 %)",
    # Clock times (H.MM, HH.MM): a time word after or before them, or a range.
    "time_before": r"u|od|do",
    "time_after": r"sat(?:i|a)?|h",
    "time_from": r"od",
    "time_to": r"do",
    "spelling": [
        # Common č/ć misspellings (pravopis.hr/pravilo/glas-c/1/ and 2/).
        (r"obeč\w*|izvješč\w*|sljedeč\w*|buduč\w*|moguč\w*|tisuč\w*"
         r"|opčin(?:a|u|om|ama|sk\w*)|pomoč(?:i|u|ni\w*)?|kuč(?:a|e|i|u|om|ama|anstv\w*)"
         r"|več(?:i|a|eg|ega|em|emu|im|ima|ih|in\w*|oj|om)"
         r"|ćlan(?:ak|ka|ku|kom|ci|aka|cima|ov\w*)|raćun\w*|toćn\w*|toćan|odluć\w*"
         r"|poćet\w*|poćinj\w*|ućin(?:ak|ka|ku|kom|ci|iti|io|ila|ilo|ili|ile|kovit\w*)"
         r"|rijeć(?:i|ima|ju)?|rećenic\w*|ćinjenic\w*|podrućj\w*",
         "provjerite pisanje slova č i ć (obećanje, općina, izvješće, sljedeći, članak, račun, točan)"),
        # Futur I of common -ti verbs keeps no final -i before ću/ćeš/će/ćemo/ćete.
        (r"(?:biti|raditi|pisati|imati|morati|trebati|poslati|donijeti|objaviti|obavijestiti"
         r"|odlučiti|provesti|završiti|početi|otvoriti|zatvoriti|platiti|dobiti|vidjeti|znati|tražiti)"
         r"\s+(?:ću|ćeš|će|ćemo|ćete)",
         "u futuru I. glagolu na -ti ispred „ću/će” ispustite završno -i (radit ću, obavijestit ćemo)"),
        # Conditional of biti: bih, bi, bi, bismo, biste, bi.
        (r"(?:ja|mi|vi)\s+bi",
         "u kondicionalu rabite „ja bih”, „mi bismo” i „vi biste”"),
        # Missing diacritic in common word "sljedeći".
        (r"sljedec[iaeo]\w*",
         "provjerite slovo ć u riječi „sljedeći”"),
    ],
    "reference": r"član(?:ak|ka|ku|kom|ci|aka|cima)?|čl\.|stav(?:ak|ka|ku|kom|ci|aka)?|st\."
                 r"|točk\w*|odjelj\w*|poglavlj\w*|odlom\w*|pravil\w*|lekcij\w*|verzij\w*"
                 r"|prilo\w*|tablic\w*|slik\w*|sl\.|grafikon\w*|br\.|broj\w*|str\.|stranic\w*"
                 r"|šifr\w*|oznak\w*|identifikator\w*|OIB|§",
    "list_join": r"i|ili",  # a reference word covers a list: 2.1 i 2.2
    "quantity": r"eur(?:a|o|ima|om|u)?|dolar\w*|kun\w*|kn|mln|mld|milijun\w*|milijard\w*|postot\w*|posto",
}

# A Croatian quote opens with „ and closes with ”. A German “ also closes it, so
# a wrong closing mark gets a warning and does not hide the following lines.
QUOTE_PAIRS = {"„": "”“"}

# Case-sensitive checks run in extra_checks.
CAP_VI = re.compile(MID_SENTENCE + r"(?:Vi|Vas|Vam|Vama|Vaš(?:a|e|i|eg|ega|em|emu|ih|im|ima|oj|om|u)?)(?![\w’'])")
ISO_DOT = re.compile(r"\b\d{4}-\d{2}-\d{2}\.(?=\s+(?:[a-zčćđšž]|godin))")
ACRONYM_NO_HYPHEN = re.compile(
    r"(?<![\w-])(?:EU|NATO|MUP|BDP|PDV|UN|SAD|HNB|HAZU|HNK|UNESCO|UNICEF|OECD)(?:a|u|om|em|ov\w*)(?![\w-])"
)


def extra_checks(line, prose, add):
    for m in CAP_VI.finditer(prose):
        add("warning", "17", "pišite „vi” i „vaš” malim slovom kad se obraćate općemu čitatelju", prose, m)
    for m in ISO_DOT.finditer(prose):
        add("warning", "18", "iza ISO datuma GGGG-MM-DD ne pišite točku", prose, m)
    for m in ACRONYM_NO_HYPHEN.finditer(prose):
        add("warning", "19", "padežni nastavak pokrate odvojite spojnicom: „EU-a”, „NATO-u”, „BDP-a”", prose, m)


NB = "\u00a0"
SELF_TESTS = {
    "good": [
        # Clock times, references in a list, codes and nested quotes (core options).
        'Ured radi od 8.00 do 16.00 sati.',
        # Rules 14, 15, 17 and 18: active voice, perfective perfekt, lowercase vi, ISO date.
        "Sabor je donio zakon 2024-03-12. Zakon određuje cilj od 32" + NB + "%. Treba vam besplatan račun.",
        "Pošaljite obrazac do roka. Ti zakoni vrijede za sve općine. Provjerite svoje podatke.",
        # Quotations: no word check inside quotes, nested quotes, wrapped quotes.
        "Ministar je rekao: „Navodno je to skandal; izgrađeno je samo 3%, npr. u gradu.”",
        "Izvješće navodi: „Status ‘Ispunjeno’ ima 5 obećanja, a 2 su ‘U tijeku’.”",
        "Priopćenje navodi: „Plan je spreman.\nVijeće je usvojilo mjeru u svibnju.” Sjednica je 2025-06-02.",
        # Valid uncertainty that a source states.
        "Prema izvješću, plan bi mogao stajati više. Vlada može proširiti mjeru 2027. godine.",
        "Ministar je potvrdio da je izvješće točno. Prema zavodu, cijene su porasle za otprilike 10" + NB + "%.",
        # Units next to words, money, 4- and 5-digit numbers, times.
        "Cesta je duga 12,5" + NB + "km. Paket teži 1,5" + NB + "kg. Općina je potrošila 40" + NB + "000 eura i 5000 eura.",
        "Sjednica počinje u 11.00 sati. Proračun iznosi 2 milijarde eura. Stopa je porasla za 0,25 postotnih bodova.",
        # Years, ranges written out, section and table numbers, academic titles with "dr.".
        "Godine 2024. općina je otvorila 2 škole. Od 2020. do 2024. godine broj učenika porastao je.",
        "Pogledajte točku 6.5 i tablicu 1.2. Verzija 2.0 opisana je u poglavlju 4.3. Članak 5.1 navodi rok.",
        "Izvješće je napisala dr. sc. Ana Horvat. Odluka EU-a i NATO-a vrijedi u RH i BiH.",
        # Croatian letters (č, ć, đ, š, ž), Futur I, conditional, plural nouns ending in -ti.
        "Članak točno navodi obećanje općine i izvješće za sljedeću godinu. Radit ćemo po planu.",
        "Mi bismo željeli provjeriti račun. Rezultati će biti objavljeni u petak.",
        "Ta priča uvijek opčini djecu. Kad dostavljač donese račun, provjerite iznos.",
        "Knjižnica je godinama objavljivala popis novih knjiga.",
        "Na obrascu je upisana šifra 123456.",
        "Tvrdi sir zrije tri mjeseca. Općina izdaje potvrde radnim danom.",
        # Capital "Vi" at sentence start is normal capitalisation.
        "Vi imate pravo na uvid u podatke. Vaš zahtjev obrađen je 2025-04-10.",
    ],
    "bad": [
        ('Put traje 2.5 sata.', [('warning', '20')]),
        ("Ministar je navodno primio izvješće.", [("warning", "4")]),
        ("Priča se da je direktor sakrio gubitke.", [("warning", "4")]),
        ("Ministar tvrdi da je proračun točan.", [("warning", "6")]),
        ("Ministar je priznao da je pogriješio.", [("warning", "6")]),
        ("Tvrtka se hvalila dobiti.", [("warning", "6")]),
        ("Vlada je doživjela neuspjeh i napravila zaokret.", [("warning", "6")]),
        ("To je skandal i katastrofa.", [("warning", "7")]),
        ("Okrivio ih je za izdaju.", [("warning", "7")]),
        ("Izgrađeno je samo 3000 stanova.", [("warning", "7")]),
        ("Unatoč kašnjenju stranka je napokon objavila program.", [("warning", "7")]),
        ("Vlada će otpočeti implementaciju uslijed novih okolnosti.", [("warning", "8")]),
        ("No međutim, ministar je donio odluku po pitanju plana.", [("warning", "8")]),
        ("Zakon je donesen od strane Sabora.", [("warning", "14")]),
        ("Most otvoriše za promet u svibnju.", [("warning", "15")]),
        ("Ured je ispoštovao rok.", [("warning", "15")]),
        ("Potrebno je dostaviti obrazac. Podnositelj je dužan platiti pristojbu.", [("warning", "17")]),
        ("Pošalji svoj obrazac jer tvoj zahtjev čeka.", [("warning", "17")]),
        ("Molimo Vas da provjerite Vaš račun.", [("warning", "17")]),
        ("Plan vrijedi za škole, npr. osnovne, tj. javne, itd.", [("error", "16")]),
        ("Mjera obuhvaća ceste, mostove i sl. te parkove i dr.", [("error", "16")]),
        ("Plan je spreman; izvješće čeka.", [("error", "16")]),
        ("Plan — prema ministru — počinje u lipnju.", [("error", "16")]),
        ("Program je trajao 2020–2024.", [("warning", "16")]),
        ("Sjednica je održana 12.03.2024. i 12/03/2024.", [("warning", "18")]),
        ("Most je otvoren 20. svibnja 2025.", [("warning", "18")]),
        ("Zakon vrijedi od 2024-03-12. godine.", [("warning", "18")]),
        ("Odluka EUa i NATOu objavljena je jučer.", [("warning", "19")]),
        ('Ministar je rekao "da".', [("warning", "20")]),
        ("Vijeće je odgovorilo „ne“.", [("warning", "20")]),
        ("Vijeće je odgovorilo „ ne ”.", [("warning", "20")]),
        ("Stopa iznosi 1.9 %.", [("error", "20"), ("warning", "20")]),
        ("Rast iznosi 5%.", [("warning", "20")]),
        ("Paket teži 1.5kg.", [("error", "20")]),
        ("Općina ima 40.000 stanovnika i 40 000 stabala.", [("warning", "20")]),
        ("Grad ima 40000 stanovnika.", [("warning", "20")]),
        ("Izvješče opčine navodi obečanje za sljedeču godinu.", [("warning", "20")]),
        ("Ćlanak navodi toćan raćun i ćinjenice.", [("warning", "20")]),
        ("O rezultatima obavijestiti ćemo vas uskoro.", [("warning", "20")]),
        ("Mi bi željeli znati.", [("warning", "20")]),
        ("Pogledajte sljedeci primjer.", [("warning", "20")]),
        # In italics (often a title), an error becomes a warning.
        ("Ministar *napokon; navodno* čita izvješće.", [("warning", "16"), ("warning", "7"), ("warning", "4")]),
    ],
}
