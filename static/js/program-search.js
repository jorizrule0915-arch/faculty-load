/* Program search for Programs & Accounts.
   Type "civil", "CE", "comsci" or even "civl" and matching programs appear: ones already in the system first,
   then suggestions that can be added on the spot. Works offline — the list comes with the page. */
(function () {
  var el = document.getElementById('program-search-data');
  if (!el) return;
  var DATA = JSON.parse(el.textContent);
  var STOP = { bachelor: 1, of: 1, science: 1, in: 1, the: 1, major: 1, and: 1, arts: 1, bs: 1, ab: 1 };

  function norm(s) {
    return (s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9]+/g, ' ').trim();
  }
  function squash(s) { return norm(s).replace(/ /g, ''); }
  function lev(a, b) {  // edit distance, for small typos
    if (Math.abs(a.length - b.length) > 2) return 9;
    var prev = [], cur, i, j;
    for (j = 0; j <= b.length; j++) prev[j] = j;
    for (i = 1; i <= a.length; i++) {
      cur = [i];
      for (j = 1; j <= b.length; j++)
        cur[j] = Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
      prev = cur;
    }
    return prev[b.length];
  }
  function score(item, q) {
    var qn = norm(q), qc = qn.replace(/ /g, '');
    if (!qc) return 1;
    var code = squash(item.code), short = code.replace(/^(bs|ab|b)/, ''), pre = squash(item.prefix);
    if (qc === code || qc === short || qc === pre) return 100;
    if (code.indexOf(qc) === 0 || (qc.length >= 2 && short.indexOf(qc) === 0)) return 80;
    var words = (norm(item.name) + ' ' + norm(item.words) + ' ' + norm(item.college)).split(' ')
      .filter(function (w) { return w && !STOP[w]; });
    var total = 0, terms = qn.split(' ').filter(function (t) { return !STOP[t]; });
    if (!terms.length) return 0;
    for (var k = 0; k < terms.length; k++) {
      var t = terms[k], best = 0;
      for (var m = 0; m < words.length; m++) {
        var w = words[m];
        if (w === t) best = Math.max(best, 30);
        else if (w.indexOf(t) === 0) best = Math.max(best, 22);
        else if (t.length >= 4) {
          var d = Math.min(lev(t, w), lev(t, w.slice(0, t.length)));
          if (d <= (t.length >= 7 ? 2 : 1)) best = Math.max(best, 14);
        }
      }
      if (!best) return 0;
      total += best;
    }
    return total;
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function label(item) { return item.code + ' · ' + item.college + ' — ' + item.name; }

  /* A search box with a dropdown. opts.onPick(item, kind) where kind is 'existing' | 'suggested' | 'manual'. */
  function attach(input, opts) {
    var wrap = document.createElement('div');
    wrap.className = 'combo-wrap';
    input.parentNode.insertBefore(wrap, input);
    wrap.appendChild(input);
    var box = document.createElement('div');
    box.className = 'combo-menu';
    box.hidden = true;
    wrap.appendChild(box);
    input.setAttribute('autocomplete', 'off');
    input.setAttribute('role', 'combobox');
    var items = [], active = -1;

    function rank(list, q) {
      return list.map(function (it) { return { it: it, s: score(it, q) }; })
        .filter(function (x) { return x.s > 0; })
        .sort(function (a, b) { return b.s - a.s || a.it.code.localeCompare(b.it.code); })
        .map(function (x) { return x.it; });
    }
    function render() {
      var q = input.value.trim();
      var ex = rank(DATA.existing, q).slice(0, 8);
      var sg = q ? rank(DATA.suggested, q).slice(0, 8) : [];
      items = [];
      var html = '';
      if (ex.length) {
        html += '<div class="combo-group">Already in the system</div>';
        ex.forEach(function (it) {
          items.push({ it: it, kind: 'existing' });
          html += '<div class="combo-opt" data-i="' + (items.length - 1) + '"><b>' + esc(it.code) + '</b> <span class="faint">' + esc(it.college) +
            '</span><small>' + esc(it.name) + (opts.chairNote && it.has_chair ? ' · already has a chair' : '') + '</small></div>';
        });
      }
      if (sg.length) {
        html += '<div class="combo-group">Not added yet — pick to add it</div>';
        sg.forEach(function (it) {
          items.push({ it: it, kind: 'suggested' });
          html += '<div class="combo-opt" data-i="' + (items.length - 1) + '"><span class="badge badge-blue">New</span> <b>' + esc(it.code) +
            '</b> <span class="faint">' + esc(it.college) + '</span><small>' + esc(it.name) + '</small></div>';
        });
      }
      if (!q) {
        html += '<div class="combo-hint">Type to search every program, e.g. <b>civil</b>, <b>CE</b>, <b>comsci</b>, <b>educ</b>.</div>';
      } else if (!ex.length && !sg.length) {
        items.push({ it: { name: q }, kind: 'manual' });
        html += '<div class="combo-opt" data-i="0">No match for “' + esc(q) + '”.<small>Add it by hand with <b>1 · Add program</b> →</small></div>';
      }
      box.innerHTML = html;
      active = items.length ? 0 : -1;
      highlight();
      box.hidden = false;
    }
    function highlight() {
      Array.prototype.forEach.call(box.querySelectorAll('.combo-opt'), function (o) {
        o.classList.toggle('active', +o.getAttribute('data-i') === active);
      });
      var a = box.querySelector('.combo-opt.active');
      if (a) a.scrollIntoView({ block: 'nearest' });
    }
    function pick(i) {
      var x = items[i];
      if (!x) return;
      box.hidden = true;
      if (x.kind !== 'manual') input.value = label(x.it);
      opts.onPick(x.it, x.kind);
    }
    input.addEventListener('input', function () { opts.onType && opts.onType(); render(); });
    input.addEventListener('focus', function () { input.select(); render(); });
    input.addEventListener('keydown', function (e) {
      if (box.hidden && (e.key === 'ArrowDown' || e.key === 'ArrowUp')) { render(); return; }
      if (e.key === 'ArrowDown') { active = Math.min(active + 1, items.length - 1); highlight(); e.preventDefault(); }
      else if (e.key === 'ArrowUp') { active = Math.max(active - 1, 0); highlight(); e.preventDefault(); }
      else if (e.key === 'Enter') { if (!box.hidden && active >= 0) { pick(active); e.preventDefault(); } }
      else if (e.key === 'Escape') { box.hidden = true; }
    });
    box.addEventListener('mousedown', function (e) {
      var o = e.target.closest('.combo-opt');
      if (o) { e.preventDefault(); pick(+o.getAttribute('data-i')); }
    });
    input.addEventListener('blur', function () { setTimeout(function () { box.hidden = true; }, 120); });
  }

  function findBy(list, key, val) {
    for (var i = 0; i < list.length; i++) if (String(list[i][key]).toUpperCase() === String(val).toUpperCase()) return list[i];
    return null;
  }
  function goManual(text) {
    var name = document.querySelector('[name="p-name"]');
    var card = document.getElementById('add-program');
    if (card) card.scrollIntoView({ behavior: 'smooth', block: 'center' });
    if (name) { name.value = text; name.focus(); }
  }

  // ---- "2 · Create account": Program (chairs)
  var aSearch = document.getElementById('acctProgramSearch');
  if (aSearch) {
    var sel = document.querySelector('[name="a-program"]');
    var np = document.querySelector('[name="a-new_program"]');
    var note = document.getElementById('acctProgramNote');
    function setNote(html) { note.innerHTML = html || ''; note.hidden = !html; }
    attach(aSearch, {
      chairNote: true,
      onType: function () { sel.value = ''; np.value = ''; setNote(''); },
      onPick: function (it, kind) {
        if (kind === 'existing') {
          sel.value = it.id; np.value = '';
          setNote(it.has_chair ? '<b>' + esc(it.code) + '</b> already has a chair. Deactivate that account first, or the system will refuse a second one.' : '');
        } else if (kind === 'suggested') {
          sel.value = ''; np.value = it.code;
          setNote('<span class="badge badge-blue">New</span> <b>' + esc(it.code) + '</b> will be added under <b>' + esc(it.college) +
            '</b> when you click <b>Create account</b>. Sections will be named ' + esc(it.prefix) + '1A, ' + esc(it.prefix) + '1B…');
        } else {
          sel.value = ''; np.value = ''; aSearch.value = ''; goManual(it.name);
        }
      }
    });
    // Show the current choice (prefilled from "Add chair", or kept after a form error).
    var cur = sel.value && findBy(DATA.existing, 'id', sel.value);
    var pend = np.value && findBy(DATA.suggested, 'code', np.value);
    if (cur) aSearch.value = label(cur);
    else if (pend) { aSearch.value = label(pend); setNote('<span class="badge badge-blue">New</span> <b>' + esc(pend.code) + '</b> will be added under <b>' + esc(pend.college) + '</b>.'); }
  }

  // ---- "1 · Add program": find a program and fill the form
  var pSearch = document.getElementById('progSearch');
  if (pSearch) {
    var pNote = document.getElementById('progSearchNote');
    attach(pSearch, {
      onPick: function (it, kind) {
        if (kind === 'existing') {
          pNote.innerHTML = '<b>' + esc(it.code) + '</b> is already added under ' + esc(it.college) + '.'; pNote.hidden = false;
          return;
        }
        pNote.hidden = true;
        if (kind === 'manual') { pSearch.value = ''; goManual(it.name); return; }
        document.querySelector('[name="p-college"]').value = it.college_id;
        document.querySelector('[name="p-code"]').value = it.code;
        document.querySelector('[name="p-name"]').value = it.name;
        document.querySelector('[name="p-section_prefix"]').value = it.prefix;
      }
    });
  }
})();
