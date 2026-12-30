# Oppitunti 8. Päivittäinen harjoitus ja taito

Kaikki säännöt.

## Päivittäinen harjoitus (15 minuuttia)

1. **Lue (5 minuuttia).** Lue lyhyt teksti, joka on kirjoitettu selkeällä virkakielellä. Voit lukea esimerkiksi [Verohallinnon ohjeen verokortista](https://www.vero.fi/henkiloasiakkaat/verokortti-ja-veroilmoitus/verokortti/).
2. **Kirjoita uudelleen (5 minuuttia).** Valitse yksi kappale mutkikkaasta tekstistä, kuten uutisesta, virallisesta raportista tai työsähköpostista. Kirjoita kappale uudelleen selkeällä suomella.
3. **Tarkista (5 minuuttia).** Käytä alla olevaa tarkistuslistaa. Aja sitten komento:

   ```sh
   python3 skills/teknika/resources/tools/teklingo_lint.py --lang fi oma-teksti.md
   ```

   Virhe on aina virhe. Varoitus näyttää sanan, joka kannattaa tarkistaa, eikä se ole aina virhe. Määrä ei ole arvio tekstistä.

4. **Kerran viikossa** kirjoita sama kappale [Simple English](../en/) -kurssin säännöillä. Vertaa kahta tekstiä. Niiden pitää kertoa täsmälleen sama asia samoin lähtein ja tarkennuksin.

## Tarkistuslista

- [ ] Jokainen virke vastaa niihin kysymyksiin, joihin lähde antaa vastauksen. Kuka teki mitä? Milloin? Kuinka paljon? Kenen mukaan?
- [ ] Ei vaikutinta, jota lähde ei kerro.
- [ ] Ei kuulopuhetta ilman lähdettä, kuten ”kuulemma”, ”väitetään” tai ”ministeri olisi saanut”.
- [ ] Jokainen lähteen ”noin”, ”vähintään” ja ”vuonna 2023” on yhä tekstissä.
- [ ] Ei arvottavia verbejä tai adjektiiveja, kuten ”väitti”, ”tunnusti”, ”epäonnistui”, ”katastrofi” tai ”vihdoin”.
- [ ] Tutut sanat ja verbit. Erikoissanat on selitetty kerran.
- [ ] Yksi sana yhdestä asiasta alusta loppuun.
- [ ] Nimikkeet on valittu kerran ja niitä käytetään samalla tavalla. Vakiintuneet nimet. Henkilöiden nimiä ei ole käännetty.
- [ ] Yksi tosiasia virkkeessä. Ei yli 25 sanan virkkeitä, ellei tarkkuus sitä vaadi.
- [ ] Ei puolipisteitä, ei ajatusviivoja välimerkkeinä eikä lyhenteitä, kuten `esim.`, `mm.` tai `jne.`
- [ ] Aktiivi, jos lähde kertoo tekijän. Tekijä ja työn tilaaja on erotettu. Imperfekti kertoo menneestä tapahtumasta ja preesens siitä, mikä pätee nyt. Perfekti sopii tilanteeseen, joka jatkuu tai vaikuttaa yhä.
- [ ] Lukijaa sinutellaan. ISO-päivämäärät, kun päivämäärän on oltava tarkka.
- [ ] Päätteet kaksoispisteellä: EU:n, 40:stä, 12 %:n. Suomen oikeinkirjoitus ja typografia.

## Tasot

| Taso | Osaat |
|---|---|
| 1. Aloittelija | Löytää tekstin ongelmat tarkistuslistan avulla. |
| 2. Kirjoittaja | Kirjoittaa kappaleen uudelleen 10 minuutissa niin, ettei tarkistuslista löydä ongelmia. |
| 3. Ajattelija | Kirjoittaa ensimmäisen version, joka läpäisee tarkistuslistan yhden tai kahden korjauksen jälkeen. |
| 4. Mestari | Kirjoittaa mutkikkaan virallisen tekstin uudelleen, säilyttää jokaisen tarkennuksen ja saa samat tosiasiat selkeällä suomella ja toisella kurssin kielellä. |

Hyvä testi tasolle 4 on antaa oma tekstisi ja alkuperäinen teksti toiselle ihmiselle. Voit antaa ne myös tekoälyagentille, jolla on Teknika-taito ([skills/teknika/](../../skills/teknika/)). Pyydä ihmistä tai agenttia luettelemaan jokainen tosiasia molemmista teksteistä. Kahden luettelon pitää olla samat.
