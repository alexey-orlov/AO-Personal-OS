// Київгаз «Внести показання» form, READ-ONLY. Paste into the https://cabinet.kyivgaz.ua/indicator
// tab with javascript_tool. It reads the counter data the form's React component holds and runs the
// page's own checks on a value, before anything is typed or sent. It never clicks.
// The checks mirror sendCounterValue in /js/user.js (read 2026-12-01). When any of them hits, the
// page shows the message of the last one that hit and sends nothing.
// Return only these named fields: the extension blocks results that look like query strings or
// carry token-like fields («Cookie/query string data»).
window.__kg = {
  data() {
    const modal = document.getElementById('counterModal');
    if (!modal) return null;
    const start = modal.querySelector('input[type=number]') || modal;
    const key = Object.keys(start).find(k => k.startsWith('__reactInternalInstance') || k.startsWith('__reactFiber'));
    let f = key ? start[key] : null;
    for (let i = 0; f && i < 60; i++, f = f.return) {
      const s = f.stateNode && f.stateNode.state;
      if (s && s.counters) {
        const cs = Array.isArray(s.counters) ? s.counters : Object.values(s.counters);
        return cs.map(c => ({
          serial: c.counter_serial,
          lastvalue: c.lastvalue,                     // «Попередні показання»; can be an estimate
          lastvalue_nopredict: c.lastvalue_nopredict, // newest value that is not an estimate
          lastvalue_fakt: c.lastvalue_fakt,           // fixed by a control reading or an act
          predictvalue: c.predictvalue,               // Київгаз's pending estimate; '' when none
          value_limit: c.value_limit,                 // largest allowed |new − previous|
          gasoff: c.gasoff,
        }));
      }
    }
    return null;
  },
  check(value) {
    const d = (this.data() || [])[0];
    if (!d) return 'no form data';
    const v = parseFloat(value);
    const hits = [];
    if (Math.abs(Math.trunc(v - parseFloat(d.lastvalue))) > parseInt(d.value_limit))
      hits.push('difference above value_limit («перевищують допустимий граничний обсяг»)');
    if (parseInt(v) < parseInt(d.lastvalue_fakt))
      hits.push('below lastvalue_fakt («зафіксовано через контроль або акт»)');
    if (d.predictvalue && parseInt(v) <= parseInt(d.predictvalue))
      hits.push('at or below predictvalue («не передавали більше одного місяця»)');
    return { data: d, value: v, diff: +(v - parseFloat(d.lastvalue)).toFixed(2), hits };
  },
};
