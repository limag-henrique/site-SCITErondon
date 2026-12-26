# Como repetir os cálculos

Na raiz do projeto, após instalar requirements.txt desta pasta, rode **python -m analysis.reproduce**. O comando lê o CSV reduzido, atualiza results.json, compara os valores p com o ajuste de referência em R e grava A.csv, B.csv e B.svg em research. O relatório JSON preserva os nomes históricos. Para o artigo, use study_1 a study_4. Os demais resultados são exploratórios e não entram no artigo.

Para os recortes de julho, acrescente --workbook e o caminho da planilha privada de 192 colunas. O script confere os 23 indicadores de julho em ordem antes de exportar contagens agregadas em B_geography.csv. Sem a planilha, a rotina conserva o arquivo agregado existente. A chave de harmonização de áreas não é pública.

Confira o dicionário dos campos em public_data_dictionary.md, as regras em cleaning_rules.md, os riscos em disclosure_risk_audit.md e o guia em ../research/README.md. A planilha synthetic_data.xlsx contém 20 exemplos fictícios do formato de coleta e não reproduz os resultados do CSV real.

A rotina em R usa sandwich e clubSandwich. O arquivo cluster_sensitivity.csv preserva os resultados anteriores, inclusive graus de liberdade por modelo. Os ajustes para água de rede e queima de resíduos tiveram avisos de probabilidades próximas a zero ou um segundo a documentação anterior. A revisão Python detectou quase separação em 11 dos 20 modelos. Consulte a coluna interpretation em A.csv antes de usar qualquer estimativa.
