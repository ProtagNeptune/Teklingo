[English](/README.en.md) [Français](/README.fr.md) [Español](/README.es.md) [Português](/README.pt.md) [Deutsch](/README.de.md) [Italiano](/README.it.md) [Bosanski](/README.bs.md) [Brezhoneg](/README.br.md) [Català](/README.ca.md) [Čeština](/README.cs.md) [Crnogorski](/README.cnr.md) [Cymraeg](/README.cy.md) [Dansk](/README.da.md) [Davvisámegiella](/README.se.md) [Eesti](/README.et.md) [Euskara](/README.eu.md) [Føroyskt](/README.fo.md) [Frysk](/README.fy.md) [Gaeilge](/README.ga.md) [Gàidhlig](/README.gd.md) [Galego](/README.gl.md) [Hrvatski](/README.hr.md) [Íslenska](/README.is.md) [Latina](/README.la.md) [Latviešu](/README.lv.md) [Lëtzebuergesch](/README.lb.md) [Lietuvių](/README.lt.md) [Magyar](/README.hu.md) [Malti](/README.mt.md) [Nederlands](/README.nl.md) [Norsk bokmål](/README.nb.md) [Norsk nynorsk](/README.nn.md) [Polski](/README.pl.md) [Prouvençau](/README.oc-provenc-grmistr.md) [Provençau](/README.oc-provenc-grclass.md) [Română](/README.ro.md) [Rumantsch](/README.rm.md) [Scots](/README.sco.md) [Shqip](/README.sq.md) [Slovenčina](/README.sk.md) [Slovenščina](/README.sl.md) [Suomi](/README.fi.md) [Svenska](/README.sv.md) [Ελληνικά](/README.el.md) [Български](/README.bg.md) [Македонски](/README.mk.md) [Српски](/README.sr.md) [Українська](/README.uk.md)

# Teklingo

Learn to write clear, factual text in 48 editions across 46 languages. Each course has eight lessons with exercises, answers and a daily checklist.

## Start here

