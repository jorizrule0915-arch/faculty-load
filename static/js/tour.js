/* Guided tour: a spotlight + popover that walks through the app. No dependencies.
 *
 * <body data-page="url_name" data-role="chair|dean|admin" data-user="Name" data-program="BSIT"
 *       data-tour-auto="1" data-tour-done-url="/tutorial/done/">
 * Targets are CSS selectors ("a, b" = first visible match) or "card:Heading" = the card whose <h2> starts with Heading.
 */
(function () {
  'use strict';
  var body = document.body;
  var role = body.dataset.role || 'chair';
  var page = body.dataset.page || '';
  var who = body.dataset.user || '';
  var prog = body.dataset.program || 'your program';

  function nav(name) { return '.nav a[data-nav="' + name + '"]'; }

  // ------------------------------------------------------------------ full walkthroughs (by role)

  var CHAIR = [
    { title: 'Welcome' + (who ? ', ' + who.split(' ')[0] : '') + '!',
      text: 'This system builds the three official forms: <b>Faculty Load</b>, <b>Class Program</b> and <b>Room Utilization</b>. They all come from one schedule, so they always agree.<br><br>This short tour shows the <b>6 steps</b> in order. It takes about a minute.' },
    { sel: '[data-tour="term"]', title: 'Term',
      text: 'Everything you see belongs to this term. Switch terms here, or add a new one with <b>+ Term</b>.' },
    { sel: nav('dashboard'), title: 'Dashboard',
      text: 'Your program at a glance: classes, how many have an instructor, how many are scheduled, conflicts, and each instructor’s load.' },
    { sel: nav('course_list'), title: 'Step 1 · Curriculum',
      text: 'List the ' + prog + ' courses once: code, units and lab hours. The fastest way is <b>Upload from Excel</b>. Download the template, fill it in and upload it.' },
    { sel: nav('faculty_list'), title: 'Step 2 · Faculty',
      text: 'Add your instructors (Excel upload works here too). Open an instructor to set their <b>teaching load</b> and any <b>unavailable times</b>, such as meetings or other duties.' },
    { sel: nav('section_list'), title: 'Step 3 · Sections',
      text: 'Add this term\'s sections, such as Year 1 section A. Each section gets its classes from the curriculum <b>automatically</b>.' },
    { sel: nav('room_list'), title: 'Rooms',
      text: 'Rooms are <b>shared by all programs</b>. Your own college\'s building is used first, and free rooms in other buildings can still be used.' },
    { sel: nav('loading'), title: 'Step 4 · Faculty Loading',
      text: 'Pick who teaches each class and whether it is <b>Regular</b>, <b>Extra</b> (after 5 PM) or <b>Service</b> load. Is the same subject taught to two sections together? Use <b>⋯ → Combine</b> so it counts as one load.' },
    { sel: nav('schedule'), title: 'Step 5 · Class Program',
      text: 'Press <b>Auto-schedule</b> and the system places every class: day, time and room, with no double-booking. Then fine-tune by <b>dragging</b> blocks. Green means free, amber means a rule warning, red means a conflict.' },
    { sel: nav('issues'), title: 'Issues',
      text: 'Lists anything still blocking a clean schedule: conflicts, classes without an instructor, and classes not yet placed.' },
    { sel: nav('exports'), title: 'Step 6 · Print & Export',
      text: 'Download the forms in <b>Excel or PDF</b>, in the official layout. When everything is right, press <b>Finalize</b> on the Dashboard so the Dean sees the final version.' },
    { sel: '#themeToggle', title: 'Light / dark mode', text: 'Switch between light and dark themes.' },
    { sel: '[data-tour="tutorial"]', title: 'Need help later?',
      text: 'Click <b>Tutorial</b> any time. It can replay this tour or explain the page you are on.' }
  ];

  var DEAN = [
    { title: 'Welcome' + (who ? ', ' + who.split(' ')[0] : '') + '!',
      text: 'You have <b>view-only</b> access to the programs of your college. Program Chairs build the schedules, and you can review them and download the official forms at any time.' },
    { sel: '[data-tour="term"]', title: 'Term & program',
      text: 'Pick the term and the <b>program</b> you want to look at.' },
    { sel: nav('dashboard'), title: 'Dashboard',
      text: 'Your college’s programs, each with its chair and whether its schedule is <b>Draft</b> or <b>Final</b>. Click a program for its curriculum, sections and faculty.' },
    { sel: '.program-tiles', optional: true, title: 'Programs', text: 'Click a program to open its details.' },
    { sel: nav('faculty_list'), title: 'Faculty loads',
      text: 'See each instructor\'s subjects, hours and overload: their Faculty Load form.' },
    { sel: nav('section_list'), title: 'Class programs', text: 'Open a section to see its weekly Class Program.' },
    { sel: nav('room_list'), title: 'Room utilization', text: 'See how each room is used across all programs.' },
    { sel: nav('schedule'), title: 'Timetables',
      text: 'Browse the weekly timetable by <b>section</b>, <b>instructor</b> or <b>room</b>.' },
    { sel: nav('exports'), title: 'Print & Export', text: 'Download any of the three forms in Excel or PDF.' },
    { sel: '[data-tour="tutorial"]', title: 'Need help later?', text: 'Click <b>Tutorial</b> any time to replay this tour.' }
  ];

  var ADMIN = [CHAIR[0],
    { sel: '[data-tour="colleges"]', optional: true, title: 'All colleges',
      text: 'Every college as a tile. Click one to see its programs, then a program to see its curriculum, sections and faculty.' },
    { sel: nav('manage'), title: 'Programs & Accounts',
      text: 'Add a program for <b>any college</b> (COE, CCIS, CTE, CBT, CAS…). Then create its <b>Program Chair</b> account and the college <b>Dean</b> account. Each new user sees this tour on first sign-in.' }
  ].concat(CHAIR.slice(1));

  // ------------------------------------------------------------------ "explain this page"

  var PAGES = {
    dashboard: [
      { sel: '[data-tour="colleges"]', optional: true, title: 'Colleges', text: 'Click a college to see its programs.' },
      { sel: '.grid-4', optional: true, title: 'At a glance', text: 'Classes, how many have an instructor, how many are scheduled, and conflicts. Click a box to go there.' },
      { sel: 'card:Faculty load', optional: true, title: 'Faculty load', text: 'Each bar is an instructor’s regular hours compared with their teaching load. A red bar means overloaded.' },
      { sel: '[data-tour="finalize"]', optional: true, title: 'Finalize', text: 'Locks the schedule when it is done, so the Dean sees it as final. You can reopen it later.' }
    ],
    college_detail: [
      { sel: '.page-head .tabs', optional: true, title: 'Switch college', text: 'Jump to another college.' },
      { sel: '.program-tiles', optional: true, title: 'Programs', text: 'Each card is one program, with its courses, sections, faculty and schedule progress. Click a card to see its details.' }
    ],
    program_detail: [
      { sel: 'card:About', title: 'About', text: 'The program\'s college, chair, dean and the rooms it is in charge of.' },
      { sel: 'card:This term', title: 'This term', text: 'How many classes have an instructor, how many are scheduled, and any conflicts.' },
      { sel: '[data-tab="curriculum"]', title: 'Curriculum, sections, faculty', text: 'Switch tabs to see all courses by year and semester, this term\'s sections, and each instructor\'s load.' },
      { sel: '.page-head .actions .btn-primary', optional: true, title: 'Open this program', text: 'Opens this program in your workspace so you can work on it.' }
    ],
    course_list: [
      { sel: '.split > .card', title: 'Course list', text: 'Every course of the program. Use the Year and Semester filters at the top.' },
      { sel: '[data-tour="upload"]', optional: true, title: 'Upload from Excel', text: '1. Download the template. 2. Fill one row per course. 3. Upload it. Uploading again updates matching course codes.' },
      { sel: 'card:Add one', optional: true, title: 'Add one course', text: 'Leave the hours blank: 1 lecture unit = 1 hour and 1 lab unit = 3 hours. Set <b>Lab groups</b> to 2 to split a section\'s lab into two groups.' }
    ],
    faculty_list: [
      { sel: '.split > .card', title: 'Instructors', text: 'The bar compares an instructor\'s regular hours with their teaching load. Click <b>Faculty load</b> to see their form.' },
      { sel: '[data-tour="upload"]', optional: true, title: 'Upload from Excel', text: 'Add every instructor at once from the template.' },
      { sel: 'card:Add one', optional: true, title: 'Add one instructor', text: 'Write the full name exactly as it should print on the forms.' }
    ],
    faculty_load: [
      { sel: 'card:Subjects taught', title: 'Subjects taught', text: 'The table on the Faculty Load form. <b>Suggest categories</b> marks classes as Regular up to the teaching load and Extra after that.' },
      { sel: 'card:Weekly schedule', optional: true, title: 'Weekly schedule', text: 'The timetable printed on the form.' },
      { sel: 'card:Load hours', optional: true, title: 'Load hours', text: 'Teaching load, designation, consultation and other hours printed at the top of the form.' },
      { sel: 'card:Unavailable times', optional: true, title: 'Unavailable times', text: 'Times this instructor cannot teach. Auto-schedule will avoid them.' }
    ],
    section_list: [
      { sel: '.split > .card', title: 'Sections', text: 'Each row shows how many classes have an instructor and how many are scheduled. Click a section to see its Class Program.' },
      { sel: 'card:Add section', optional: true, title: 'Add section', text: 'Choose the year level and letter. Its classes are created from the curriculum for this semester.' }
    ],
    class_program: [
      { sel: '.tt-wrap', title: 'Class Program', text: 'The section\'s weekly timetable, exactly as printed on the form.' }
    ],
    loading: [
      { sel: '#loadForm', title: 'Assign instructors', text: 'Choose an instructor for each class. Instructors from other programs are listed under <b>Other programs</b>.' },
      { sel: '#loadForm select[name^="category_"]', optional: true, title: 'Load category', text: '<b>Regular</b> is scheduled within 8 AM–5 PM. <b>Extra</b> and <b>Service</b> loads go after 5 PM.' },
      { sel: '#loadForm .disclosure', optional: true, title: 'More actions', text: 'Combine two sections into one class, change hours, or remove a class.' },
      { sel: '#loadForm .card-head .btn-primary', optional: true, title: 'Save', text: 'Nothing changes until you press <b>Save assignments</b>.' }
    ],
    schedule: [
      { sel: 'form[action*="/schedule/auto/"]', optional: true, title: 'Auto-schedule', text: 'Places every unlocked class with no conflicts in about 25 seconds. Locked blocks stay where they are.' },
      { sel: '.tabs', title: 'View by', text: 'Look at the timetable by section, instructor or room.' },
      { sel: '.tt-wrap', title: 'Timetable', text: 'Drag a block to move it. While dragging, <b>green</b> = free, <b>amber</b> = rule warning, <b>red</b> = conflict. Click a block to edit it, or an empty slot to add one. Striped blocks belong to other programs.' },
      { sel: 'card:Needs scheduling', title: 'Needs scheduling', text: 'Classes still missing hours. Drag one onto the timetable to place it.' }
    ],
    issues: [
      { sel: '.grid-3', title: 'Issues', text: 'Fix everything here before finalizing: conflicts, classes without an instructor, and classes not fully scheduled.' },
      { sel: '.fix', optional: true, title: 'Suggested fixes', text: 'Under each issue the system suggests where to move or place a class, or who could teach it. Each one is already checked to be free. Press <b>Move here</b>, <b>Place here</b>, <b>Assign</b> or <b>Combine</b> to apply it.' }
    ],
    room_list: [
      { sel: '.split > .card', title: 'Rooms', text: 'Shared rooms. <b>Laboratory</b> rooms are used for lab classes. A building\'s college gets priority there.' },
      { sel: 'card:Buildings', optional: true, title: 'Buildings', text: 'Set which college a building belongs to (e.g. EB → COE).' }
    ],
    room_util: [{ sel: '.tt-wrap', title: 'Room Utilization', text: 'Who uses this room and when, across all programs.' }],
    exports: [
      { sel: 'card:Faculty Load', title: 'Faculty Load', text: 'One sheet per instructor.' },
      { sel: 'card:Class Program', title: 'Class Program', text: 'One sheet per section.' },
      { sel: 'card:Room Utilization', title: 'Room Utilization', text: 'One sheet per room. Excel is for editing; PDF is for printing and signing.' }
    ],
    manage: [
      { sel: '[data-tour="manage-steps"]', title: 'How to add a program', text: 'Three steps: add the program, create its chair, and send the chair their login.' },
      { sel: '[data-tour="manage-program"]', title: 'Add program', text: 'Any program in any college. The section prefix sets section codes, e.g. IT gives IT1A.' },
      { sel: '[data-tour="manage-account"]', title: 'Create account', text: 'Chairs belong to one program (one chair each). Deans belong to a college and can only view.' },
      { sel: '#accounts', title: 'Accounts', text: '<b>Replay tour</b> shows someone the guided tour again on their next page load.' }
    ]
  };

  // ------------------------------------------------------------------ engine

  function visible(el) {
    if (!el) return false;
    var r = el.getBoundingClientRect();
    return r.width > 0 && r.height > 0 && getComputedStyle(el).visibility !== 'hidden';
  }

  function find(sel) {
    if (!sel) return null;
    if (sel.indexOf('card:') === 0) {
      var want = sel.slice(5).toLowerCase();
      var cards = document.querySelectorAll('.card');
      for (var i = 0; i < cards.length; i++) {
        var h = cards[i].querySelector('h2');
        if (h && h.textContent.trim().toLowerCase().indexOf(want) === 0 && visible(cards[i])) return cards[i];
      }
      return null;
    }
    var list = document.querySelectorAll(sel);
    for (var j = 0; j < list.length; j++) if (visible(list[j])) return list[j];
    return null;
  }

  var state = null;

  function el(tag, cls, html) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (html != null) e.innerHTML = html;
    return e;
  }

  function build() {
    var shade = el('div', 'tour-shade');
    var spot = el('div', 'tour-spot');
    var pop = el('div', 'tour-pop');
    pop.setAttribute('role', 'dialog');
    pop.setAttribute('aria-live', 'polite');
    pop.innerHTML =
      '<div class="tour-step"></div><h3 class="tour-title"></h3><div class="tour-text"></div>' +
      '<div class="tour-dots"></div>' +
      '<div class="tour-actions"><button type="button" class="btn btn-sm btn-ghost tour-skip">Skip tour</button>' +
      '<span style="flex:1"></span><button type="button" class="btn btn-sm tour-back">Back</button>' +
      '<button type="button" class="btn btn-sm btn-primary tour-next">Next</button></div>';
    document.body.appendChild(shade);
    document.body.appendChild(spot);
    document.body.appendChild(pop);
    pop.querySelector('.tour-skip').onclick = function () { end(); };
    pop.querySelector('.tour-back').onclick = function () { go(state.i - 1, -1); };
    pop.querySelector('.tour-next').onclick = function () { go(state.i + 1, 1); };
    shade.onclick = function () { /* clicks outside do nothing; use the buttons */ };
    return { shade: shade, spot: spot, pop: pop };
  }

  function place() {
    if (!state) return;
    var s = state.steps[state.i], t = state.target, ui = state.ui, pop = ui.pop;
    var vw = window.innerWidth, vh = window.innerHeight, pad = 6;
    if (!t) {
      ui.spot.style.display = 'none';
      ui.shade.style.display = 'block';
      pop.classList.add('center');
      pop.style.left = Math.max(12, (vw - pop.offsetWidth) / 2) + 'px';
      pop.style.top = Math.max(12, (vh - pop.offsetHeight) / 2.4) + 'px';
      return;
    }
    pop.classList.remove('center');
    ui.shade.style.display = 'none';
    ui.spot.style.display = 'block';
    var r = t.getBoundingClientRect();
    var top = Math.max(4, r.top - pad), left = Math.max(4, r.left - pad);
    var h = Math.min(r.height + pad * 2, vh - top - 4), w = Math.min(r.width + pad * 2, vw - left - 4);
    ui.spot.style.cssText = 'display:block;top:' + top + 'px;left:' + left + 'px;width:' + w + 'px;height:' + h + 'px';
    var pw = pop.offsetWidth, ph = pop.offsetHeight, gap = 14, x, y;
    if (r.right + gap + pw < vw) { x = r.right + gap; y = r.top; }                 // right
    else if (r.bottom + gap + ph < vh) { x = r.left; y = r.bottom + gap; }       // below
    else if (r.top - gap - ph > 0) { x = r.left; y = r.top - gap - ph; }         // above
    else { x = r.left - gap - pw; y = r.top; }                                    // left
    x = Math.min(Math.max(12, x), vw - pw - 12);
    y = Math.min(Math.max(12, y), vh - ph - 12);
    pop.style.left = x + 'px';
    pop.style.top = y + 'px';
    void s;
  }

  function go(i, dir) {
    var steps = state.steps;
    while (i >= 0 && i < steps.length && steps[i].optional && !find(steps[i].sel)) i += dir || 1;
    if (i >= steps.length) return end(true);
    if (i < 0) i = 0;
    state.i = i;
    var s = steps[i], ui = state.ui, pop = ui.pop;
    state.target = find(s.sel);
    if (state.target) state.target.scrollIntoView({ block: 'nearest', inline: 'nearest' });
    var shown = steps.filter(function (x) { return !x.optional || find(x.sel); });
    var pos = shown.indexOf(s);
    pop.querySelector('.tour-step').textContent = state.label + ' · ' + (pos + 1) + ' of ' + shown.length;
    pop.querySelector('.tour-title').innerHTML = s.title;
    pop.querySelector('.tour-text').innerHTML = s.text;
    pop.querySelector('.tour-dots').innerHTML = shown.map(function (x, k) {
      return '<i class="' + (k === pos ? 'on' : k < pos ? 'past' : '') + '"></i>';
    }).join('');
    pop.querySelector('.tour-back').style.visibility = pos > 0 ? 'visible' : 'hidden';
    var last = pos === shown.length - 1;
    pop.querySelector('.tour-next').textContent = last ? (state.full ? 'Finish' : 'Done') : 'Next';
    pop.querySelector('.tour-skip').style.visibility = last ? 'hidden' : 'visible';
    requestAnimationFrame(place);
    pop.querySelector('.tour-next').focus({ preventScroll: true });
  }

  function onKey(e) {
    if (!state) return;
    if (e.key === 'Escape') end();
    else if (e.key === 'ArrowRight' || e.key === 'Enter') { e.preventDefault(); go(state.i + 1, 1); }
    else if (e.key === 'ArrowLeft') go(state.i - 1, -1);
  }

  function markDone() {
    var url = body.dataset.tourDoneUrl;
    if (!url || body.dataset.tourAuto !== '1') return;
    body.dataset.tourAuto = '0';
    var token = (document.cookie.match(/csrftoken=([^;]+)/) || [])[1] ||
      (document.querySelector('[name=csrfmiddlewaretoken]') || {}).value || '';
    fetch(url, { method: 'POST', headers: { 'X-CSRFToken': token, 'X-Requested-With': 'XMLHttpRequest' }, credentials: 'same-origin' });
  }

  function end(finished) {
    if (!state) return;
    var ui = state.ui, full = state.full;
    ui.shade.remove(); ui.spot.remove(); ui.pop.remove();
    window.removeEventListener('resize', place);
    window.removeEventListener('scroll', place, true);
    document.removeEventListener('keydown', onKey);
    state = null;
    markDone();
    if (full && !finished) toast('Tour closed. Click <b>Tutorial</b> at the top whenever you need it.');
  }

  function toast(html) {
    var t = el('div', 'toast show good', html);
    document.body.appendChild(t);
    setTimeout(function () { t.remove(); }, 4500);
  }

  function start(steps, label, full) {
    if (state) end(true);
    if (!steps || !steps.length) return;
    state = { steps: steps, i: 0, ui: build(), label: label, full: !!full, target: null };
    window.addEventListener('resize', place);
    window.addEventListener('scroll', place, true);
    document.addEventListener('keydown', onKey);
    go(0, 1);
  }

  function fullTour() {
    start(role === 'dean' ? DEAN : role === 'admin' ? ADMIN : CHAIR, 'Guided tour', true);
  }

  function pageTour() {
    var steps = PAGES[page];
    if (!steps) {
      var h = document.querySelector('.page-head h1');
      steps = [{ title: h ? h.textContent : 'This page', text: 'There is no walkthrough for this page yet. Try the <b>full guided tour</b> instead.' }];
    }
    if (role === 'dean') {
      steps = steps.filter(function (s) { return !/upload|Add one|Add section|Auto-schedule|Finalize|Save|More actions/.test(s.title); });
    }
    start(steps, 'This page', false);
  }

  window.Tour = { full: fullTour, page: pageTour };

  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-tour-start]');
    if (!b) return;
    e.preventDefault();
    var menu = b.closest('details');
    if (menu) menu.open = false;
    if (b.dataset.tourStart === 'page') pageTour(); else fullTour();
  });

  if (body.dataset.tourAuto === '1') {
    window.addEventListener('load', function () { setTimeout(fullTour, 350); });
  }
})();
