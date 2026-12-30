# Lekcja 8. Codzienna praktyka i biegłość

Wszystkie zasady.

## Codzienna praktyka (15 minut)

1. **Czytaj (5 minut).** Przeczytaj krótki tekst napisany prostym językiem, na przykład stronę usługi na portalu gov.pl. Bezpłatne źródła znajdziesz w pliku [SOURCES.md](../../SOURCES.md).
2. **Przepisz (5 minut).** Weź jeden akapit z trudnego tekstu: artykułu prasowego, raportu urzędowego albo służbowego e-maila. Przepisz go prostą polszczyzną.
3. **Sprawdź (5 minut).** Użyj listy kontrolnej poniżej. Potem uruchom narzędzie:

   ```sh
   python3 skills/teknika/resources/tools/teklingo_lint.py --lang pl moj-tekst.md
   ```

   Błąd zawsze oznacza pomyłkę. Ostrzeżenie wskazuje słowo lub formę do sprawdzenia. Ostrzeżenie nie zawsze oznacza pomyłkę. Liczba ostrzeżeń to nie wyrok.

4. **Raz w tygodniu** napisz ten sam akapit w [Simple English](../en/) albo w innym języku kursu. Porównaj obie wersje. Muszą podawać te same fakty z tymi samymi zastrzeżeniami i źródłami.

## Lista kontrolna

- [ ] Każde zdanie odpowiada na pytania, na które pozwala odpowiedzieć źródło. Kto? Co zrobił? Kiedy? Ile? Według kogo?
- [ ] Tekst nie podaje motywu, którego nie podaje źródło.
- [ ] Tekst nie zawiera pogłosek, jak „podobno”, „rzekomo” albo „miał otrzymać”.
- [ ] Każde „około”, „co najmniej” i „w 2023 roku” ze źródła zostało w tekście.
- [ ] Tekst używa neutralnych słów. Unika ocen takich jak „skandal” albo „wreszcie”.
- [ ] Słowa są zwykłe. Każdy termin techniczny ma wyjaśnienie przy pierwszym użyciu.
- [ ] Jedna rzecz ma jedną nazwę od początku do końca.
- [ ] Etykiety są wybrane raz i używane tak samo. Nazwy są przyjęte w polszczyźnie. Imiona i nazwiska nie są tłumaczone.
- [ ] Każde zdanie podaje jeden fakt i ma najwyżej 25 słów, chyba że dokładność wymaga więcej.
- [ ] Tekst nie ma średników, myślników jako znaków interpunkcyjnych ani skrótów takich jak `np.`, `tj.` i `itd.`.
- [ ] Zdania są w stronie czynnej, chyba że źródło nie podaje wykonawcy.
- [ ] Przeszłe zdarzenia opisuję w czasie przeszłym. Używam aspektu dokonanego, gdy źródło potwierdza zakończenie działania. To, co jest prawdą teraz, opisuję w czasie teraźniejszym.
- [ ] Do czytelnika piszę na „ty”. Dokładne daty mają format ISO.
- [ ] Etykiety zgadzają się z rzeczownikiem w rodzaju, liczbie i przypadku. Pisownia i typografia są polskie.

## Poziomy

| Poziom | Co potrafisz |
|---|---|
| 1. Start | Znaleźć problemy w tekście z pomocą listy kontrolnej. |
| 2. Pisanie | Przepisać akapit tak, aby lista kontrolna nie wykazała problemów, w 10 minut. |
| 3. Myślenie | Napisać pierwszą wersję, która spełnia listę kontrolną po jednej lub dwóch poprawkach. |
| 4. Biegłość | Przepisać trudny tekst urzędowy, zachować każde zastrzeżenie i podać te same fakty w prostej polszczyźnie i w innym języku kursu. |

Sprawdzian poziomu 4: daj swoją wersję i oryginał innej osobie. Możesz też dać je agentowi AI, który używa umiejętności Teknika ([skills/teknika/](../../skills/teknika/)). Poproś o listę wszystkich faktów w każdym tekście. Obie listy muszą być takie same.
