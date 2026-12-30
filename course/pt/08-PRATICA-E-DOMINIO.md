# Lição 8: prática diária e domínio

Todas as regras.

## Prática diária (15 minutos)

1. **Leia (5 minutos).** Leia um texto curto escrito em português claro. A [lista de fontes](../../SOURCES.md) inclui textos de leitura gratuita.
2. **Reescreva (5 minutos).** Escolha um parágrafo de um texto complicado, como uma notícia, um relatório oficial ou um correio eletrónico de trabalho. Reescreva-o em Português Claro.
3. **Verifique (5 minutos).** Use a lista abaixo. Depois, execute a ferramenta de verificação.

   ```sh
   python3 skills/teknika/resources/tools/teklingo_lint.py --lang pt o-meu-texto.md
   ```

   Um erro assinala uma regra que o texto quebrou. Um aviso indica uma palavra ou forma a verificar. Reveja o texto para decidir se cada aviso exige uma alteração.

4. **Uma vez por semana,** escreva o mesmo parágrafo em [Simple English](../en/). Compare as duas versões. Ambas devem dizer exatamente o mesmo.

## Lista de verificação

- [ ] Cada frase responde às perguntas: quem fez o quê, quando, quanto e segundo quem?
- [ ] Cada motivo vem de uma fonte identificada.
- [ ] As afirmações vêm de fontes identificadas. As fórmulas de rumor, como «diz-se que», ficam de fora.
- [ ] O texto conserva cada «cerca de», «pelo menos» e «em 2023» da fonte.
- [ ] Os verbos e adjetivos relatam os factos sem os julgar.
- [ ] O texto usa palavras correntes e explica cada termo técnico na primeira vez em que aparece.
- [ ] O texto usa a mesma palavra para a mesma coisa do princípio ao fim.
- [ ] As etiquetas são iguais de um texto para outro. Os países, as organizações e os partidos têm o nome consagrado em Portugal. Os nomes de pessoas ficam na língua de origem.
- [ ] Os verbos tomam o lugar das sequências de nomes de ações.
- [ ] Cada frase apresenta um facto e tem até 25 palavras, salvo se a exatidão exigir uma frase mais longa.
- [ ] O texto dispensa o ponto e vírgula, o travessão como pontuação e abreviaturas como «p. ex.».
- [ ] A voz ativa indica quem agiu quando a fonte o indica. Use o pretérito perfeito simples ou o presente, salvo se o sentido exigir outro tempo. Evite «aprovara» e o conjuntivo quando houver uma alternativa.
- [ ] O texto dirige-se ao leitor na terceira pessoa do singular, sem pronome de sujeito. As datas exatas usam o formato ISO.
- [ ] Cada etiqueta concorda com o nome. A ortografia e a tipografia seguem as regras usadas em Portugal.

## Níveis

| Nível | O que sabe fazer |
|---|---|
| 1. Principiante | Encontrar os problemas de um texto com a lista de verificação. |
| 2. Redator | Reescrever um parágrafo em 10 minutos e cumprir todos os pontos da lista. |
| 3. Pensador | Escrever uma primeira versão que só precisa de uma ou duas correções. |
| 4. Domínio | Reescrever um texto oficial complicado, manter cada precisão e apresentar os mesmos factos em Português Claro e em Simple English. |

Para testar o nível 4, dê a sua versão e o original a outra pessoa. Também pode dá-los a um agente de IA que use [Teknika](../../skills/teknika/). Peça uma lista dos factos de cada texto. As duas listas devem ser iguais.
