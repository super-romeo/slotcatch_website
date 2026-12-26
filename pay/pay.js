// The payment page. The order comes from the server by the key after «#» in the address: #<number>.<key>.<language>.
// No language in an old link — the browser's one.
// Whop may add its own «?payment_id=…» to the end when it sends the client back.
// The model is docs/модели/модель-payment-page.md of visa_bot_italy.
(() => {
  const byId = (id) => document.getElementById(id);
  const texts = window.PAY_TEXTS;
  const [, number, key, linkLang] = /^#(\d{1,9})\.([A-Za-z0-9_-]{24})(?:\.([a-z]{2}))?(?:[?&].*)?$/.exec(location.hash) || [];
  let lang = [linkLang, ...(navigator.languages || []).map((code) => code.slice(0, 2))].find((code) => texts[code]) || 'en';
  let order = { state: 'loading' };

  // Back from Whop: the payment shows here in a minute, and until then the page must not ask to pay again, a refresh
  // included. «Back» of the browser is no payment. A browser without the storage only loses the wait.
  const WAIT = 180000;
  const store = {
    get() { try { return JSON.parse(sessionStorage.getItem('whop')); } catch { return null; } },
    set(value) { try { sessionStorage.setItem('whop', JSON.stringify(value)); } catch { /* no storage */ } },
  };
  let waitTill = 0;
  if (number) {
    const kept = store.get();
    const mine = kept?.number === number;
    const came = performance.getEntriesByType('navigation')[0]?.type === 'navigate';
    const tail = /[?&]payment_id=/.test(location.search + location.hash);
    if (mine && kept.till > Date.now()) waitTill = kept.till;
    else if (came && ((mine && !kept.till) || tail)) waitTill = Date.now() + WAIT;
    store.set(waitTill ? { number, till: waitTill } : null);
  }
  const back = waitTill > 0;
  const stopWaiting = () => { waitTill = 0; store.set(null); draw(); };

  const money = (sum, currency) => new Intl.NumberFormat(lang, { style: 'currency', currency, maximumFractionDigits: 0 }).format(sum);

  function draw() {
    const words = texts[lang];
    document.documentElement.lang = lang;
    document.title = `${words.title} | SlotCatch`;
    document.querySelectorAll('[data-text]').forEach((node) => { node.textContent = words[node.dataset.text]; });
    document.querySelectorAll('[data-copy]').forEach((button) => { button.textContent = words.copy; });
    const waits = order.state === 'open' && Date.now() < waitTill;
    byId('note').textContent = words[waits ? 'wait' : order.state] || '';
    byId('note').className = waits || ['paid', 'check'].includes(order.state) ? 'honest' : '';
    byId('open').hidden = order.state !== 'open' || waits;
    byId('notpaid').hidden = !waits;
    byId('support').hidden = order.state === 'loading';
    if (order.state !== 'open') return;
    byId('order').textContent = `№ ${order.order}`;
    byId('sum').textContent = money(order.sum, order.currency);
    // Only a page of Whop: whatever else came is not a place to type a card number in.
    const card = String(order.card || '').startsWith('https://whop.com/') ? order.card : null;
    byId('card').hidden = !card;
    if (card) byId('cardlink').href = card;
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
  byId('notpaid').addEventListener('click', stopWaiting);
  byId('cardlink').addEventListener('click', () => store.set({ number }));
  Object.entries(texts).forEach(([code, words]) => byId('lang').add(new Option(words.name, code, false, code === lang)));
  byId('lang').addEventListener('change', (event) => { lang = event.target.value; draw(); });
  // Another link opened in the same tab changes only the part after «#».
  addEventListener('hashchange', () => location.reload());

  if (number) {
    draw();
    load();
    if (back) setTimeout(stopWaiting, waitTill - Date.now());
    setInterval(() => {
      if (!document.hidden && ['open', 'check', 'failed'].includes(order.state)) load();
    }, back ? 10000 : 30000);
  } else {
    order = { state: 'unknown' };
    draw();
  }
})();
