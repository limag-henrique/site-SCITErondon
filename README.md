# SCITE • Diagnóstico territorial de Montalvânia

O [artigo em inglês](research/TEA.pdf) e o [protocolo de auditoria](research/D.md) mostram como conferir uma resposta, um indicador e uma despesa municipal. O portal apresenta os resultados em português. A amostra de conveniência descreve as respostas coletadas.

Para consultar o portal localmente, abra index.html. Para servir o site, publique apenas os arquivos selecionados em .github/workflows/static.yml. O protótipo mantém cadastros demonstrativos e mensagens no navegador. Não use dados pessoais.

**Privacidade.** O repositório mantém o CSV individual pseudonimizado por decisão dos autores. O portal distribuído pelo fluxo do Pages exclui esse arquivo. Essa separação não restringe acesso ao histórico ou à cópia no repositório. Veja a [avaliação de risco](analysis/disclosure_risk_audit.md).

## Research package • v1.0.0-sbsi2027

See [the archive guide](research/README.md) for field definitions and the [aggregate supplements](research/Suplemento.zip). Install dependencies with python -m pip install -r analysis/requirements.txt. From the repository root, run the following command to rebuild the Python report and tables A and B.

    python -m analysis.reproduce

Run python -m unittest discover -s tests to check the results. The R sensitivity table is an archived input. To repeat that fit separately, install sandwich and clubSandwich and run Rscript analysis/run_cluster_sensitivity.R analysis/public_analytic_data.csv check.csv. Compare check.csv with analysis/cluster_sensitivity.csv. The source workbook, territorial mapping and original form are outside the public package. The optional --workbook argument is for authorized local checks only.

## Reuse

Cite the authors and the version in CITATION.cff. The revision does not grant new rights over the code or records. Check permissions before redistribution. Do not attempt to identify participants or link individual records to external files. Use the aggregate supplements for teaching and reporting. No public release, tag or permanent DOI is implied by the local version label.
