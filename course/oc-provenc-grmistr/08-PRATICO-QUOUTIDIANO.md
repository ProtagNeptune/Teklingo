# Leiçoun 8. Pratico quoutidiano e mestriso

Tóuti li règlo.

## Pratico quoutidiano (15 minuto)

1. **Legi (5 minuto).** Legissès un tèste court escri en prouvençau clar. Poudès legi un article de la [Declaracioun universalo di dre de l’ome](https://www.lexilogos.com/declaration/provencal.htm). Troubas d’àutri fònt dins [SOURCES.md](../../SOURCES.md).
2. **Tourna escriéure (5 minuto).** Prenès un paragrafo d’un tèste coumplèisse (un article de presso, un raport ouficiau, un courrié de travai). Tournas-lou escriéure en Prouvençau Clar.
3. **Verifica (5 minuto).** Emplegas la listo de verificacioun eiçò-souto. Pièi lanças l’óutis de countròle:

   ```sh
   python3 tools/teklingo_lint.py --lang oc-provenc-grmistr moun-teste.md
   ```

   Uno errour es toujour uno fauto. Un avis mostro un mot de verifica: es pas toujour uno fauto. Un comte es pas un jujamen.

4. **Un cop pèr semano,** fasès lou meme paragrafo en Simple English ([course/en/](../en/)). Coumparas li dos versioun. Dèvon douna li mèmi fa, li mèmi precisioun e li mèmi fònt.

## La listo de verificacioun

- [ ] Cado fraso respound: quau, a fa de-que, quand, quant, segound quau?
- [ ] Ges de moutiéu ni d’entencioun que la fònt douno pas.
- [ ] Cado afirmacioun es verificado o atribuido. Ges de coundiciounau de nouvèlo noun prouvado ni de rumour.
- [ ] Cado «aperaqui», «au mens», «en 2023» de la fònt es encaro aqui.
- [ ] Ges de verbe ni d’ajetiéu que jujo («pretèndre», «avoua», «fali», «desastre», «enfin»).
- [ ] De mot courènt. Li mot teini esplica lou proumié cop.
- [ ] Un mot pèr uno causo, dóu coumençamen à la fin.
- [ ] Lis etiqueto chausido un cop e emplegado parié. Li noum establi. Li noum de persouno pas tradu.
- [ ] Un fa pèr fraso. Ges de fraso de mai de 25 mot, levat se l’esatitudo lou demando.
- [ ] Ges de pount-virgulo, ges de tiret coume pountuacioun, ges de «p. ex.», «c.-à-d.» o «etc.».
- [ ] Voues ativo, levat se la fònt noumo pas l’atour. Passat coumpausa o presènt, levat se lou sèns demando un autre tèms.
- [ ] «Vous» pèr lou leitour. Li dato ISO quand uno dato dèu èstre esato.
- [ ] Acòrd dis etiqueto en prouvençau roudanen. Grafìo mistralenco e tipougrafìo couerènto (`«…»`, `’`, virgulo decimalo, espàci insecable).

## Li nivèu

| Nivèu | Poudès |
|---|---|
| 1. Coumençant | Trouba li proublèmo dins un tèste emé la listo de verificacioun. |
| 2. Redatour | Tourna escriéure un paragrafo sènso proublèmo de la listo en 10 minuto. |
| 3. Pensaire | Escriéure un proumié tèste que passo la listo emé uno o dos courreicioun. |
| 4. Mèstre | Tourna escriéure un tèste ouficiau coumplèisse, garda cado precisioun, e avé li mèmi fa en Prouvençau Clar e en Simple English. |

Un bon tèst pèr lou nivèu 4: dounas vosto versioun e l’óuriginau à-n-uno autro persouno. Poudès tambèn li douna à-n-un agènt d’IA emé la coumpetènci Teknika ([skills/teknika/](../../skills/teknika/)). Demandas-ie de lista cado fa dins cado tèste. Li dos listo dèvon èstre pariero.
