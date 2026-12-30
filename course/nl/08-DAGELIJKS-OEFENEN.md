# Les 8. Dagelijks oefenen en de stijl beheersen

Alle regels.

## Dagelijks oefenen (15 minuten)

1. **Lezen (5 minuten).** Lees een korte tekst in heldere taal. Begin bijvoorbeeld met de pagina over [verkiezingen van Rijksoverheid.nl](https://www.rijksoverheid.nl/themas/overheid-en-democratie/verkiezingen). [SOURCES.md](../../SOURCES.md) geeft meer gratis bronnen.
2. **Herschrijven (5 minuten).** Neem een alinea uit een moeilijke tekst, zoals een nieuwsbericht, een officieel rapport of een e-mail van uw werk. Herschrijf de alinea in Helder Nederlands.
3. **Controleren (5 minuten).** Gebruik de checklist hieronder. Voer daarna dit commando uit:

   ```sh
   python3 skills/teknika/resources/tools/teklingo_lint.py --lang nl mijn-tekst.md
   ```

   Een fout is altijd een fout. Een waarschuwing wijst op een woord dat u moet controleren. Dat woord is niet altijd fout. Een telling is geen oordeel.

4. **Eén keer per week** schrijft u dezelfde alinea in [Simple English](../en/). Vergelijk de twee teksten. Ze moeten precies dezelfde feiten geven, met dezelfde voorbehouden en bronnen.

## De checklist

- [ ] Elke zin beantwoordt de vragen die de bron beantwoordt. Wie heeft wat gedaan? Wanneer? Hoeveel? Volgens wie?
- [ ] Cijfers uit de bron vervangen woorden zoals “veel” en “weinig”.
- [ ] Er staat geen motief in de tekst dat de bron niet noemt.
- [ ] Elke bewering is vastgesteld of heeft een bron die u noemt. Een onzekerheid uit de bron staat er nog.
- [ ] Elk “ongeveer”, “minstens” en “in 2023” van de bron staat er nog.
- [ ] Woorden zoals “beweren”, “ramp” en “eindelijk” voegen geen oordeel van de schrijver toe.
- [ ] De tekst gebruikt gewone woorden. Elke vakterm is één keer uitgelegd.
- [ ] De tekst gebruikt één woord voor één ding, van begin tot eind.
- [ ] Elk label is één keer gekozen en wordt steeds op dezelfde manier gebruikt. Namen zijn de gangbare Nederlandse namen. Namen van personen zijn niet vertaald.
- [ ] Elke zin geeft één feit. Geen zin is langer dan 25 woorden, tenzij de juistheid dat vraagt.
- [ ] Er staat geen puntkomma, geen gedachtestreepje als leesteken en geen afkorting zoals `bijv.` of `enz.` in de tekst.
- [ ] De tekst gebruikt de bedrijvende vorm, tenzij de bron niet zegt wie iets heeft gedaan.
- [ ] Een los feit uit het verleden staat in de voltooid tegenwoordige tijd. Het vervolg staat in de onvoltooid verleden tijd. Wat nu waar is, staat in de tegenwoordige tijd.
- [ ] De tekst spreekt de lezer aan met “u”. Exacte datums staan in het ISO-formaat.
- [ ] Woorden die bij elkaar horen, staan bij elkaar. De tekst volgt de Nederlandse spelling en typografie.

## Niveaus

| Niveau | U kunt |
|---|---|
| 1. Beginner | Met de checklist de problemen in een tekst vinden. |
| 2. Schrijver | In 10 minuten een alinea herschrijven zonder problemen uit de checklist. |
| 3. Denker | Een eerste versie schrijven die met een of twee verbeteringen door de checklist komt. |
| 4. Meester | Een moeilijke officiële tekst herschrijven, elk voorbehoud behouden en dezelfde feiten geven in Helder Nederlands en in een andere taal van de cursus. |

Een goede test voor niveau 4: geef uw versie en het origineel aan iemand anders. U kunt ze ook geven aan een AI-agent met de vaardigheid Teknika ([skills/teknika/](../../skills/teknika/)). Vraag om een lijst van alle feiten in elke tekst. De twee lijsten moeten gelijk zijn.
