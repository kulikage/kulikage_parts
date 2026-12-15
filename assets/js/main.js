'use strict';
(() => {
  const FORM_ENDPOINT = 'https://formspree.io/f/xkobvoba';
  function $(sel, root) { return (root || document).querySelector(sel); }
  function $all(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }
  function setMsg(el, text, kind) {
    if (!el) return;
    el.className = 'form-msg' + (kind ? ' is-' + kind : '');
    el.textContent = text;
  }

  /* ---------- Mobile menu ---------- */
  var toggle = $('.menu-toggle');
  if (toggle) {
    toggle.addEventListener('click', function () {
      var open = toggle.getAttribute('aria-expanded') !== 'true';
      toggle.setAttribute('aria-expanded', String(open));
      $all('.nav, .header-actions').forEach(function (el) { el.classList.toggle('is-open', open); });
    });
  }

  const params = new URLSearchParams(location.search);
  const lang = document.documentElement.lang;
  const car = params.get('car') || '';
  $all('.language').forEach(a => {
    if (a.lang === lang) a.setAttribute('aria-current', 'true');
    const url = new URL(a.href);
    for (const key of ['car','sku','qty','trade']) {
      if (params.has(key)) url.searchParams.set(key, params.get(key));
    }
    a.href = url.href;
  });
  $all('.nav a').forEach(a => a.addEventListener('click', () => {
    if (toggle?.getAttribute('aria-expanded') === 'true') toggle.click();
  }));

  // Search the same localized records that are rendered for non-JS visitors.
  if ($('#finder')) {
    const make = $('#f-make'), model = $('#f-model'), engine = $('#f-engine');
    const kits = $all('[data-kit], [data-upgrade]');
    const vehicles = kits.flatMap(link => JSON.parse(link.dataset.cars).map(full => ({
      full, make: full.split(' ')[0], model: full.slice(full.indexOf(' ')+1),
      engine: link.dataset.engine, link
    })));
    function fill(select, values) {
      select.replaceChildren(...Array.from(new Set(values), value => new Option(value, value)));
    }
    const matches = () => vehicles.filter(v => v.make === make.value && v.model === model.value);
    function engines() { fill(engine, matches().map(v => v.engine)); }
    function models() {
      fill(model, vehicles.filter(v => v.make === make.value).map(v => v.model));
      engines();
    }
    fill(make, vehicles.map(v => v.make));
    models();
    make.onchange = models;
    model.onchange = engines;
    $('#finder').onsubmit = e => {
      e.preventDefault();
      const v = matches().find(v => v.engine === engine.value);
      const target = new URL(v.link.href);
      target.searchParams.set('car', v.full);
      location.assign(target.href);
    };
    $('#oem-form').onsubmit = e => {
      e.preventDefault();
      const key = $('#oem-search').value.toUpperCase().replace(/[\s-]/g, '');
      const hit = key && kits.find(a => [a.dataset.kit || a.dataset.upgrade, ...a.dataset.oem.split(' ')].some(code => code.replace(/-/g, '') === key));
      if (hit) return location.assign(hit.href);
      const help = document.createElement('a');
      help.textContent = $('main').dataset.miss + ' →';
      help.href = 'mailto:sales@kulikage.parts?subject=' + encodeURIComponent('OEM ' + key);
      $('#oem-msg').replaceChildren(help);
    };
  }

  $all('.drawing').forEach(box => {
    const pins = $all('[data-pin]', box);
    const out = $('output', box), sku = out.textContent;
    pins.forEach(pin => {
      const select = () => {
        pins.forEach(other => other.setAttribute('aria-pressed', String(other.dataset.pin === pin.dataset.pin)));
        out.textContent = out.dataset.label + ' ' + pin.dataset.pin + ' · ' + sku;
      };
      pin.addEventListener('click', select);
      pin.addEventListener('focus', select);
      pin.addEventListener('mouseenter', select);
    });
  });

  const buy = $('[data-order-link]');
  const quantity = value => Math.max(1, parseInt(value, 10) || 1);
  if (buy) {
    const target = new URL(buy.href);
    const chosen = $('.chosen');
    const validCar = JSON.parse(chosen.dataset.cars).includes(car);
    if (validCar) {
      chosen.hidden = false;
      chosen.textContent = car;
      target.searchParams.set('car', car);
    }
    function update() {
      const sku = $('#addon')?.checked ? buy.dataset.setSku : buy.dataset.sku;
      const n = quantity($('#qty').value);
      target.searchParams.set('sku', sku);
      target.searchParams.set('qty', n);
      buy.href = target.href;
      const chat = new URL($('[data-chat]').href);
      chat.searchParams.set('text', [sku + ' × ' + n, validCar ? car : '', lang].filter(Boolean).join(' · '));
      $('[data-chat]').href = chat.href;
    }
    $('#qty').oninput = update;
    $('#qty').onchange = () => { $('#qty').value = quantity($('#qty').value); update(); };
    $('#addon')?.addEventListener('change', update);
    update();
  }
  if ($('#order-form')) {
    const sku = params.get('sku');
    const select = $('#o-sku');
    if (params.get('trade') === '1') {
      $('#o-trade').checked = true;
      select.value = 'MIXED';
    }
    if (Array.from(select.options).some(o => o.value === sku)) select.value = sku;
    $('#o-qty').value = quantity(params.get('qty'));
    $('#o-vehicle').value = car;
    $('#order-form').elements._subject.value += ' / ' + lang;
  }
  /* ---------- Forms -> Formspree ---------- */
  $all('form[data-ajax]').forEach(function (form) {
    form.setAttribute('action', FORM_ENDPOINT);
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var msg = $('.form-msg', form);
      var btn = $('button[type="submit"]', form);
      var label = btn ? btn.textContent : '';
      if (btn) { btn.disabled = true; btn.textContent = 'Sending…'; }
      fetch(FORM_ENDPOINT, { method: 'POST', body: new FormData(form), headers: { 'Accept': 'application/json' } })
        .then(function (r) {
          if (r.ok) {
            setMsg(msg, form.getAttribute('data-ok') || 'Thank you — we got it and will reply within 24 hours.', 'ok');
            form.reset();
          } else {
            return r.json().then(function (data) {
              var text = data && data.errors ? data.errors.map(function (x) { return x.message; }).join(', ') : 'Something went wrong. Please email sales@kulikage.parts.';
              setMsg(msg, text, 'error');
            });
          }
        })
        .catch(function () { setMsg(msg, 'No connection. Please try again or email sales@kulikage.parts.', 'error'); })
        .then(function () { if (btn) { btn.disabled = false; btn.textContent = label; } });
    });
  });

  /* ---------- Footer year ---------- */
  $all('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
