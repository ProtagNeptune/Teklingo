# Lekcija 8. Vsakodnevna vaja in obvladanje sloga

Vsa pravila.

## Vsakodnevna vaja (15 minut)

1. **Berite (5 minut).** Preberite eno kratko besedilo, napisano v jasni slovenščini. Začnete lahko z [objavo o prodaji v trgovini na drobno](https://www.stat.si/StatWeb/News/Index/13478).
2. **Preoblikujte (5 minut).** Vzemite en odstavek zapletenega besedila (novico, uradno poročilo, službeno sporočilo). Prepišite ga v Jasno slovenščino.
3. **Preverite (5 minut).** Uporabite spodnji kontrolni seznam. Nato zaženite pregledovalnik:

   ```sh
   python3 skills/teknika/resources/tools/teklingo_lint.py --lang sl moje-besedilo.md
   ```

   Napaka (`error`) je vedno napaka. Opozorilo (`warning`) označi besedo ali vzorec, ki ga preverite: ni vedno napaka. Število najdb ni končna sodba.

4. **Enkrat na teden** napišite isti odstavek še v Simple English ([course/en/](../en/)). Primerjajte obe različici. Povedati morata popolnoma enaka dejstva.

## Kontrolni seznam

- [ ] Ali je jasno, kdo je kaj naredil, kdaj in po katerem viru? Kadar vir navaja količino, je ta zapisana s številko.
- [ ] Vsak razlog ali namen je pripisan viru, ki ga navaja.
- [ ] Brez besed »domnevno«, »menda«, »govori se, da« in govoric z »naj bi«.
- [ ] Vsaka omejitev iz vira (»približno«, »vsaj«, »leta 2023«) je ohranjena.
- [ ] Brez glagolov in besed, ki sodijo (»trdi«, »je priznal«, »polom«, »škandal«, »končno«).
- [ ] Vsakdanje besede. Strokovni izrazi in kratice razloženi ob prvi rabi.
- [ ] Ena beseda za en pomen od začetka do konca.
- [ ] Stalne oznake izbrane enkrat in uporabljene dosledno. Ustaljena slovenska imena. Imena oseb niso prevedena.
- [ ] Eno dejstvo v povedi. Nobena poved nima več kot 25 besed, razen če to zahteva točnost.
- [ ] Brez podpičja, brez stavčnega pomišljaja, brez okrajšav `npr.`, `tj.`, `itd.`, `ipd.`, `oz.` in podobnih.
- [ ] Tvornik, kadar vir imenuje vršilca. Dovršni preteklik za zaključen dogodek z datumom. Nedovršni preteklik za trajanje ali ponavljanje. Sedanjik za sedanje stanje.
- [ ] Malo »vi« pri nagovarjanju splošnega bralca. Datumi ISO (LLLL-MM-DD), kadar mora biti datum natančen.
- [ ] Pravilno ujemanje v ednini, dvojini in množini, rodilnik ednine za decimalkami in vezaj pri sklanjanju kratic.
- [ ] Narekovaja `»…«`, decimalna vejica, nedeljivi presledek v tisočicah od petih števk in pred `%` ter merskimi enotami, šumniki `č`, `š`, `ž`.

## Ravni

| Raven | Zmorete |
|---|---|
| 1. Začetnik | S kontrolnim seznamom najdete težave v besedilu. |
| 2. Pisec | V 10 minutah prepišete odstavek brez ene same težave s seznama. |
| 3. Mislec | Napišete prvi osnutek, ki prestane kontrolni seznam z enim ali dvema popravkoma. |
| 4. Mojster | Prepišete zapleteno uradno besedilo, ohranite vse omejitve in zapišete popolnoma enaka dejstva v Jasni slovenščini in Simple English. |

Dober preizkus za četrto raven: dajte svojo različico in izvirnik drugi osebi. Lahko ju daste tudi agentu UI z veščino Teknika ([skills/teknika/](../../skills/teknika/)). Prosite ju, naj izpišeta seznam vseh dejstev iz obeh besedil. Seznama morata biti enaka.
