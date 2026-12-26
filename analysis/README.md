# Módulo público de auditoria e análise de dados (`analysis`)

Este diretório concentra a infraestrutura de processamento de dados do pacote territorial anonimizado. Seu propósito é garantir a integridade, a reprodutibilidade e a transparência metodológica na geração dos indicadores estatísticos e das tabelas presentes no protótipo web.

## 1. Requisitos do Ambiente

Para executar os scripts de auditoria de dados, você precisa de um ambiente com Python configurado:
- **Versão recomendada:** Python 3.10 ou superior.
- **Dependências Python:** Estão descritas no arquivo `requirements.txt` (`pandas`, `numpy`, `scipy`, `openpyxl` e `reportlab`).
- **Dependências R para a sensibilidade por agrupamentos:** `sandwich` e `clubSandwich`.

### Configurando o ambiente

```bash
# Recomendado: criar um ambiente virtual (opcional)
python -m venv venv
# Ativar o ambiente (Windows)
venv\Scripts\activate
# Instalar as dependências
pip install -r requirements.txt
```

## 2. Conteúdo do Diretório

- `public_analytic_data.csv`: base analítica reduzida e pseudonimizada usada para regenerar os resultados públicos.
- `public_data_dictionary.md`: dicionário das colunas publicadas.
- `disclosure_risk_audit.md`: transformações de desidentificação e risco residual.
- `regenerate_analysis.py`: módulo que regenera `results.json` a partir da base analítica pública.
- `schema_e_dicionario.md`: Documentação descrevendo as variáveis coletadas (dicionário de dados) e o formato do output em JSON (schema).
- `cleaning_rules.md`: Regras de limpeza documentadas (como conversões para booleanos, normalização de texto sem acentos, etc.).
- `generate_synthetic.py` & `synthetic_data.xlsx`: Scripts de geração e a respectiva massa de dados fictícios para permitir testes da pipeline de análise de forma pública.

## 3. Versionamento e origem dos dados

> [!IMPORTANT]
> A base bruta não é publicada por conter informações pessoais, respostas livres e granularidade territorial incompatíveis com a finalidade de revisão. O pipeline público começa em `public_analytic_data.csv`.

Para regenerar os resultados públicos:

```bash
python -c "from pathlib import Path; from regenerate_analysis import regenerate; regenerate(Path('public_analytic_data.csv'), Path('results.json'))"
```

## 4. Testes com Dados Sintéticos

Como a base real é omitida, você pode executar todo o fluxo usando a base sintética que foi formatada para simular o layout real dos dados e cobrir casos extremos (missing values, typos de texto).

Para gerar novamente a base sintética a qualquer momento:
```bash
python generate_synthetic.py
```

## 5. Modelos ajustados para os 20 indicadores prespecificados

Para evitar seleção de desfechos após a inspeção dos contrastes brutos, a análise de sensibilidade ajustada cobre a mesma família de vinte indicadores definida antes da comparação entre interfaces. Para cada indicador binário, o script `run_cluster_sensitivity.R` estima

```text
logit(indicador) ~ interface + território + entrevistador + horário de submissão
```

na subamostra com território, entrevistador e horário observados. A razão de chances corresponde à coleta porta a porta/distrital em relação à coleta em eventos/espaços públicos. A especificação principal usa covariância sanduíche HC1 agrupada pelos 18 códigos de entrevistador e distribuição de referência `t(17)`. A análise para poucos agrupamentos usa CR2 e graus de liberdade de Satterthwaite. Benjamini--Hochberg é aplicado separadamente aos vinte valores de `p` de cada especificação; portanto, cada coluna de `q` representa a família prespecificada completa, e não apenas os maiores contrastes observados.

