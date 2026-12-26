window.TERRITORIAL_DATA = {
  cadastros: [
    {localidade:'Área urbana agregada',tipo:'Agregado',servico:'Atenção primária e serviços urbanos',regularidade:'Não individualizada',fonte:'Cadastro demonstrativo'},
    {localidade:'Área distrital agregada',tipo:'Agregado',servico:'Rotas de saúde e educação',regularidade:'Não individualizada',fonte:'Cadastro demonstrativo'},
    {localidade:'Área rural agregada',tipo:'Agregado',servico:'Serviços itinerantes e infraestrutura',regularidade:'Não individualizada',fonte:'Cadastro demonstrativo'}
  ],
  // Janeiro de 2026. Cada par contém a contagem e o denominador do item.
  comparacao: [
    {nome:'Fossa, sem tipo informado',evento:[84,221],porta:[185,333]},
    {nome:'Rede pública de esgoto',evento:[124,221],porta:[139,333]},
    {nome:'Benefício ou aposentadoria',evento:[128,219],porta:[239,330]},
    {nome:'Transferência social sem aposentadoria',evento:[59,219],porta:[126,330]},
    {nome:'Renda de até R$ 1.500',evento:[117,216],porta:[209,321]},
    {nome:'Adulto desempregado em casa',evento:[65,221],porta:[126,330]},
    {nome:'Problema de saúde em casa',evento:[132,219],porta:[219,330]}
  ],
  metodologias: [
    {nome:'Território disponível',def:'O registro tem um código de território usado na análise.',num:'414 registros',den:'557 questionários de janeiro',lim:'O código não informa quantas casas a equipe visitou.'},
    {nome:'Fossa',def:'A pessoa marcou a opção “fossa” ao informar o destino do esgoto.',num:'269 em janeiro e 48 em julho',den:'554 em janeiro e 83 em julho',lim:'Não sabemos se a fossa é séptica ou rudimentar.'},
    {nome:'Outras fontes de notícias',def:'A pessoa marcou “outro” na pergunta sobre notícias locais.',num:'223 em janeiro e 24 em julho',den:'555 em janeiro e 83 em julho',lim:'O arquivo não identifica qual canal a pessoa tinha em mente.'},
    {nome:'Renda familiar',def:'A pessoa indicou a faixa de renda de sua família.',num:'Respostas em cada faixa',den:'78 respostas com renda informada em julho',lim:'São valores declarados pelos participantes.'},
    {nome:'Serviços públicos',def:'A pessoa avaliou o atendimento de cada serviço.',num:'Respostas por categoria',den:'82 ou 83 respostas por serviço em julho',lim:'A opinião dos participantes não mede sozinha a qualidade do serviço.'}
  ],
  // Julho de 2026. Totais agregados do formulário, sem registros individuais.
  renda: [
    ['Abaixo de R$ 1.500',18,78], ['R$ 1.500',35,78], ['Acima de R$ 1.500',25,78]
  ],
  moradia: [
    ['Própria',55,83], ['Alugada',20,83], ['Cedida ou outra',8,83]
  ],
  familia: [
    ['1 pessoa',11,83], ['2 pessoas',21,83], ['3 pessoas',24,83],
    ['4 pessoas',16,83], ['5 ou mais',11,83]
  ],
  esgoto: [['Fossa',48,83], ['Rede pública',33,83]],
  lixo: [['Coleta municipal',70,82], ['Queima',15,82]],
  // Serviço, bom, neutro, ruim, desconhece ou não sabe avaliar.
  servicosAvaliacao: [
    ['Escola pública',62,7,8,5],
    ['Posto de saúde',54,15,11,3],
    ['Assistência social',46,12,7,18],
    ['Coleta de lixo',46,12,23,1],
    ['Farmácia pública',43,16,15,8],
    ['Centro de zoonoses',24,14,29,16]
  ],
  gestao: [
    ['Boa ou muito boa',32,83], ['Razoável ou neutra',36,83], ['Ruim ou péssima',15,83]
  ],
  vulnerabilidade: [
    ['Conhece jovem de até 14 anos que precisa trabalhar',14,82],
    ['Conhece quem recolhe resíduos para vender',28,81],
    ['Há adulto desempregado em casa',27,82],
    ['O bairro ou a comunidade não tem associação de moradores',68,78],
    ['A família não participa de projeto social do governo',71,80],
    ['A casa não tem horta',62,83]
  ],
  lazer: [
    ['Praça',65,82], ['Rio ou lago',64,82], ['Bar ou restaurante',53,82],
    ['Quadra de esporte',48,82], ['Campo de futebol',33,82]
  ],
  melhorias: [
    ['Vereador',28,82], ['Prefeito',27,82], ['Ninguém',19,82], ['Demais respostas',8,82]
  ]
};
