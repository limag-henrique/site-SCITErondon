# Risco de divulgação • revisão de 26/12/2026

A base reduzida contém dados pseudonimizados. Remover nomes, contatos, texto livre, datas completas e coordenadas diminui o risco. Quem conhece horários ou a distribuição da equipe ainda pode reconhecer combinações raras. A localização do estudo é pública. O arquivo inclui respostas sensíveis sobre saúde e violência.

## Verificação quantitativa

Agrupamos os 640 registros por combinações de atributos, contando ausências como uma categoria. A última coluna conta pessoas potencialmente distinguíveis em grupos com um a quatro registros. Cada linha inclui as variáveis da linha anterior.

| Campos | Grupos | Registros únicos | Registros em grupos menores que 5 |
|---|---:|---:|---:|
| Campanha, configuração e território | 13 | 0 | 0 |
| Mais entrevistador | 158 | 46 | 258 |
| Mais hora | 329 | 190 | 477 |
| Mais tamanho do domicílio | 506 | 432 | 581 |

Para repetir, use pandas e calcule n = frame.groupby(campos, dropna=False).size(), len(n), (n == 1).sum() e n[n < 5].sum(). Os campos são wave, interface, territory, interviewer, submission_hour e household_size.

Unicidade indica possibilidade de distinção no arquivo. Não mede a probabilidade de identificar uma pessoa e não comprova anonimato. Não tentamos ligar registros a fontes externas. Cinco registros são um limiar de inspeção, sem garantia legal ou estatística.

## Decisão e limites

O CSV permanece no repositório por orientação dos autores. A publicação do site inclui apenas os materiais selecionados, sem o CSV individual. O histórico do Git continua acessível. Os cinco códigos permitem comparar áreas comuns. Os códigos de entrevistador e a hora sustentam o ajuste, mas são desnecessários para a leitura pública. Para divulgação ampla, priorizar os agregados e exemplos sintéticos. Antes de ampliar a distribuição, avaliar acesso controlado à hora e aos identificadores operacionais, autorização de reutilização e retenção com a instituição. Evitar republicar linhas ou cruzamentos sensíveis e nunca tentar identificar participantes.
