# Lekcija 8. Svakodnevna vježba i ovladavanje stilom

Sva pravila.

## Svakodnevna vježba (15 minuta)

1. **Čitajte (5 minuta).** Pročitajte jedan kratki tekst napisan na jasnome hrvatskom jeziku. Slobodni izvori nalaze se u datoteci [SOURCES.md](../../SOURCES.md).
2. **Prepišite (5 minuta).** Uzmite jedan složen odlomak iz vijesti, službenoga izvješća ili poslovne poruke. Prepišite ga na Jasan hrvatski.
3. **Provjerite (5 minuta).** Upotrijebite kontrolni popis iz ove lekcije. Zatim pokrenite alat za provjeru:

   ```sh
   python3 skills/teknika/resources/tools/teklingo_lint.py --lang hr moj-tekst.md
   ```

   Pogreška (error) uvijek zahtijeva ispravak. Upozorenje (warning) pokazuje riječ ili obrazac koji trebate provjeriti. Broj nalaza nije konačna ocjena.

4. **Jednom tjedno** prepišite isti odlomak na [Simple English](../en/). Usporedite obje verzije. Moraju iznositi iste činjenice, s istim ogradama i izvorima.

## Kontrolni popis

- [ ] Za svaku tvrdnju provjerite što izvor navodi o tome tko je što učinio, kada i u kojoj mjeri.
- [ ] Svaki navedeni motiv i svaka navedena namjera imaju izvor.
- [ ] Nema neprovjerenih tvrdnji („navodno”, „tobože”, „priča se da”).
- [ ] Svaka ograda iz izvora („otprilike”, „najmanje”, „2023. godine”) sačuvana je.
- [ ] Nema glagola ni pridjeva koji sude („tvrditi” sa sumnjom, „priznati”, „skandal”, „katastrofa”, „napokon”).
- [ ] Rabite svakodnevne riječi. Stručni pojmovi objašnjeni su pri prvoj uporabi.
- [ ] Jedna riječ označava jednu stvar do kraja teksta. Oznake su stalne, nazivi ustaljeni na hrvatskome, a imena osoba neprevedena.
- [ ] Jedna činjenica po rečenici. Nijedna rečenica nema više od 25 riječi, osim kad točnost to zahtijeva.
- [ ] Nema točke sa zarezom, crtice kao rečeničnoga znaka ni kratica `npr.`, `tj.`, `itd.`, `i sl.`.
- [ ] Rečenice su u aktivu, osim kad izvor ne navodi vršitelja. Nema izraza „od strane” uz poznatoga vršitelja.
- [ ] Za završene događaje rabite perfekt glagola koji pokazuje da je radnja završila. Za ono što vrijedi sada rabite prezent.
- [ ] Čitatelju se obraćate malim „vi”. Točni datumi zapisani su u ISO obliku GGGG-MM-DD.
- [ ] Oznake se slažu s imenicama u rodu, broju i padežu. Kad se pokrata sklanja, njezin nastavak odvojite spojnicom (`EU-a`).
- [ ] Tekst slijedi hrvatski pravopis i tipografiju (`„…”`, decimalni zarez, nedjeljivi razmak u tisućicama od pet znamenaka i ispred `%`, točno `č` i `ć`).

## Razine

| Razina | Što znate učiniti |
|---|---|
| 1. Početnik | Pronaći probleme u tekstu uz pomoć kontrolnoga popisa. |
| 2. Pisac | Prepisati odlomak bez problema s kontrolnoga popisa u 10 minuta. |
| 3. Mislilac | Napisati prvu verziju koja prolazi kontrolni popis s jednim ili dva ispravka. |
| 4. Majstor | Prepisati složen službeni tekst, sačuvati svaku ogradu i dobiti iste činjenice na Jasnome hrvatskom i na Simple Englishu. |

Dobar test za razinu 4: dajte svoju verziju i izvornik drugoj osobi. Možete ih dati i agentu umjetne inteligencije s vještinom Teknika ([skills/teknika/](../../skills/teknika/)). Zatražite popis činjenica za svaki tekst. Oba popisa moraju biti ista.
