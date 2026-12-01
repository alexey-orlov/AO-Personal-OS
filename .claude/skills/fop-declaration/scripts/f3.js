// Page helper for the DPS Electronic Cabinet (cabinet.tax.gov.ua), form F0103309 (ФОП, group 3).
// Paste it once per page load with the javascript tool, then call __f3.<fn>().
// It only reads, focuses and switches the list filter. Values are typed with real keystrokes
// (__f3.focus → computer type → Tab), which the editor's auto-calculation reacts to.
// Nothing here saves, signs, sends or deletes.
window.__f3 = (() => {
  const txt = (e) => ((e && e.innerText) || '').replace(/\s+/g, ' ').trim();
  const norm = (s) => s.replace(/i/g, 'і').toLowerCase(); // the cabinet mixes Latin i and Ukrainian і
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

  // ---- any page ----
  const loggedIn = () => !/\bВхід\b/.test(txt(document.querySelector('header') || document.body).slice(0, 600))
    && /\d{10}/.test(txt(document.body).slice(0, 400));

  // In-app navigation keeps __f3 alive (a full page load drops it): 'Перегляд звітності' (filed),
  // 'Введення звітності' (drafts, create), 'Стан розрахунків з бюджетом' (balances).
  async function go(label) {
    const a = [...document.querySelectorAll('a')].find((x) => x.textContent.trim() === label);
    if (!a) return 'link not found: ' + label;
    a.click();
    await sleep(2500);
    return location.pathname;
  }

  // ---- lists: /vreporting (filed) and /reporting/doc (drafts of the selected period) ----
  const list = () => [...document.querySelectorAll('tr')].map(txt).filter((t) => /F0\d{6}/.test(t));

  async function period(label) { // /reporting/doc: pick «I квартал», «Пiврiччя», «9 мiсяцiв», «Рiк»
    const dd = [...document.querySelectorAll('.p-dropdown, .p-select')]
      .find((d) => /квартал|річчя|місяц|рік|січень/.test(norm(txt(d))));
    if (!dd) return 'period dropdown not found';
    (dd.querySelector('[aria-haspopup], .p-dropdown-trigger, .p-select-dropdown') || dd).click();
    await sleep(500);
    const opt = [...document.querySelectorAll('[role=option]')].find((o) => norm(o.textContent.trim()) === norm(label));
    if (!opt) return 'option not found: ' + label;
    opt.click();
    await sleep(1500);
    return 'period: ' + txt(dd) + ' | rows: ' + JSON.stringify(list());
  }

  // /reporting/doc → «Створити» → form list → creation dialog. Creates nothing: the dialog's own
  // «Створити» button (pressed by the agent, once) is what makes the draft.
  async function createDialog(form = 'F0103309') {
    const btn = [...document.querySelectorAll('button')].find((b) => txt(b) === 'Створити');
    if (!btn) return 'toolbar Створити not found';
    btn.click();
    await sleep(2500);
    const row = [...document.querySelectorAll('tr')].find((r) => txt(r).includes(form));
    if (!row) return 'form not in list: ' + JSON.stringify(list());
    const formRow = txt(row); // period, code, name, «Граничний термін»
    const cell = [...row.querySelectorAll('td')].find((td) => txt(td) === form) || row;
    cell.click();
    await sleep(2500);
    const boxes = [...document.querySelectorAll('p-checkbox')] // fill options, then one per annex row
      .map((b) => (b.querySelector('.p-checkbox-checked') ? '[x] ' : '[ ] ')
        + (txt(b.parentElement) || txt(b.closest('tr'))).slice(0, 60));
    const fields = [...document.querySelectorAll('.p-dropdown, .p-select, input:not([type=checkbox])')]
      .map((e) => txt(e) || e.value).filter(Boolean);
    return { path: location.pathname, formRow, fields, boxes };
  }

  // /tax-account («Стан розрахунків з бюджетом»): payment details of every row, read from the
  // row's card button («Реквізити»). Pass an earlier year to compare accounts (they do change).
  async function requisites(year) {
    if (year) {
      const sel = document.querySelector('p-select, .p-dropdown');
      (sel.querySelector('.p-select-dropdown, .p-dropdown-trigger, [aria-haspopup]') || sel).click();
      await sleep(700);
      const o = [...document.querySelectorAll('[role=option]')].find((x) => x.textContent.trim() === String(year));
      if (!o) return 'year not offered: ' + year;
      o.click();
      await sleep(3500);
    }
    const out = {};
    const rows = [...document.querySelectorAll('tr')].filter((r) => /\b\d{8}\b/.test(r.innerText) && r.querySelector('button'));
    for (const r of rows) {
      const code = (r.innerText.match(/\b\d{8}\b/) || [])[0];
      r.querySelector('button').click();
      await sleep(1800);
      const d = [...document.querySelectorAll('[role=dialog], .p-dialog')].filter((x) => x.getClientRects().length).pop();
      const t = txt(d);
      out[code] = {
        recipient: (t.match(/Назва отримувача (.*?) Код отримувача/) || [])[1],
        edrpou: (t.match(/Код отримувача (\d+)/) || [])[1],
        // grouped by 4, as printed (a bare 29-character IBAN is masked by the tool's output filter)
        iban: ((t.match(/Рахунок отримувача (UA\d{27})/) || [])[1] || '').replace(/(.{4})/g, '$1 ').trim(),
        balance: txt(r).replace(/^.*?(\d[\d ]*,\d\d \d[\d ]*,\d\d \d[\d ]*,\d\d).*$/, '$1'), // «+», «−», пеня
      };
      const c = d && d.querySelector('.p-dialog-header-close, .p-dialog-close-button, button[aria-label=Close]');
      if (c) c.click(); else document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape' }));
      await sleep(800);
    }
    return out;
  }

  // ---- editor: /reporting/doc/<year>/<id> ----
  const inputs = () => [...document.querySelectorAll('input.de2-field-input')];
  const cells = (tr) => (tr ? [...tr.children].map((c) => c.innerText.trim()) : []);
  const inp = (code) => inputs().find((e) => cells(e.closest('tr')).includes(code)); // '9' employees, '06' income at 5%
  const after = (label) => { // first textarea after a label cell: 'Податкова адреса', 'Адреса електронної пошти', 'Номер телефону'
    const lab = [...document.querySelectorAll('td, span, div, p, b')]
      .find((e) => e.childElementCount === 0 && e.textContent.trim().startsWith(label));
    if (!lab) return null;
    return [...document.querySelectorAll('textarea')]
      .find((t) => lab.compareDocumentPosition(t) & Node.DOCUMENT_POSITION_FOLLOWING);
  };
  const focusEl = (e) => {
    if (!e) return 'not found';
    e.scrollIntoView({ block: 'center' });
    e.focus();
    if (e.select) e.select();
    return document.activeElement === e ? 'focused' : 'not focused';
  };
  const CODES = ['9', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14.1', '14.2', '14',
    '15', '16', '17', '18', '20', '21', '23', '24', '25', '26', '27', '28', '29'];
  const num = (v) => v.replace(/\s/g, '');

  function read() { // every filled row, the header texts and the KVED codes
    const rows = {};
    CODES.forEach((c) => { const e = inp(c); if (e && e.value) rows[c] = num(e.value); });
    const t = (l) => (after(l) || {}).value || '';
    return {
      rows,
      address: t('Податкова адреса'), email: t('Адреса електронної пошти'), phone: t('Номер телефону'),
      kved: [...document.querySelectorAll('textarea')].map((x) => x.value).filter((v) => /^\d\d\.\d\d$/.test(v)),
      marks: marks(),
    };
  }

  function marks() { // header ticks: type (Звітна / Звітна нова / Уточнююча) and period
    const out = [];
    document.querySelectorAll('td').forEach((td) => {
      if (td.childElementCount <= 2 && /^[XХ]$/.test(td.innerText.trim())) {
        const tr = td.closest('tr');
        const i = [...tr.children].indexOf(td);
        const next = tr.children[i + 1];
        out.push(txt(next) || txt(tr).slice(0, 40));
      }
    });
    return out;
  }

  return {
    loggedIn, go, list, period, createDialog, requisites, read, marks,
    focus: (code) => focusEl(inp(code)),
    focusText: (label) => focusEl(after(label)),
  };
})();
'__f3 ready';