| Indicador | n | OR [IC 95%], t(17) | p | q (BH, 20) | OR [IC 95%], CR2 | p | q (BH, 20) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Fossa | 411 | 2,38 [0,92; 6,18] | 0,071 | 0,458 | 2,38 [0,90; 6,30] | 0,075 | 0,467 |
| Rede pública de esgoto | 411 | 0,45 [0,17; 1,20] | 0,104 | 0,458 | 0,45 [0,17; 1,21] | 0,106 | 0,467 |
| Algum benefício ou aposentadoria | 408 | 1,87 [1,12; 3,11] | 0,020 | 0,397 | 1,87 [1,12; 3,12] | 0,021 | 0,426 |
| Transferência social | 408 | 1,41 [0,86; 2,32] | 0,162 | 0,464 | 1,41 [0,85; 2,34] | 0,163 | 0,467 |
| Renda até R$ 1.500 | 403 | 1,61 [0,85; 3,03] | 0,134 | 0,458 | 1,61 [0,83; 3,10] | 0,143 | 0,467 |
| Ao menos um adulto desempregado | 410 | 1,46 [0,82; 2,61] | 0,189 | 0,472 | 1,46 [0,80; 2,66] | 0,197 | 0,492 |
| Inscrição no CadÚnico | 399 | 1,12 [0,70; 1,79] | 0,612 | 0,807 | 1,12 [0,69; 1,82] | 0,616 | 0,822 |
| Acesso difícil | 410 | 1,48 [0,66; 3,31] | 0,317 | 0,577 | 1,48 [0,62; 3,52] | 0,336 | 0,581 |
| Problema de saúde | 407 | 1,19 [0,61; 2,35] | 0,588 | 0,807 | 1,19 [0,60; 2,39] | 0,591 | 0,822 |
| Participação comunitária | 377 | 0,87 [0,36; 2,10] | 0,742 | 0,824 | 0,87 [0,33; 2,30] | 0,750 | 0,833 |
| Habilidade manual | 412 | 0,89 [0,51; 1,57] | 0,679 | 0,807 | 0,89 [0,50; 1,60] | 0,683 | 0,831 |
| Algum risco habitacional | 409 | 1,60 [0,73; 3,52] | 0,222 | 0,493 | 1,60 [0,71; 3,60] | 0,227 | 0,505 |
| Violência doméstica | 387 | 1,29 [0,35; 4,75] | 0,686 | 0,807 | 1,29 [0,29; 5,65] | 0,707 | 0,831 |
| Separação de resíduos | 409 | 0,62 [0,32; 1,18] | 0,137 | 0,458 | 0,62 [0,31; 1,22] | 0,149 | 0,467 |
| Hipertensão | 407 | 1,02 [0,46; 2,29] | 0,954 | 0,954 | 1,02 [0,44; 2,36] | 0,954 | 0,954 |
| Reaproveitamento de recicláveis | 399 | 0,96 [0,43; 2,16] | 0,913 | 0,954 | 0,96 [0,42; 2,20] | 0,913 | 0,954 |
| Habilidade artística | 410 | 1,32 [0,68; 2,56] | 0,393 | 0,605 | 1,32 [0,68; 2,56] | 0,386 | 0,594 |
| Água de rede pública | 411 | 0,29 [0,03; 2,61] | 0,250 | 0,500 | 0,29 [0,01; 6,45] | 0,345 | 0,581 |
| Queima de resíduos | 412 | 5,18 [0,83; 32,19] | 0,075 | 0,458 | 5,18 [0,74; 36,02] | 0,082 | 0,467 |
| Diabetes | 407 | 0,74 [0,38; 1,44] | 0,347 | 0,579 | 0,74 [0,37; 1,46] | 0,349 | 0,581 |

Nenhum indicador ficou abaixo de `q = 0,05` em qualquer especificação. O menor valor foi `q = 0,397` com `t(17)` e `q = 0,426` com CR2, ambos para benefício ou aposentadoria. Água de rede pública e queima de resíduos produziram avisos de probabilidades ajustadas próximas de zero ou um e intervalos especialmente amplos, compatíveis com células esparsas depois do ajuste; esses resultados devem ser lidos como imprecisos, não como ausência demonstrada de associação.

Os valores sem arredondamento, os tamanhos amostrais, os graus de liberdade de Satterthwaite e ambas as famílias de valores de `p` e `q` estão em `cluster_sensitivity.csv`. Para regenerá-los:

```bash
Rscript run_cluster_sensitivity.R public_analytic_data.csv cluster_sensitivity.csv
```
