/* ============================================
   SCITE — lógica da aplicação
   ============================================ */

const D = window.TERRITORIAL_DATA;
const q = (s) => document.querySelector(s);
const qa = (s) => [...document.querySelectorAll(s)];

// ============ TABS ============
function showSection() {
  const hash = location.hash.slice(1);
  const id = qa('.panel').some(p => p.id === hash) ? hash : 'territorio';
  qa('.panel').forEach(p => p.hidden = p.id !== id);
  qa('.tabs button').forEach(b => {
    const selected = b.dataset.tab === id;
    b.classList.toggle('active', selected);
    b.setAttribute('aria-pressed', selected);
  });
  window.scrollTo(0, 0);
}
qa('.tabs button').forEach(b => {
  b.setAttribute('aria-controls', b.dataset.tab);
  b.onclick = () => location.hash = b.dataset.tab;
});
window.addEventListener('hashchange', showSection);

// ============ ESCAPE HTML ============
function esc(s) {
  return String(s).replace(/[&<>"']/g, (c) =>
    ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c])
  );
}

// ============ CADASTRO ============
function loadCad() {
  return JSON.parse(localStorage.getItem('territorial_cad') || 'null') || D.cadastros;
}
function saveCad(x) {
  localStorage.setItem('territorial_cad', JSON.stringify(x));
}
function renderCad() {
  const rows = loadCad();
  q('#cadastro-body').innerHTML = rows
    .map(
      (r, i) =>
        `<tr><td>${esc(r.localidade)}</td><td>${esc(r.tipo)}</td><td>${esc(r.servico)}</td><td>${esc(r.regularidade)}</td><td>${esc(r.fonte)}</td><td><button data-del="${i}">Excluir</button></td></tr>`
    )
    .join('');
  qa('[data-del]').forEach(
    (b) =>
      (b.onclick = () => {
        const x = loadCad();
        x.splice(+b.dataset.del, 1);
        saveCad(x);
        renderCad();
      })
  );
}
q('#novo-registro').onclick = () => (q('#cadastro-form').hidden = false);
q('#cancelar-registro').onclick = () => (q('#cadastro-form').hidden = true);
q('#cadastro-form').onsubmit = (e) => {
  e.preventDefault();
  const f = new FormData(e.target),
    x = loadCad();
  x.push({
    localidade: f.get('localidade'),
    tipo: f.get('tipo'),
    servico: f.get('servico'),
    regularidade: f.get('regularidade'),
    fonte: 'Cadastro local',
  });
  saveCad(x);
  e.target.reset();
  e.target.hidden = true;
  renderCad();
};

// ============ BARS (Comparação) ============
const percent = new Intl.NumberFormat('pt-BR', {
  style: 'percent', minimumFractionDigits: 1, maximumFractionDigits: 1,
});

function bar(label, [count, total], style) {
  const ratio = count / total;
  return `<div class="bar-row">
    <span>${esc(label)}</span>
    <div class="bar-track" aria-hidden="true"><div class="${style}" style="width:${ratio * 100}%"></div></div>
    <span class="fraction">${count} de ${total}</span>
    <strong>${percent.format(ratio)}</strong>
  </div>`;
}

function comparison(item) {
  return bar('Eventos e espaços públicos', item.evento, 'event') +
    bar('Casas e distritos', item.porta, 'door');
}

function renderBars() {
  q('#fossa').innerHTML = comparison(D.comparacao[0]);
  q('#bars').innerHTML = D.comparacao.map(item =>
    `<article><h3>${esc(item.nome)}</h3>${comparison(item)}</article>`
  ).join('');
}

// ============ FICHAS METODOLÓGICAS ============
function renderMethods() {
  q('#method-cards').innerHTML = D.metodologias
    .map(
      (m) =>
        `<article><h3>${m.nome}</h3><dl><dt>Definição</dt><dd>${m.def}</dd><dt>Contagem</dt><dd>${m.num}</dd><dt>Total</dt><dd>${m.den}</dd><dt>Limitação</dt><dd>${m.lim}</dd></dl></article>`
    )
    .join('');
}

// ============ CONTESTAÇÃO ============
function loadMan() {
  return JSON.parse(localStorage.getItem('territorial_man') || '[]');
}
function renderMan() {
  const x = loadMan();
  q('#manifestacoes').className = x.length ? '' : 'empty';
  q('#manifestacoes').innerHTML = x.length
    ? x
        .map(
          (r) =>
            `<div class="manifestacao"><strong>${esc(r.tipo)} - ${esc(r.localidade)}</strong><br>${esc(r.item)}: ${esc(r.relato)}<br><small>Salva apenas neste navegador</small></div>`
        )
        .join('')
    : 'Nenhuma anotação salva.';
}
q('#contestacao-form').onsubmit = (e) => {
  e.preventDefault();
  const f = new FormData(e.target),
    x = loadMan();
  x.unshift(Object.fromEntries(f));
  localStorage.setItem('territorial_man', JSON.stringify(x));
  e.target.reset();
  renderMan();
};

// ============ EXPORTAR ============
q('#exportar').onclick = () => {
  const txt = ['Diagnóstico territorial de Montalvânia · 2026', q('.warning').textContent,
    ...qa('#territorio article, #territorio aside, #territorio .callout').map(el => el.innerText)
  ].join('\n\n');
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([txt], { type: 'text/plain' }));
  a.download = 'resumo-territorial-2026.txt';
  a.click();
  URL.revokeObjectURL(a.href);
};

// ============ DIAGNÓSTICO SOCIAL — GRÁFICOS ============

function renderDiagnostico() {
  for (const id of ['renda', 'esgoto', 'lixo', 'moradia', 'gestao', 'familia',
    'lazer', 'melhorias', 'vulnerabilidade']) {
    q('#chart-' + id).innerHTML = D[id].map(([label, count, total]) =>
      bar(label, [count, total], 'door')
    ).join('');
  }
  q('#chart-servicos').innerHTML = `<table aria-label="Avaliações por serviço em julho">
    <thead><tr><th>Serviço</th><th>Bom</th><th>Neutro</th><th>Ruim</th><th>Não sabe</th><th>Total</th></tr></thead>
    <tbody>${D.servicosAvaliacao.map(([name, ...counts]) =>
      `<tr><th scope="row">${esc(name)}</th>${counts.map(n => `<td>${n}</td>`).join('')}
      <td>${counts.reduce((sum, n) => sum + n, 0)}</td></tr>`
    ).join('')}</tbody>
  </table>`;
}

renderBars();
renderMethods();
renderDiagnostico();
renderCad();
renderMan();
showSection();

// Service Worker
if ('serviceWorker' in navigator && location.protocol.startsWith('http')) {
  navigator.serviceWorker.register('sw.js');
}
