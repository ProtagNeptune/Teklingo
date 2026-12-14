# Lektion 8. Daglig övning och skicklighet

Alla regler.

## Daglig övning (15 minuter)

1. **Läs (5 minuter).** Läs en kort text som är skriven på klarspråk. Listan i [SOURCES.md](../../SOURCES.md) ger fria källor.
2. **Skriv om (5 minuter).** Ta ett stycke ur en krånglig text, som en nyhetsartikel, en officiell rapport eller ett mejl från jobbet. Skriv om stycket på Klar svenska.
3. **Kontrollera (5 minuter).** Använd checklistan nedan. Kör sedan kommandot.

   ```sh
   python3 tools/teklingo_lint.py --lang sv min-text.md
   ```

   Ett fel är alltid ett misstag. En varning visar ett ord att kontrollera, och den är inte alltid ett misstag. En räkning är inte ett omdöme.

4. **En gång i veckan,** skriv om samma stycke på [Simple English](../en/). Jämför de två texterna. De ska säga exakt samma sak, med samma källor och preciseringar.

## Checklistan

- [ ] Varje mening svarar på de frågor som källan tillåter. Vem gjorde vad? När? Hur mycket? Enligt vem?
- [ ] Inget motiv som källan inte anger.
- [ ] Inga rykten utan källa, som ”ska ha”, ”uppges” eller ”påstås”.
- [ ] Varje ”cirka”, ”minst” och ”under 2023” från källan står kvar.
- [ ] Inga verb eller adjektiv som värderar, som ”påstod”, ”erkände”, ”misslyckades”, ”katastrof” eller ”äntligen”.
- [ ] Vardagliga ord. Fackord förklarade en gång.
- [ ] Ett ord för en sak, från början till slut.
- [ ] Etiketter som är valda en gång och används på samma sätt. Etablerade namn. Namn på personer som inte är översatta.
- [ ] Ett faktum per mening. Ingen mening längre än 25 ord, om inte korrektheten kräver det.
- [ ] Inga semikolon, inga tankstreck som skiljetecken och inga förkortningar som `t.ex.`, `dvs.` eller `osv.`
- [ ] Aktiv form, om källan säger vem som gjorde något. Preteritum för händelser med en tidpunkt och presens för det som gäller nu.
- [ ] ”Du” till läsaren. ISO-datum när ett datum måste vara exakt.
- [ ] Etiketter som böjs efter ordet. Svensk stavning och typografi.

## Nivåer

| Nivå | Du kan |
|---|---|
| 1. Nybörjare | Hitta problemen i en text med hjälp av checklistan. |
| 2. Skribent | Skriva om ett stycke utan problem enligt checklistan på 10 minuter. |
| 3. Tänkare | Skriva ett första utkast som klarar checklistan efter en eller två ändringar. |
| 4. Mästare | Skriva om en krånglig officiell text, behålla varje precisering och få samma fakta på Klar svenska och på ett annat språk i kursen. |

Ett bra test för nivå 4 är att ge din text och originalet till en annan person. Du kan också ge dem till en AI-agent med Teknika ([skills/teknika/](../../skills/teknika/)). Be personen eller agenten att räkna upp varje faktum i de två texterna. De två listorna ska vara lika.
