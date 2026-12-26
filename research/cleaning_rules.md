# Regras públicas de limpeza e desidentificação

O pacote público começa após a transformação privada da fonte bruta. As regras observáveis são:

1. registros da onda de janeiro sem qualquer resposta substantiva são excluídos;
2. em janeiro de 2026, as interfaces são classificadas como `evento` ou `porta_a_porta` pela data de envio, de 15 a 17 e de 19 a 22 de janeiro, respectivamente. Não houve envio no dia 18;
3. nomes de entrevistador são normalizados em ambiente privado e convertidos em `E01`–`E18`, sem chave pública;
4. cinco estratos com ao menos dez respostas em cada configuração são convertidos em `T01`–`T05`, sem topônimo público;
5. datas, minutos, segundos, UUIDs, contatos, nomes, coordenadas e texto livre não são exportados;
6. tamanho domiciliar é limitado a seis ou mais;
7. respostas “não sabe/não respondeu” permanecem ausentes quando a definição do indicador exige resposta válida;
8. indicadores de seleção múltipla são binarizados conforme documentado em `public_data_dictionary.md` e no Material Suplementar A.

Os scripts públicos não contêm lista nominal nem rotina capaz de reconstruir a chave entre códigos e pessoas.

Em janeiro, dez registros não tinham conteúdo nas colunas 7 a 179 da exportação de 192 colunas. Entre os 557 válidos, 143 ficaram sem código territorial. A planilha registra 10 campos vazios e 133 com texto sem código retido. As variáveis binárias de múltipla escolha usam as marcações já exportadas como 0 ou 1. O script não recodifica automaticamente os zeros de uma coluna a partir de outra alternativa de resposta.
