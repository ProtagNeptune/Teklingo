# Mësimi 8. Praktika e përditshme dhe zotërimi

Të gjitha rregullat.

## Praktika e përditshme (15 minuta)

1. **Lexoni (5 minuta).** Lexoni si i drejtohet lexuesit [formulari i ankesës](https://www.avokatipopullit.gov.al/sq/complaint/create) i Avokatit të Popullit. Mund të lexoni edhe si të [kërkoni ndihmë juridike parësore](https://ndihmajuridike.gov.al/index.php/ndihma-juridike-paresore/).
2. **Rishkruani (5 minuta).** Zgjidhni një paragraf të ndërlikuar nga një lajm, një raport zyrtar ose një mesazh pune. Rishkruajeni në Shqipe të qartë.
3. **Kontrolloni (5 minuta).** Përdorni listën e kontrollit më poshtë. Pastaj ekzekutoni mjetin e kontrollit:

   ```sh
   python3 skills/teknika/resources/tools/teklingo_lint.py --lang sq teksti-im.md
   ```

   Një gabim është gjithmonë shkelje e rregullit. Një paralajmërim tregon një fjalë ose formë që duhet ta kontrolloni. Një numërim nuk zëvendëson leximin e vëmendshëm.

4. **Një herë në javë,** rishkruani të njëjtin paragraf në [Simple English](../en/). Krahasoni dy versionet. Ato duhet të thonë të njëjtat fakte, me të njëjtat burime dhe saktësime.

## Lista e kontrollit

- [ ] Çdo fjali u përgjigjet pyetjeve që lejon burimi: kush, bëri çfarë, kur, sa, sipas kujt?
- [ ] Nuk ka asnjë motiv ose synim që burimi nuk e jep.
- [ ] Nuk ka “thuhet se”, “flitet se”, “gjoja” apo mënyrë habitore për pohime të pakonfirmuara.
- [ ] Çdo “rreth”, “të paktën” ose “në vitin 2023” nga burimi është ruajtur.
- [ ] Nuk ka folje apo mbiemër që gjykon (“pretendoi”, “pranoi”, “dështoi”, “katastrofë”, “më në fund”).
- [ ] Fjalë të përditshme. Termat teknikë shpjegohen herën e parë.
- [ ] Një fjalë për një gjë, nga fillimi deri në fund.
- [ ] Etiketat zgjidhen një herë dhe përdoren njësoj. Emra të njohur në shqip. Emrat e personave nuk përkthehen.
- [ ] Një fakt për fjali. Asnjë fjali mbi 25 fjalë, përveç kur saktësia e kërkon.
- [ ] Pa pikëpresje, pa viza si shenja pikësimi, pa `p.sh.`, `d.m.th.` ose `etj.`.
- [ ] Forma veprore, përveç kur burimi nuk e emërton vepruesin. E kryera e thjeshtë ose e tashmja, përveç kur kuptimi kërkon kohë tjetër.
- [ ] Drejtim me “ju” për lexuesin. Shkronjë e vogël në mes të fjalisë. Data ISO kur data duhet të jetë e saktë.
- [ ] Etiketat përshtaten me emrat. Trajtat e shkurtra (`t’i`, `t’u`, `ta`), shkurtimet (`BE-ja`), shkronjat `ë` dhe `ç` dhe tipografia ndjekin normën shqipe.

## Nivelet

| Niveli | Çfarë dini të bëni |
|---|---|
| 1. Fillestar | Gjeni problemet në një tekst kur përdorni listën e kontrollit. |
| 2. Shkrues | Rishkruani një paragraf pa asnjë problem të listës brenda 10 minutash. |
| 3. Mendimtar | Shkruani një draft të parë që kalon listën me një ose dy ndreqje. |
| 4. Mjeshtër | Rishkruani një tekst zyrtar të ndërlikuar, ruani çdo saktësim dhe merrni të njëjtat fakte në Shqipe të qartë dhe në Simple English. |

Një provë e mirë për nivelin 4: jepjani versionin tuaj dhe origjinalin një personi tjetër. Mund t’ia jepni edhe një agjenti të IA-së me aftësinë [Teknika](../../skills/teknika/). Kërkoni një listë të fakteve për secilin tekst. Dy listat duhet të përputhen.
