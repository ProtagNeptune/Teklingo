# 8. lecke: Napi gyakorlás és jártasság

Mind a 20 szabály.

## Napi gyakorlás (15 perc)

1. **Olvasson (5 perc).** Olvasson el egy rövid, közérthetően megírt szöveget, például a [budapesti kézikönyv](https://budapest.hu/api/file/doc/hogyan-irjunk-kozerthetoen-kezikonyv.pdf) egy fejezetét. További ingyenes forrásokat a [SOURCES.md](../../SOURCES.md) sorol fel.
2. **Írja át (5 perc).** Válasszon egy bekezdést egy bonyolult szövegből: egy hírből, egy hivatalos jelentésből vagy egy munkahelyi e-mailből. Írja át a Közérthető magyar szabályai szerint.
3. **Ellenőrizze (5 perc).** Használja az alábbi ellenőrzőlistát. Utána futtassa az ellenőrző programot:

   ```sh
   python3 skills/teknika/resources/tools/teklingo_lint.py --lang hu szovegem.md
   ```

   Javítsa ki a hibákat. A figyelmeztetéseknél ellenőrizze, hogy a szó vagy az alak illik-e a mondatba.

4. **Hetente egyszer** írja meg ugyanazt a bekezdést a [Simple English](../en/) stílusában vagy a tanfolyam egy másik nyelvén. Hasonlítsa össze a két változatot. Ugyanazokat a tényeket kell közölniük, ugyanazokkal a pontosításokkal és forrásokkal.

## Ellenőrzőlista

- [ ] Minden mondat felel arra, amire a forrás alapján felelni lehet: ki, mit tett, mikor, mennyit, ki szerint?
- [ ] Nincs olyan indíték, amelyet a forrás nem közöl.
- [ ] Nincs benne „állítólag”, „értesülések szerint” vagy „úgy hírlik”.
- [ ] Megmaradt minden „körülbelül”, „legalább” és „2023-ban”, amely a forrásban szerepelt.
- [ ] Nincs ítélkező ige vagy szó, mint „állította, hogy”, „beismerte”, „kudarcot vallott”, „botrány” vagy „végre”.
- [ ] Köznapi szavak. A szakszavakat egyszer elmagyarázta.
- [ ] Egy dologra egy szó, az elejétől a végéig.
- [ ] A címkéket egyszer választotta ki, és mindig ugyanúgy használja. Bevett nevek. A személynevek nincsenek lefordítva.
- [ ] Egy tény egy mondatban. Nincs 25 szónál hosszabb mondat, hacsak a pontosság nem kívánja.
- [ ] Nincs pontosvessző, nincs írásjelként használt gondolatjel, és nincs „pl.”, „stb.”, „ill.” vagy „kb.”.
- [ ] Cselekvő igét használt, és megnevezte a cselekvőt, ha a forrás megadja. Múlt időt használt a múltbeli eseményre, jelen időt arra, ami ma igaz.
- [ ] Magázza az olvasót. ISO-dátum, ha pontos dátum kell.
- [ ] Kötőjeles toldalék a számjegy, a betűszó és a jel után. A névelő a kiejtéshez igazodik. Magyar idézőjel, tizedesvessző, tagolt számcsoportok.

## Szintek

| Szint | Ezt tudja |
|---|---|
| 1. Kezdő | A lista segítségével megtalálja a hibákat egy szövegben. |
| 2. Író | 10 perc alatt átír egy bekezdést úgy, hogy a szöveg a lista minden pontjának megfelel. |
| 3. Gondolkodó | Az első változata egy-két javítással megfelel a listának. |
| 4. Mester | Átír egy bonyolult hivatalos szöveget, és minden pontosítást megtart. A Közérthető magyar és a Simple English változata ugyanazokat a tényeket közli. |

Jó próba a 4. szinthez: adja oda a saját változatát és az eredeti szöveget egy másik embernek. Odaadhatja egy AI-ügynöknek is, amely a Teknika készséget használja ([skills/teknika/](../../skills/teknika/)). Kérje meg, hogy sorolja fel mindkét szöveg minden tényét. A két listának egyeznie kell.
