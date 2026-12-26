# O que as respostas permitem recuperar

Esta reconstrução usa os cabeçalhos da exportação de 192 colunas. Não é uma cópia do formulário original. Janeiro e julho de 2026 têm o mesmo valor no campo de versão. Não é possível verificar a plataforma, o código-fonte, a obrigatoriedade, condições de exibição ou alterações internas somente por esse marcador.

O arquivo E.csv segue a ordem das 20 comparações de janeiro e inclui ao final os três indicadores adicionais. Os números de coluna começam em 1. Sim e não são codificados como 1 e 0. Campos de texto em branco ou com “não sabe” são excluídos das regras textuais. Para opções exportadas em colunas próprias, cada valor numérico positivo equivale a uma marcação. Zeros são preservados e ausências permanecem fora do denominador. Uma pessoa pode ter selecionado mais de uma alternativa.

## Notícias • colunas 150 a 162

COMO VOCÊ FICA SABENDO DAS NOTÍCIAS DA SUA CIDADE/COMUNIDADE?

JORNAL IMPRESSO, BOLETIM DISTRIBUÍDO NA COMUNIDADE, TELEVISÃO, RÁDIO LOCAL, CARRO DE SOM, BOCA A BOCA, DIVULGAÇÃO NA IGREJA, DIVULGAÇÃO PELA ESCOLA, DIVULGAÇÃO PELA ASSOCIAÇÃO DE MORADORES, OUTRO, NENHUM, NÃO SABE/NÃO RESPONDEU.

| Verificação | Evidência | Limite |
|---|---|---|
| Alternativa original | OUTRO, coluna 160 | Não há opção exclusiva de rede social. |
| Campo analítico | news_other, seleção binária | Não permite recuperar o canal específico. |
| Seleções combinadas | 112 de 223 em janeiro e 8 de 24 em julho marcaram outra opção além de OUTRO | A marcação não indica fonte exclusiva. |
| Complemento | Não foi localizada coluna específica para detalhar OUTRO nas duas exportações | A existência de um campo no formulário original permanece indeterminada. |

## Esgotamento • colunas 69 a 75

REDE DE ESGOTO DA RESIDÊNCIA

TEM REDE PÚBLICA DE ESGOTO, ESGOTO A CEU ABERTO, FOSSA, REDE NÃO OFICIAL (canalizada para rio, lago, outro), OUTRO, NÃO SABE/NÃO RESPONDEU.

A coluna 72 preserva a seleção FOSSA. O CSV a chama de septic. A e B usam fossa_reported. É possível contar quem selecionou a alternativa. A estrutura não permite distinguir fossa séptica de rudimentar. Um formulário futuro pode diferenciar os tipos e permitir que a pessoa informe que não sabe.

## Regra para uso posterior

Conferir E.csv contra o formulário antes de ampliar o significado de qualquer indicador. Na ausência dessa fonte, preservar a pergunta exportada e o limite da interpretação.
