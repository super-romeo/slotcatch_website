// The payment page. The order comes from the server by the key after «#» in the address: #<number>.<key>.<language>.
// No language in an old link — the browser's one.
// The model is docs/модели/модель-payment-page.md of visa_bot_italy.
(() => {
  const byId = (id) => document.getElementById(id);
  const texts = window.PAY_TEXTS;
  const [, number, key, linkLang] = /^#(\d{1,9})\.([A-Za-z0-9_-]{24})(?:\.([a-z]{2}))?$/.exec(location.hash) || [];
  let lang = [linkLang, ...(navigator.languages || []).map((code) => code.slice(0, 2))].find((code) => texts[code]) || 'en';
  let order = { state: 'loading' };

  const money = (sum, currency) => new Intl.NumberFormat(lang, { style: 'currency', currency, maximumFractionDigits: 0 }).format(sum);

  function draw() {
    const words = texts[lang];
    document.documentElement.lang = lang;
    document.title = `${words.title} | SlotCatch`;
    document.querySelectorAll('[data-text]').forEach((node) => { node.textContent = words[node.dataset.text]; });
    document.querySelectorAll('[data-copy]').forEach((button) => { button.textContent = words.copy; });
    byId('note').textContent = words[order.state] || '';
    byId('note').className = ['paid', 'check'].includes(order.state) ? 'honest' : '';
    byId('open').hidden = order.state !== 'open';
    byId('support').hidden = order.state === 'loading';
    if (order.state !== 'open') return;
    byId('order').textContent = `№ ${order.order}`;
    byId('sum').textContent = money(order.sum, order.currency);
    byId('usdt').hidden = !order.usdt;
    if (order.usdt) {
      byId('amount').textContent = `${order.usdt.amount} USDT`;
      byId('address').textContent = order.usdt.address;
    }
  }

  async function load() {
    try {
      const response = await fetch(`${document.body.dataset.api}${number}/${key}`, { cache: 'no-store', credentials: 'omit' });
      const answer = await response.json();
      if (!['open', 'paid', 'check', 'closed', 'unknown'].includes(answer.state)) throw new Error('state');
      order = answer;
    } catch {
      // A drawn order stays on a lost connection: the client may be copying the address right now.
      if (order.state !== 'open') order = { state: 'failed' };
    }
    draw();
  }

  document.querySelectorAll('[data-copy]').forEach((button) => {
    button.addEventListener('click', async () => {
      const value = button.dataset.copy === 'amount' ? order.usdt.amount : order.usdt.address;
      try {
        await navigator.clipboard.writeText(value);
        button.textContent = texts[lang].copied;
        setTimeout(() => { button.textContent = texts[lang].copy; }, 1500);
      } catch {
        getSelection().selectAllChildren(byId(button.dataset.copy));
      }
    });
  });
  Object.entries(texts).forEach(([code, words]) => byId('lang').add(new Option(words.name, code, false, code === lang)));
  byId('lang').addEventListener('change', (event) => { lang = event.target.value; draw(); });
  // Another link opened in the same tab changes only the part after «#».
  addEventListener('hashchange', () => location.reload());

  if (number) {
    draw();
    load();
    setInterval(() => {
      if (!document.hidden && ['open', 'check', 'failed'].includes(order.state)) load();
    }, 30000);
  } else {
    order = { state: 'unknown' };
    draw();
  }
})();