- **For learners.** Choose an edition in the [language index](#languages). Open its README for an introduction in that language, or go straight to the course.
- **For AI agents.** Load [Teknika](skills/teknika/SKILL.md) and follow the rules for the requested edition.

## Install Teknika

Copy the entire [teknika folder](skills/teknika/) into your agent’s skills directory. Keep `legal.md` and the `resources` folder beside `SKILL.md`.
The folder includes the rules for all 48 editions, the legal guidance and the checking tools. It works without a checkout of this repository.
The course stays here. Teknika links to it when you ask for a lesson. The tools use Python 3 and its standard library.

Teknika opens its [legal guide](skills/teknika/legal.md) when a text needs safeguards or you ask for a legal check.
If you used `teknika-addon`, ask Teknika to check the draft for legal risks. You can retire the old skill after upgrading.

## Help review Teklingo

The language editions and legal guidance are open for review. If you read one of these languages fluently, [find its review issue](https://github.com/ProtagNeptune/Teklingo/issues?q=is%3Aissue%20is%3Aopen%20label%3Aneeds-human%20%22Fluent%20review%20wanted%22%20in%3Atitle). Quote a passage, suggest a change and explain why it reads better.

Legal specialists can also review the [legal guide](skills/teknika/legal.md). In the relevant issue, name the jurisdiction and link to an official source for your correction.

See the [contribution guide](CONTRIBUTING.md) to add an edition, test a change or submit a pull request.

## Languages

Teklingo puts **European** before each language name to reflect Europe’s linguistic heritage. Examples include **European English** and **European Greek**. Each edition follows a specific written tradition so that spelling, vocabulary and punctuation stay consistent across the course, rules and linter.

All editions share the same 20 rule numbers. Each entry gives the language, its Teknika style name and its linter code. For example, ask Teknika for **Simple English** or run the linter with `--lang en`.

- **Albanian** · Shqipe e qartë (`sq`)<br>
  European Albanian, based on the communication guide of Albania’s Free Legal Aid Directorate.<br>
  [README](README.sq.md) · [Course](course/sq/) · [Rules](skills/teknika/resources/rules/SHQIPE-E-QARTE.md)

- **Basque** · Euskara Argia (`eu`)<br>
  European Basque (euskara batua), based on the Basque Institute of Public Administration’s advice on clear language.<br>
  [README](README.eu.md) · [Course](course/eu/) · [Rules](skills/teknika/resources/rules/EUSKARA-ARGIA.md)

- **Bosnian** · Jasan bosanski (`bs`)<br>
  European Bosnian (Bosnia and Herzegovina, Latin script), based on Halilović’s *Pravopis bosanskoga jezika*.<br>
  [README](README.bs.md) · [Course](course/bs/) · [Rules](skills/teknika/resources/rules/JASAN-BOSANSKI.md)

- **Breton** · Brezhoneg Sklaer (`br`)<br>
  European Breton in Peurunvan spelling, based on the Gwalarn spelling guide and the Office public de la langue bretonne.<br>
  [README](README.br.md) · [Course](course/br/) · [Rules](skills/teknika/resources/rules/BREZHONEG-SKLAER.md)

- **Bulgarian** · Ясен български (`bg`)<br>
  European Bulgarian in Cyrillic, based on the Ministry of Education’s spelling and punctuation guide (BERON).<br>
  [README](README.bg.md) · [Course](course/bg/) · [Rules](skills/teknika/resources/rules/YASEN-BALGARSKI.md)

- **Catalan** · Català Planer (`ca`)<br>
  European Catalan (IEC standard), based on the Generalitat de Catalunya’s guide to clear communication.<br>
  [README](README.ca.md) · [Course](course/ca/) · [Rules](skills/teknika/resources/rules/CATALA-PLANER.md)

- **Croatian** · Jasan hrvatski (`hr`)<br>
  European Croatian in Latin script, based on a Croatian ministry’s guide to clear communication and the *Hrvatski pravopis*.<br>
  [README](README.hr.md) · [Course](course/hr/) · [Rules](skills/teknika/resources/rules/JASAN-HRVATSKI.md)

- **Czech** · Srozumitelná čeština (`cs`)<br>
  European Czech, based on the Czech government’s content rules for gov.cz.<br>
  [README](README.cs.md) · [Course](course/cs/) · [Rules](skills/teknika/resources/rules/SROZUMITELNA-CESTINA.md)

- **Danish** · Dansk Klarsprog (`da`)<br>
  European Danish, based on the Danish Ombudsman’s handbook of plain language.<br>
  [README](README.da.md) · [Course](course/da/) · [Rules](skills/teknika/resources/rules/DANSK-KLARSPROG.md)

- **Dutch** · Helder Nederlands (`nl`)<br>
  European Dutch, based on the Dutch government’s *Direct Duidelijk* guides.<br>
  [README](README.nl.md) · [Course](course/nl/) · [Rules](skills/teknika/resources/rules/HELDER-NEDERLANDS.md)

- **English** · Simple English (`en`)<br>
  European English, based on ASD-STE100 with British spelling.<br>
  [README](README.en.md) · [Course](course/en/) · [Rules](skills/teknika/resources/rules/SIMPLE-ENGLISH.md)

- **Estonian** · Selge eesti keel (`et`)<br>
  European Estonian, based on the Institute of the Estonian Language’s plain-language checklist.<br>
  [README](README.et.md) · [Course](course/et/) · [Rules](skills/teknika/resources/rules/SELGE-EESTI-KEEL.md)

- **Faroese** · Greitt føroyskt (`fo`)<br>
  European Faroese, based on the Faroese Language Council’s plain-language work and spelling rules.<br>
  [README](README.fo.md) · [Course](course/fo/) · [Rules](skills/teknika/resources/rules/GREITT-FOROYSKT.md)

- **Finnish** · Selkeä suomi (`fi`)<br>
  European Finnish, based on the Institute for the Languages of Finland’s guide to plain official Finnish.<br>
  [README](README.fi.md) · [Course](course/fi/) · [Rules](skills/teknika/resources/rules/SELKEA-SUOMI.md)

- **French** · Français Simple (`fr`)<br>
  European French, based on the GIFAS guide to *français rationalisé*.<br>
  [README](README.fr.md) · [Course](course/fr/) · [Rules](skills/teknika/resources/rules/FRANCAIS-SIMPLE.md)

- **Galician** · Galego Claro (`gl`)<br>
  European Galician (RAG and ILG standards), based on the Xunta de Galicia’s guides to clear writing.<br>
  [README](README.gl.md) · [Course](course/gl/) · [Rules](skills/teknika/resources/rules/GALEGO-CLARO.md)

- **German** · Einfaches Deutsch (`de`)<br>
  European German, based on *Einfache Sprache* as used in Germany.<br>
  [README](README.de.md) · [Course](course/de/) · [Rules](skills/teknika/resources/rules/EINFACHES-DEUTSCH.md)

- **Greek** · Σαφή Ελληνικά (`el`)<br>
  European Greek, based on Standard Modern Greek in monotonic spelling and the European Commission’s guide to clear writing in Greek.<br>
  [README](README.el.md) · [Course](course/el/) · [Rules](skills/teknika/resources/rules/SAFI-ELLINIKA.md)

- **Hungarian** · Közérthető magyar (`hu`)<br>
  European Hungarian, based on the Budapest city handbook and the government’s guide to user-friendly writing.<br>
  [README](README.hu.md) · [Course](course/hu/) · [Rules](skills/teknika/resources/rules/KOZERTHETO-MAGYAR.md)

- **Icelandic** · Skýr íslenska (`is`)<br>
  European Icelandic, based on the language chapter of the government’s handbook on bills and the Árni Magnússon Institute’s advice.<br>
  [README](README.is.md) · [Course](course/is/) · [Rules](skills/teknika/resources/rules/SKYR-ISLENSKA.md)

- **Irish** · Gaeilge Shoiléir (`ga`)<br>
  European Irish (An Caighdeán Oifigiúil), based on the Oireachtas guide to writing plain Irish.<br>
  [README](README.ga.md) · [Course](course/ga/) · [Rules](skills/teknika/resources/rules/GAEILGE-SHOILEIR.md)

- **Italian** · Italiano Chiaro (`it`)<br>
  European Italian, based on Italy’s 2002 directive on plain language in public administration.<br>
  [README](README.it.md) · [Course](course/it/) · [Rules](skills/teknika/resources/rules/ITALIANO-CHIARO.md)

- **Latin** · Latina Plana (`la`)<br>
  European Latin, based on Classical Latin and Quintilian’s advice on clear speech.<br>
  [README](README.la.md) · [Course](course/la/) · [Rules](skills/teknika/resources/rules/LATINA-PLANA.md)

- **Latvian** · Skaidra latviešu valoda (`lv`)<br>
  European Latvian, based on the State Chancellery’s guidelines for writing letters.<br>
  [README](README.lv.md) · [Course](course/lv/) · [Rules](skills/teknika/resources/rules/SKAIDRA-LATVIESU-VALODA.md)

- **Lithuanian** · Aiški lietuvių kalba (`lt`)<br>
  European Lithuanian, based on the European Commission’s guide to clear writing in Lithuanian.<br>
  [README](README.lt.md) · [Course](course/lt/) · [Rules](skills/teknika/resources/rules/AISKI-LIETUVIU-KALBA.md)

- **Luxembourgish** · Kloert Lëtzebuergesch (`lb`)<br>
  European Luxembourgish, based on the official spelling rules and the easy-reading guide of the Centre for the Luxembourgish Language.<br>
  [README](README.lb.md) · [Course](course/lb/) · [Rules](skills/teknika/resources/rules/KLOERT-LETZEBUERGESCH.md)

- **Macedonian** · Јасен македонски (`mk`)<br>
  European Macedonian in Cyrillic, based on the Macedonian Academy’s grammar resources.<br>
  [README](README.mk.md) · [Course](course/mk/) · [Rules](skills/teknika/resources/rules/JASEN-MAKEDONSKI.md)

- **Maltese** · Malti Ċar (`mt`)<br>
  European Maltese, based on the European Commission’s guide to clear writing in Maltese.<br>
  [README](README.mt.md) · [Course](course/mt/) · [Rules](skills/teknika/resources/rules/MALTI-CAR.md)

- **Montenegrin** · Jasan crnogorski (`cnr`)<br>
  European Montenegrin in Latin script, based on the Montenegrin government’s handbook for translation and revision.<br>
  [README](README.cnr.md) · [Course](course/cnr/) · [Rules](skills/teknika/resources/rules/JASAN-CRNOGORSKI.md)

- **Northern Sámi** · Čielga davvisámegiella (`se`)<br>
  European Northern Sámi as written in Norway, Sweden and Finland, based on the Language Council of Norway’s *Čielga giella* advice.<br>
  [README](README.se.md) · [Course](course/se/) · [Rules](skills/teknika/resources/rules/CIELGA-DAVVISAMEGIELLA.md)

- **Norwegian Bokmål** · Klarspråk på bokmål (`nb`)<br>
  European Norwegian (Bokmål), based on the Language Council of Norway’s writing advice.<br>
  [README](README.nb.md) · [Course](course/nb/) · [Rules](skills/teknika/resources/rules/KLARSPRAK-PA-BOKMAL.md)

- **Norwegian Nynorsk** · Klarspråk på nynorsk (`nn`)<br>
  European Norwegian (Nynorsk), based on the Language Council of Norway’s writing advice.<br>
  [README](README.nn.md) · [Course](course/nn/) · [Rules](skills/teknika/resources/rules/KLARSPRAK-PA-NYNORSK.md)

- **Polish** · Prosta polszczyzna (`pl`)<br>
  European Polish, based on the Ministry of Digital Affairs’ plain-language guide.<br>
  [README](README.pl.md) · [Course](course/pl/) · [Rules](skills/teknika/resources/rules/PROSTA-POLSZCZYZNA.md)

- **Portuguese** · Português Claro (`pt`)<br>
  European Portuguese, based on LabX’s guide to plain language.<br>
  [README](README.pt.md) · [Course](course/pt/) · [Rules](skills/teknika/resources/rules/PORTUGUES-CLARO.md)

- **Provençal (classical spelling)** · Provençau Clar (`oc-provenc-grclass`)<br>
  European Provençal Occitan (general Provençal, classical spelling), based on the standards of Lo Congrès permanent de la lenga occitana.<br>
  [README](README.oc-provenc-grclass.md) · [Course](course/oc-provenc-grclass/) · [Rules](skills/teknika/resources/rules/PROVENCAU-CLAR.md)

- **Provençal (Mistralian spelling)** · Prouvençau Clar (`oc-provenc-grmistr`)<br>
  European Provençal Occitan (Rhodanian Provençal, Mistralian spelling), based on Ronjat’s *L’Ourtougràfi prouvençalo* and *Lou Tresor dóu Felibrige*.<br>
  [README](README.oc-provenc-grmistr.md) · [Course](course/oc-provenc-grmistr/) · [Rules](skills/teknika/resources/rules/PROUVENCAU-CLAR.md)

- **Romanian** · Română Clară (`ro`)<br>
  European Romanian, based on the Romanian Academy’s spelling rules and the European Commission’s guide to clear writing in Romanian.<br>
  [README](README.ro.md) · [Course](course/ro/) · [Rules](skills/teknika/resources/rules/ROMANA-CLARA.md)

- **Romansh** · Rumantsch Simpel (`rm`)<br>
  European Romansh (Rumantsch Grischun), based on the Federal Chancellery and the Lia Rumantscha.<br>
  [README](README.rm.md) · [Course](course/rm/) · [Rules](skills/teknika/resources/rules/RUMANTSCH-SIMPEL.md)

- **Scots** · Plain Scots (`sco`)<br>
  European Scots (Modern Scots drawing on Central Scots), based on the Scots Language Centre’s writing guide and the Dictionaries of the Scots Language.<br>
  [README](README.sco.md) · [Course](course/sco/) · [Rules](skills/teknika/resources/rules/PLAIN-SCOTS.md)

- **Scottish Gaelic** · Gàidhlig Shìmplidh (`gd`)<br>
  European Scottish Gaelic, based on the Gaelic Orthographic Conventions.<br>
  [README](README.gd.md) · [Course](course/gd/) · [Rules](skills/teknika/resources/rules/GAIDHLIG-SHIMPLIDH.md)

- **Serbian** · Јасан српски (`sr`)<br>
  European Serbian (Serbia, Cyrillic script) with key examples in Latin script, based on a Serbian guide to public-service communication.<br>
  [README](README.sr.md) · [Course](course/sr/) · [Rules](skills/teknika/resources/rules/JASAN-SRPSKI.md)

- **Slovak** · Zrozumiteľná slovenčina (`sk`)<br>
  European Slovak, based on the European Commission’s guide to clear writing in Slovak.<br>
  [README](README.sk.md) · [Course](course/sk/) · [Rules](skills/teknika/resources/rules/ZROZUMITELNA-SLOVENCINA.md)

- **Slovenian** · Jasna slovenščina (`sl`)<br>
  European Slovenian, based on the Statistical Office of Slovenia’s style guide (*Slogovnik*).<br>
  [README](README.sl.md) · [Course](course/sl/) · [Rules](skills/teknika/resources/rules/JASNA-SLOVENSCINA.md)

- **Spanish** · Español Claro (`es`)<br>
  European Spanish, based on Madrid’s *Comunicación Clara* guide.<br>
  [README](README.es.md) · [Course](course/es/) · [Rules](skills/teknika/resources/rules/ESPANOL-CLARO.md)

- **Swedish** · Klar svenska (`sv`)<br>
  European Swedish, based on the Swedish government agencies’ writing rules.<br>
  [README](README.sv.md) · [Course](course/sv/) · [Rules](skills/teknika/resources/rules/KLAR-SVENSKA.md)

- **Ukrainian** · Проста українська (`uk`)<br>
  European Ukrainian, based on Ukrainian public-sector guidance on *проста мова* and the official orthography.<br>
  [README](README.uk.md) · [Course](course/uk/) · [Rules](skills/teknika/resources/rules/PROSTA-UKRAINSKA.md)

- **Welsh** · Cymraeg Clir (`cy`)<br>
  European Welsh as written in Wales today, based on the Welsh Government’s style guide and Estyn’s guide to writing Welsh.<br>
  [README](README.cy.md) · [Course](course/cy/) · [Rules](skills/teknika/resources/rules/CYMRAEG-CLIR.md)

- **West Frisian** · Dúdlik Frysk (`fy`)<br>
  European West Frisian as taught in Fryslân, based on the Fryske Akademy’s preferred spelling list.<br>
  [README](README.fy.md) · [Course](course/fy/) · [Rules](skills/teknika/resources/rules/DUDLIK-FRYSK.md)

## Repository layout

- [course/](course/): the course, 8 lessons in each language
- [rules/](skills/teknika/resources/rules/): the 20 rules, in each language
- [teknika/](skills/teknika/): Teknika, the skill for AI agents, and its legal guide
- [third_party/](skills/teknika/resources/third_party/): files from two projects under the MIT licence, with their own licences
- [tools/](skills/teknika/resources/tools/): the Teklingo linter, which checks a text, and the checker for Teknika's fact lists
- [LICENSE](LICENSE): the MIT licence of this repository
- `README.<code>.md` introduces each edition in its own language.
- [SOURCES.md](SOURCES.md): free sources, and books to buy or borrow
- [THIRD-PARTY.md](THIRD-PARTY.md): where each third-party file comes from

The rules, tools and third-party files live inside Teknika. The documents in `rules/`, `third_party/` and `tools/teklingo_langs/` are Git symlinks to them. The commands in `tools/` run the same scripts.

## Licence

Teklingo is under the [MIT licence](LICENSE). It reuses files from [AminBlg/SimpleEnglish](https://github.com/AminBlg/SimpleEnglish) and [quantumsheep/simple-french](https://github.com/quantumsheep/simple-french), which are under the MIT licence too. Their copyright notices are kept in [third_party/](skills/teknika/resources/third_party/).

## Books under copyright

Teklingo never holds, downloads or links to a copy of a book under copyright, not even during a build. [SOURCES.md](SOURCES.md) names those books so that you can buy or borrow them.
