# Lektion 8. Daglig øvelse og mestring

Alle regler.

## Daglig øvelse (15 minutter)

1. **Læs (5 minutter).** Læs en kort tekst på klart dansk, for eksempel en vejledning på [borger.dk](https://www.borger.dk/).
2. **Skriv om (5 minutter).** Tag et afsnit fra en svær tekst, for eksempel en nyhed, en officiel rapport eller en mail fra arbejdet. Skriv det om på Dansk Klarsprog.
3. **Tjek (5 minutter).** Brug tjeklisten nedenfor. Kør derefter kommandoen:

   ```sh
   python3 skills/teknika/resources/tools/teklingo_lint.py --lang da min-tekst.md
   ```

   En linje med `error` er altid en fejl. En linje med `warning` viser et ord eller et mønster, som du skal tjekke. Det er ikke altid en fejl. Et antal er ikke en dom.

4. **En gang om ugen** skriver du det samme afsnit på [Simple English](../en/). Sammenlign de to udgaver. De skal give præcis de samme fakta.

## Tjekliste

- [ ] Teksten svarer på, hvem der gjorde hvad, hvornår og hvor meget, når det er relevant. Kilden står ved hvert tal og hvert udsagn, der kræver belæg.
- [ ] Intet motiv, som kilden ikke giver.
- [ ] Intet rygte uden en navngiven kilde.
- [ ] Hver præcisering fra kilden står der stadig, for eksempel ”cirka”, ”mindst” og ”i 2023”.
- [ ] Ingen verber eller tillægsord, der dømmer.
- [ ] Hverdagsord. Fagord forklaret én gang.
- [ ] Ét ord for én ting fra start til slut.
- [ ] Betegnelser valgt én gang og brugt på samme måde. Etablerede navne. Navne på personer ikke oversat.
- [ ] Én oplysning pr. sætning. Ingen sætning over 25 ord, medmindre præcisionen kræver det.
- [ ] Ingen semikolon, ingen tankestreger som tegnsætning og ingen forkortelser som `f.eks.` og `osv.`.
- [ ] Aktiv form, medmindre kilden ikke nævner den handlende. Datid om en hændelse med et tidspunkt. Nutid om det, der gælder nu.
- [ ] ”Du” til læseren. ISO-datoer, når en dato skal være præcis.
- [ ] Sammensatte ord i ét ord, med bindestreg ved forkortelser og tal. Dansk retskrivning og typografi.

## Niveauer

| Niveau | Du kan |
|---|---|
| 1. Begynder | Finde problemerne i en tekst, når du bruger tjeklisten. |
| 2. Skribent | Skrive et afsnit om på 10 minutter uden problemer fra tjeklisten. |
| 3. Tænker | Skrive et første udkast, der består tjeklisten efter en eller to rettelser. |
| 4. Mester | Skrive en svær officiel tekst om, beholde hver præcisering og give de samme fakta på Dansk Klarsprog og Simple English. |

En god prøve på niveau 4: Giv din udgave og originalen til en anden person. Du kan også give dem til en AI-agent med Teknika ([skills/teknika/](../../skills/teknika/)). Bed om en liste over alle fakta i hver tekst. De to lister skal være ens.
