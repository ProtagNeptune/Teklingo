[English](skills/teknika/resources/README.en.md) [Français](skills/teknika/resources/README.fr.md) [Español](skills/teknika/resources/README.es.md) [Português](skills/teknika/resources/README.pt.md) [Deutsch](skills/teknika/resources/README.de.md) [Italiano](skills/teknika/resources/README.it.md) [Bosanski](skills/teknika/resources/README.bs.md) [Brezhoneg](skills/teknika/resources/README.br.md) [Català](skills/teknika/resources/README.ca.md) [Čeština](skills/teknika/resources/README.cs.md) [Crnogorski](skills/teknika/resources/README.cnr.md) [Cymraeg](skills/teknika/resources/README.cy.md) [Dansk](skills/teknika/resources/README.da.md) [Davvisámegiella](skills/teknika/resources/README.se.md) [Eesti](skills/teknika/resources/README.et.md) [Euskara](skills/teknika/resources/README.eu.md) [Føroyskt](skills/teknika/resources/README.fo.md) [Frysk](skills/teknika/resources/README.fy.md) [Gaeilge](skills/teknika/resources/README.ga.md) [Gàidhlig](skills/teknika/resources/README.gd.md) [Galego](skills/teknika/resources/README.gl.md) [Hrvatski](skills/teknika/resources/README.hr.md) [Íslenska](skills/teknika/resources/README.is.md) [Latina](skills/teknika/resources/README.la.md) [Latviešu](skills/teknika/resources/README.lv.md) [Lëtzebuergesch](skills/teknika/resources/README.lb.md) [Lietuvių](skills/teknika/resources/README.lt.md) [Magyar](skills/teknika/resources/README.hu.md) [Malti](skills/teknika/resources/README.mt.md) [Nederlands](skills/teknika/resources/README.nl.md) [Norsk bokmål](skills/teknika/resources/README.nb.md) [Norsk nynorsk](skills/teknika/resources/README.nn.md) [Polski](skills/teknika/resources/README.pl.md) [Prouvençau](skills/teknika/resources/README.oc-provenc-grmistr.md) [Provençau](skills/teknika/resources/README.oc-provenc-grclass.md) [Română](skills/teknika/resources/README.ro.md) [Rumantsch](skills/teknika/resources/README.rm.md) [Scots](skills/teknika/resources/README.sco.md) [Shqip](skills/teknika/resources/README.sq.md) [Slovenčina](skills/teknika/resources/README.sk.md) [Slovenščina](skills/teknika/resources/README.sl.md) [Suomi](skills/teknika/resources/README.fi.md) [Svenska](skills/teknika/resources/README.sv.md) [Ελληνικά](skills/teknika/resources/README.el.md) [Български](skills/teknika/resources/README.bg.md) [Македонски](skills/teknika/resources/README.mk.md) [Српски](skills/teknika/resources/README.sr.md) [Українська](skills/teknika/resources/README.uk.md)

# Teklingo

Learn to write clear, factual text in 48 editions across 46 languages. Each course has eight lessons with exercises, answers and a daily checklist.

## Start here

- **For learners.** Choose an edition in the [language index](skills/teknika/resources/README.md#languages). Open its README for an introduction in that language, or go straight to the course.
- **For AI agents.** Load [Teknika](skills/teknika/SKILL.md) and follow the rules for the requested edition.

## Install Teknika

Copy the entire [teknika folder](skills/teknika/) into your agent’s skills directory. Keep `legal.md` and the `resources` folder beside `SKILL.md`.
The folder includes all 48 editions, the lessons, the legal guidance and the checking tools.
You can remove the checkout after copying. The tools use Python 3 and its standard library.

Teknika opens its [legal guide](skills/teknika/legal.md) when a text needs safeguards or you ask for a legal check.
If you used `teknika-addon`, ask Teknika to check the draft for legal risks. You can retire the old skill after upgrading.

## Help review Teklingo

The language editions and legal guidance are open for review. If you read one of these languages fluently, [find its review issue](https://github.com/ProtagNeptune/Teklingo/issues?q=is%3Aissue%20is%3Aopen%20label%3Aneeds-human%20%22Fluent%20review%20wanted%22%20in%3Atitle). Quote a passage, suggest a change and explain why it reads better.

Legal specialists can also review the [legal guide](skills/teknika/legal.md). In the relevant issue, name the jurisdiction and link to an official source for your correction.

See the [contribution guide](CONTRIBUTING.md) to add an edition, test a change or submit a pull request.

## Languages

The [language index](skills/teknika/resources/README.md#languages) links to the introduction, rules and course for each edition.

## Repository layout

- [Teknika](skills/teknika/) contains the [instructions](skills/teknika/SKILL.md) and [legal guide](skills/teknika/legal.md).
- [Courses](skills/teknika/resources/course/) and [rules](skills/teknika/resources/rules/) live alongside the [edition guides](skills/teknika/resources/README.md#languages).
- [Tools](skills/teknika/resources/tools/) include the linter and fact checker. The commands in [tools/](tools/) run these same scripts.
- [Sources](skills/teknika/resources/SOURCES.md) and [third-party files](skills/teknika/resources/THIRD-PARTY.md) document the reference material.

The old document paths are relative Git symlinks. If you see a path in place of a document, use the direct links above.

## Licence

Teklingo is under the [MIT licence](LICENSE). It reuses files from [AminBlg/SimpleEnglish](https://github.com/AminBlg/SimpleEnglish) and [quantumsheep/simple-french](https://github.com/quantumsheep/simple-french), which are under the MIT licence too. Their copyright notices are kept in [third_party/](skills/teknika/resources/third_party/).

## Books under copyright

Teklingo never holds, downloads or links to a copy of a book under copyright, not even during a build. [SOURCES.md](skills/teknika/resources/SOURCES.md) names those books so that you can buy or borrow them.
