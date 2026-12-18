/* CODE page scripts on top of the Deep Learning page's (app.js):
   1. the practice bank, like the SPF and DL banks: every run starts blank, answers live in memory only, the key explains
      each verdict, help jumps to the theory and back, results and a progress panel;
   2. the final simulation: a short theory test, then one full case against the clock, marked out of 10;
   3. real URLs for the views (/theory/, /framework/, /summary/, /practice/, /practice/final/) with Back and Forward.
   localStorage keeps only scores: the run history, per question {tries, right, last} (written on submit) and the simulations. */
(function () {
  var sec = document.getElementById('cheat-quiz'); if (!sec) return;
  var ES = /^es/.test(document.documentElement.lang || '');
  function pl(n, one, many) { return n + ' ' + (n === 1 ? one : many); }
  function andJ(a, y) { return a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + y + a[a.length - 1]; }
  var T = ES ? {
    one: 'Elige una:', many: 'Elige una o varias:', check: 'Comprobar', model: 'Ver respuesta modelo', mark: 'Puntúate:', full: 'Todo', half: 'La mitad', none: 'Nada',
    ph: 'Escribe tu respuesta: la conclusión, tus argumentos con los números del caso y una recomendación…', yours: 'Tu respuesta',
    help: '💡 ¿Dónde está esto en la teoría?',
    helpBox: function (a) { return '📖 Se explica en ' + a + ' (vista Teoría). Tu tanda sigue abierta: vuelve con el botón azul.'; },
    pt: function (p) { return p + (p === '1' ? ' punto' : ' puntos'); }, markOf: function (p) { return 'puntúate, sobre ' + p; },
    right: function (p) { return '✓ Correcta: +' + p + (p === '1' ? ' punto.' : ' puntos.'); },
    wrong: function (c, a) { return '✗ Incorrecta: 0 puntos. Elegiste ' + c + '; la respuesta es ' + a + '.'; },
    blank: function (a) { return 'En blanco: 0 puntos. La respuesta es ' + a + '.'; },
    mFull: '✓ Todo correcto', mPart: '◐ Correcta en parte', mZero: '✗ Sin puntos', of: ' de ',
    nothing: function (a) { return 'No marcaste nada; las opciones correctas son ' + a + '.'; },
    goodT: 'marcas correctas ', badT: function (x) { return 'marcas incorrectas ' + x + ' (cada una anula una correcta)'; }, missT: 'te faltó ',
    openTodo: 'Compara tu respuesta con la respuesta modelo de abajo y puntúate: todos, la mitad o ninguno de los puntos.',
    openMarked: function (v, p) { return 'Te has puntuado ' + v + ' de ' + p + (p === '1' ? ' punto.' : ' puntos.'); },
    openBlank: 'En blanco: 0 puntos. Lee la respuesta modelo de abajo.',
    from: 'De: ', theory: '📖 Teoría: ',
    prev: '← Anterior', next: 'Siguiente →', submitQ: 'Entregar ✓', toResults: 'Volver a los resultados', seeScore: 'Ver mi nota ✓', seeMark: 'Ver mi nota del simulacro ✓',
    exit: 'Salir', submit: 'Entregar', qpos: function (k, n) { return 'Pregunta ' + k + ' de ' + n; }, answered: 'respondidas', marked: 'puntuadas',
    tTotal: 'Total', tQ: 'Pregunta', tRead: 'Lectura', readDone: 'Empezar a responder', tOver: 'de más', tPerQ: 'Tiempo (20 min de lectura y 20 por pregunta)',
    study: 'Estudio', exam: function (m) { return 'Examen' + (m ? ', ' + m + ' min' : ''); }, keyTag: 'Clave', markTag: 'Corrección',
    blankQ: function (n) { return (n === 1 ? '1 pregunta sigue en blanco' : n + ' preguntas siguen en blanco') + '. ¿Entregar igualmente?'; },
    exitQ: '¿Salir de esta tanda? Tus respuestas no se guardan y no cuenta en tu progreso.',
    simExitQ: '¿Salir del simulacro final? Se cancela y no se guarda nada de él.',
    unmarkedQ: function (n) { return (n === 1 ? '1 respuesta sin puntuar cuenta' : n + ' respuestas sin puntuar cuentan') + ' como 0. ¿Ver la nota igualmente?'; },
    markLabel: function (l) { return 'Puntúa tus respuestas: ' + l; }, reviewing: function (l) { return 'Revisando: ' + l; },
    backTo: function (k, n) { return '← Volver a tu tanda, pregunta ' + k + ' de ' + n; },
    everything: 'Todo el banco', units: function (us) { return (us.length === 1 ? 'unidad ' : 'unidades ') + andJ(us, ' y '); },
    onlyW: ' (mis fallos)', onlyF: ' (sin intentar)', onlyB: ' (mis fallos o sin intentar)', caseL: function (n) { return 'Caso: ' + n; },
    retryL: function (l) { return 'Repetir: ' + l; }, missL: 'Las preguntas que más fallo', other: 'Otras',
    resH: 'Tanda entregada: ', ptsOf: function (a, b) { return a + ' de ' + b + ' puntos'; },
    resMeta: function (r, t, h) { return r.f + ' bien, ' + r.p + ' bien en parte, ' + r.z + ' mal o en blanco. Tiempo ' + t + '. 💡 Ayuda usada en ' + pl(h, 'pregunta', 'preguntas') + '.'; },
    bReview: '📖 Revisar respuestas y clave', bMissed: 'Repetir las que fallé', bAgain: 'Las mismas preguntas otra vez', bNew: 'Nueva tanda',
    setH: 'Empieza una tanda de práctica',
    how: ['<b>Elige un caso</b> para hacerlo entero, como en el examen, o ninguno para que salga uno al azar.', 'Pulsa <b>▶ Empezar</b>. Cada tanda empieza en blanco: las respuestas anteriores no vuelven.',
          'Responde y pulsa <b>Entregar</b> para ver tu nota y la clave. Solo se guardan las notas, en este navegador.'],
    s1: 'Elige un caso', sBanks: 'Preguntas sueltas', s2: 'Cómo', filt: 'Filtrar preguntas',
    lType: 'Tipo', lUnit: 'Unidad', lOnly: 'Solo', lMode: 'Modo', lSize: 'Tamaño', lOrder: 'Orden', lTimer: 'Tiempo',
    all: 'Todas', tMc: 'Tipo test', tOpen: 'Desarrollo', oWrong: 'Mis fallos', oFresh: 'Sin intentar',
    ask: 'Pregunta clave:', nq: function (n) { return pl(n, 'pregunta', 'preguntas'); }, ptsL: function (p) { return p + (p === '1' ? ' punto' : ' puntos'); }, ptEach: '1 punto cada una',
    wholeNote: function (n) { return 'Caso completo: sus ' + n + ' preguntas en orden, como en el examen.'; },
    mStudy: 'Estudio: corrige cada respuesta', mExam: 'Examen: la clave solo al entregar', qn: function (n) { return n + ' preguntas'; },
    shuffled: 'Mezcladas', inOrder: 'En orden', noTimer: 'Sin tiempo',
    startB: function (n) { return '▶ Empezar (' + pl(n, 'pregunta', 'preguntas') + ')'; },
    startCase: function (n) { return '▶ Empezar el caso (' + pl(n, 'pregunta', 'preguntas') + ')'; },
    startRand: '▶ Empezar: un caso al azar',
    startAll: function (n, sh) { return '▶ Empezar: ' + pl(n, 'pregunta', 'preguntas') + (sh ? ' al azar de todo el banco' : ' de todo el banco, en orden'); },
    noMatch: 'Ninguna pregunta cumple estas opciones.', noWrong: ' No te quedan fallos aquí: quita el filtro «Mis fallos».',
    finBox: '<b>Simulacro final</b>: un caso completo en 3 horas, como el examen, con nota sobre 10.', finGo: '🎓 Abrir el simulacro final →',
    progH: 'Tu progreso', tiles: ['Tandas', 'Media', 'Mejor', 'Bien la última vez', 'Por repetir'],
    missH: 'Las preguntas que más fallas', missN: function (a, b) { return 'falladas ' + a + ' de ' + b; }, retryN: function (n) { return 'Repetir estas ' + n; },
    runsH: function (n) { return 'Tandas anteriores (' + n + ')'; }, th: ['Cuándo', 'Preguntas', 'Modo', 'Nota', 'Bien', 'Tiempo'], best: 'mejor ',
    clear: 'Borrar notas y fallos', clearQ: '¿Borrar todas las notas guardadas y la lista de fallos?',
    empty: 'Entrega una tanda para ver tus notas aquí. Solo se guardan las notas, nunca tus respuestas.',
    toBank: '← Banco de práctica', fsH: 'Simulacro final',
    fsLede: 'El examen de CODE tal cual: un caso completo con tiempo, de una sentada. Cada intento empieza en blanco; solo se guardan las notas, en este navegador.',
    p1t: 'Parte 1, 15 minutos', p1h: 'Test de teoría',
    p1: ['10 preguntas tipo test: la ficha de estudio (qué herramienta responde a cada pregunta, definiciones, fases) y las preguntas teóricas de los casos.', 'Acierto = puntos completos, fallo o en blanco = 0.', 'Sin ayudas ni clave hasta entregar.'],
    p2t: '3 horas', p2h: 'El caso',
    p2: ['Un caso completo que no te tocó en el último simulacro: enunciado, anexos y de 6 a 9 preguntas que suman 10 puntos.', 'Escribe cada respuesta; al entregar (o al acabarse el tiempo) puntúa cada una frente a la respuesta modelo: todos, la mitad o ninguno de sus puntos.'],
    fsStart: '▶ Empezar el simulacro final (3 horas)',
    fsNote: 'La nota sobre 10 es la del caso: sus preguntas suman 10 puntos, las teóricas incluidas. Salir del caso antes de entregar cancela el simulacro.',
    cancelled: 'Simulacro cancelado: no se ha guardado nada de él.',
    simP1: 'Simulacro final, Parte 1 de 2: test de teoría', simP2: function (n) { return 'Simulacro final: ' + n; },
    fsDone: function (n) { return 'Simulacro terminado: ' + n; },
    fsMeta: function (b) { return 'El caso: ' + b.sc + ' de ' + b.mx + ' puntos (' + b.pct + '%), tiempo ' + b.t + '.'; },
    fsR2: '📖 Revisar el caso y las respuestas modelo', fsNew: 'Nuevo simulacro',
    fsHist: 'Simulacros anteriores', fsTh: ['Cuándo', 'Nota', 'Caso', 'Tiempo']
  } : {
    one: 'Select one:', many: 'Select one or more:', check: 'Check answer', model: 'Show model answer', mark: 'Mark yourself:', full: 'Full', half: 'Half', none: 'None',
    ph: 'Write your answer: the conclusion, your arguments with the case numbers and a recommendation…', yours: 'Your answer',
    help: '💡 Where is this in the theory?',
    helpBox: function (a) { return '📖 This is covered in ' + a + ' (Theory view). Your run stays open: come back with the blue button.'; },
    pt: function (p) { return p + (p === '1' ? ' pt' : ' pts'); }, markOf: function (p) { return 'mark yourself, out of ' + p; },
    right: function (p) { return '✓ Right: +' + p + (p === '1' ? ' point.' : ' points.'); },
    wrong: function (c, a) { return '✗ Wrong: 0 points. You chose ' + c + '; the answer is ' + a + '.'; },
    blank: function (a) { return 'Left blank: 0 points. The answer is ' + a + '.'; },
    mFull: '✓ All right', mPart: '◐ Partly right', mZero: '✗ No points', of: ' of ',
    nothing: function (a) { return 'Nothing ticked; the right options are ' + a + '.'; },
    goodT: 'right ticks ', badT: function (x) { return 'wrong ticks ' + x + ' (each one cancels a right tick)'; }, missT: 'missed ',
    openTodo: 'Compare your answer with the model answer below, then mark yourself: full, half or none of the points.',
    openMarked: function (v, p) { return 'You marked yourself ' + v + ' of ' + p + (p === '1' ? ' point.' : ' points.'); },
    openBlank: 'Left blank: 0 points. Read the model answer below.',
    from: 'From: ', theory: '📖 Theory: ',
    prev: '← Previous', next: 'Next →', submitQ: 'Submit run ✓', toResults: 'Back to results', seeScore: 'See my score ✓', seeMark: 'See my simulation mark ✓',
    exit: 'Exit run', submit: 'Submit run', qpos: function (k, n) { return 'Question ' + k + ' of ' + n; }, answered: 'answered', marked: 'marked',
    tTotal: 'Total', tQ: 'Question', tRead: 'Reading', readDone: 'Start answering', tOver: 'over', tPerQ: 'Time (20 min of reading, 20 per question)',
    study: 'Study', exam: function (m) { return 'Exam' + (m ? ', ' + m + ' min' : ''); }, keyTag: 'Answer key', markTag: 'Marking',
    blankQ: function (n) { return (n === 1 ? '1 question is' : n + ' questions are') + ' still blank. Submit the run anyway?'; },
    exitQ: 'Leave this run? Your answers are not saved and it does not count in your progress.',
    simExitQ: 'Leave the final simulation? It is cancelled and nothing from it is saved.',
    unmarkedQ: function (n) { return (n === 1 ? '1 answer is' : n + ' answers are') + ' not marked: unmarked answers count as 0. See the score anyway?'; },
    markLabel: function (l) { return 'Mark your answers: ' + l; }, reviewing: function (l) { return 'Reviewing: ' + l; },
    backTo: function (k, n) { return '← Back to your run, question ' + k + ' of ' + n; },
    everything: 'Whole bank', units: function (us) { return (us.length === 1 ? 'unit ' : 'units ') + andJ(us, ' and '); },
    onlyW: ' (my mistakes)', onlyF: ' (not tried yet)', onlyB: ' (my mistakes or not tried yet)', caseL: function (n) { return 'Case: ' + n; },
    retryL: function (l) { return 'Retry: ' + l; }, missL: 'The questions I miss most', other: 'Other',
    resH: 'Run submitted: ', ptsOf: function (a, b) { return a + ' of ' + b + ' points'; },
    resMeta: function (r, t, h) { return r.f + ' right, ' + r.p + ' partly right, ' + r.z + ' wrong or blank. Time ' + t + '. 💡 Help used on ' + pl(h, 'question', 'questions') + '.'; },
    bReview: '📖 Review answers and the key', bMissed: 'Retry the ones I missed', bAgain: 'Same questions again', bNew: 'New run',
    setH: 'Start a practice run',
    how: ['<b>Choose a case</b> to run it whole, as in the exam, or none to get one at random.', 'Press <b>▶ Start</b>. Every run starts blank: earlier answers never come back.',
          'Answer, then <b>Submit run</b> to get your score and the answer key. Only scores are kept, in this browser.'],
    s1: 'Choose a case', sBanks: 'Single questions', s2: 'How', filt: 'Filter questions',
    lType: 'Type', lUnit: 'Unit', lOnly: 'Only', lMode: 'Mode', lSize: 'Size', lOrder: 'Order', lTimer: 'Timer',
    all: 'All', tMc: 'Multiple choice', tOpen: 'Written answer', oWrong: 'My mistakes', oFresh: 'Not tried yet',
    ask: 'Key question:', nq: function (n) { return pl(n, 'question', 'questions'); }, ptsL: function (p) { return p + (p === '1' ? ' point' : ' points'); }, ptEach: '1 point each',
    wholeNote: function (n) { return 'Whole case: all ' + n + ' questions in order, as in the exam.'; },
    mStudy: 'Study: check each answer as you go', mExam: 'Exam: answer key only after you submit', qn: function (n) { return n + ' questions'; },
    shuffled: 'Shuffled', inOrder: 'In order', noTimer: 'No timer',
    startB: function (n) { return '▶ Start run (' + pl(n, 'question', 'questions') + ')'; },
    startCase: function (n) { return '▶ Start the case (' + pl(n, 'question', 'questions') + ')'; },
    startRand: '▶ Start: a random case',
    startAll: function (n, sh) { return '▶ Start: ' + pl(n, 'question', 'questions') + (sh ? ' at random from the whole bank' : ' from the whole bank, in order'); },
    noMatch: 'No question matches these choices.', noWrong: ' You have no mistakes left here: remove the “My mistakes” filter.',
    finBox: '<b>Final simulation</b>: one full case in 3 hours, like the exam, marked out of 10.', finGo: '🎓 Open the final simulation →',
    progH: 'Your progress', tiles: ['Runs', 'Average', 'Best', 'Right last time', 'To retry'],
    missH: 'Questions you miss most', missN: function (a, b) { return 'missed ' + a + ' of ' + b; }, retryN: function (n) { return 'Retry these ' + n; },
    runsH: function (n) { return 'Previous runs (' + n + ')'; }, th: ['When', 'Questions', 'Mode', 'Score', 'Right', 'Time'], best: 'best ',
    clear: 'Clear scores and mistakes', clearQ: 'Clear all saved scores and the mistakes list?',
    empty: 'Submit a run to see your scores here. Only scores are kept, never your answers.',
    toBank: '← Practice bank', fsH: 'Final simulation',
    fsLede: 'The CODE exam as it is: one full business case against the clock, in one sitting. Every attempt starts blank; only the marks are kept, in this browser.',
    p1t: 'Part 1, 15 minutes', p1h: 'Theory test',
    p1: ['10 choice questions: the study sheet (which tool answers which question, definitions, phases) and the theory questions of the cases.', 'Right = full points, wrong or blank = 0.', 'No hints and no answer key until you submit.'],
    p2t: '3 hours', p2h: 'The case',
    p2: ['One full case you did not get in your last simulation: the narrative, the exhibits and 6 to 9 questions worth 10 points.', 'Write each answer; when you submit (or time runs out), mark each one against the model answer: full, half or none of its points.'],
    fsStart: '▶ Start the final simulation (3 hours)',
    fsNote: 'The mark out of 10 is the case mark: its questions add up to 10 points, the theory ones included. Leaving the case before you submit cancels the simulation.',
    cancelled: 'Simulation cancelled: nothing from it was saved.',
    simP1: 'Final simulation, Part 1 of 2: theory test', simP2: function (n) { return 'Final simulation: ' + n; },
    fsDone: function (n) { return 'Simulation finished: ' + n; },
    fsMeta: function (b) { return 'The case: ' + b.sc + ' of ' + b.mx + ' points (' + b.pct + '%), time ' + b.t + '.'; },
    fsR2: '📖 Review the case and the model answers', fsNew: 'New simulation',
    fsHist: 'Previous simulations', fsTh: ['When', 'Mark', 'Case', 'Time']
  };

  // ---------- storage: scores only ----------
  // both editions (English at /code/, Spanish at /code/es/) share one history: the case and question ids are the same
  var P = 'codeq', OLD = P + '-state-v1';
  // the old bank saved the answers and they came back on every re-run: drop them for good (the run history is kept)
  try { ['codeq-state-v1', 'codeq-es-state-v1'].forEach(function (o) { ['', '-mode', '-test', '-mins', '-res', '-pick'].forEach(function (x) { localStorage.removeItem(o + x); }); }); } catch (e) {}
  // the setup keeps only "how" (mode, size, order, timer); the case and the filters start empty on every visit.
  // v2 also saved sources, units and a case: only its "how" part is carried over
  var KCFG = P + '-v3-cfg', KCFG2 = P + '-v2-cfg', KHIST = P + '-v2-hist', KRUNS = OLD + '-runs', KSIM = P + '-final-runs', KSIML = P + '-final-last';
  var HOW = { mode: ['study', 'exam'], n: ['10', '20', '30', 'all'], order: ['shuffle', 'set'], mins: [10, 15, 30, 45, 60, 90, 180, 0] };
  var cfg = { cs: '', types: [], units: [], only: [], mode: 'study', n: '10', order: 'shuffle', mins: 30 };
  var hist = {}, runs = [], sims = [];
  try { var c0 = JSON.parse(localStorage.getItem(KCFG) || localStorage.getItem(KCFG2) || 'null');
        if (c0) Object.keys(HOW).forEach(function (k) { if (HOW[k].indexOf(c0[k]) >= 0) cfg[k] = c0[k]; });
        hist = JSON.parse(localStorage.getItem(KHIST) || '{}') || {}; runs = JSON.parse(localStorage.getItem(KRUNS) || '[]') || []; sims = JSON.parse(localStorage.getItem(KSIM) || '[]') || []; } catch (e) {}
  function put(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function saveCfg() { var o = {}; Object.keys(HOW).forEach(function (k) { o[k] = cfg[k]; }); put(KCFG, o); }
  function saveHist() { put(KHIST, hist); put(KRUNS, runs.slice(-300)); }

  var st = {};      // answers of the run in progress (and of the run just submitted, for its review): memory only
  var run = null;   // { list, mode, mins, label, t0, hints, review, marking, sim, cb, noHeads, cs, locked }
  var last = null;  // the run just submitted
  var F = null, lastSim = null, simMsg = '';   // final simulation in progress / just finished

  // ---------- the questions ----------
  var Q = [], HEAD = {}, curT = null;
  [].forEach.call(sec.children, function (el) {
    if (el.classList.contains('test-head')) { curT = el.id; HEAD[curT] = el; }
    if (el.tagName === 'ARTICLE' && el.classList.contains('q')) { el.dataset.test = curT; Q.push(el); }
  });
  var TOPN = {}; try { TOPN = JSON.parse(sec.dataset.topn || '{}'); } catch (e) {}
  var ALLU = Object.keys(TOPN).filter(function (u) { return Q.some(function (q) { return q.dataset.unit === u; }); }).sort(function (a, b) { return a - b; });
  function norm() {   // the filters are lists (none chosen = no filter); a case that no longer exists is dropped
    ['types', 'units', 'only'].forEach(function (k) { if (!Array.isArray(cfg[k])) cfg[k] = []; });
    cfg.units = cfg.units.filter(function (u) { return ALLU.indexOf(u) >= 0; });
    if (!HEAD[cfg.cs]) cfg.cs = '';
  }
  norm();
  function $(id) { return document.getElementById(id); }
  function jumpTo(y) { y = Math.max(0, y); try { window.scrollTo({ top: y, behavior: 'instant' }); } catch (e) { window.scrollTo(0, y); } }
  function esc(t) { return String(t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function fmt(x) { return (Math.round(x * 100) / 100).toFixed(2).replace(/\.00$/, '').replace(/(\.\d)0$/, '$1'); }
  function mmss(s) { var m = Math.floor(s / 60), x = s % 60; return m + ':' + (x < 10 ? '0' : '') + x; }
  function shuffle(x) { x = x.slice(); for (var i = x.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = x[i]; x[i] = x[j]; x[j] = t; } return x; }
  function S(q) { var i = q.dataset.i; return st[i] || (st[i] = {}); }
  function num(q) { return q.querySelector('.q-num').textContent.trim(); }
  function ptsOf(q) { return parseFloat(q.dataset.pts) || 1; }
  function kindOf(t) { var h = HEAD[t]; return h ? h.dataset.kind : 'new'; }
  function nameOf(t) { var h = HEAD[t], b = h && h.querySelector('h2'); return b ? b.textContent.trim() : (t || ''); }
  function caseList(t) { return Q.filter(function (q) { return q.dataset.test === t; }); }
  function answered(q) { var s = st[q.dataset.i] || {}; return !!((s.sel && s.sel.length) || (s.text && s.text.trim()) || s.self != null); }
  function grade3(q, v) { var p = ptsOf(q); return v >= p - 1e-9 ? 'full' : v > 0 ? 'part' : 'zero'; }
  function refLink(q) { return '<a href="#' + q.dataset.ref + '" class="qref">' + esc(q.dataset.reft) + '</a>'; }
  function uname(u) { return TOPN[u] || T.other; }
  function instant() { return !!(run && run.mode === 'study' && !run.sim && !run.review); }

  // ---------- wire every question once ----------
  Q.forEach(function (q, i) {
    q.dataset.i = i;
    var lis = [].slice.call(q.querySelectorAll('ol.opts li'));
    var kind = lis.length ? (q.dataset.type === 'multiple' ? 'multiple' : 'single') : 'open';
    q.dataset.kind = kind;
    q._o = lis.map(function (li, k) { return { k: k, L: li.querySelector('.L').textContent.trim(), ok: li.classList.contains('ok') }; });
    var top = q.querySelector('.q-top'), chip = document.createElement('span'); chip.className = 'chip'; top.appendChild(chip);
    var act = document.createElement('div'); act.className = 'qact';
    if (kind !== 'open') {
      var hint = document.createElement('p'); hint.className = 'qhint'; hint.textContent = kind === 'single' ? T.one : T.many;
      q.querySelector('ol.opts').before(hint);
      lis.forEach(function (li, k) {
        li.tabIndex = 0; li.setAttribute('role', kind === 'single' ? 'radio' : 'checkbox');
        function pick() {
          if (!run || run.review || q.classList.contains('revealed')) return;
          var s = S(q), sel = s.sel || [], now = instant();
          // study mode: a one-answer pick checks at once; with several answers a click only ticks or unticks,
          // and nothing is marked until "Check answer"
          if (kind === 'single') sel = sel[0] === k && !now ? [] : [k];
          else sel = sel.indexOf(k) >= 0 ? sel.filter(function (x) { return x !== k; }) : sel.concat([k]);
          s.sel = sel;
          if (now && kind === 'single') s.done = true;
          paint(q); stats();
        }
        li.addEventListener('click', pick);
        li.addEventListener('keydown', function (e) { if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); pick(); } });
      });
      act.innerHTML = '<button type="button" class="qbtn chk">' + T.check + '</button>';
    } else {
      var ta = document.createElement('textarea'); ta.className = 'qtext'; ta.placeholder = T.ph; ta.setAttribute('aria-label', T.yours);
      ta.addEventListener('input', function () { if (!run || run.review || S(q).done) return; endReading(); S(q).text = ta.value; stats(); });
      act.appendChild(ta);
      act.insertAdjacentHTML('beforeend', '<button type="button" class="qbtn chk">' + T.model + '</button>');
    }
    if (q.dataset.ref) act.insertAdjacentHTML('beforeend', '<button type="button" class="qbtn ghost qhelp">' + T.help + '</button><span class="qhelp-box" hidden>' + T.helpBox(refLink(q)) + '</span>');
    var ans = q.querySelector('.ans'); if (ans) ans.before(act); else q.appendChild(act);
    var key = document.createElement('div'); key.className = 'qkey'; act.after(key);
    if (kind === 'open') {
      var mk = document.createElement('div'); mk.className = 'qmark';
      mk.innerHTML = '<span class="rubric">' + T.mark + ' <button type="button" class="qbtn ghost" data-r="1">' + T.full + '</button><button type="button" class="qbtn ghost" data-r="0.5">' + T.half + '</button><button type="button" class="qbtn ghost" data-r="0">' + T.none + '</button></span>';
      q.appendChild(mk);
      mk.querySelectorAll('button').forEach(function (b) { b.addEventListener('click', function () {
        if (!run || run.locked || !S(q).done) return;
        var s = S(q); s.self = parseFloat(b.dataset.r); s.auto = false; paint(q); stats();
        if (run.review && !run.marking && last) rescore(q); }); });
    }
    var src = document.createElement('p'); src.className = 'qk-src';
    src.innerHTML = T.from + esc(q.dataset.src || (nameOf(q.dataset.test) + ' ' + num(q))) + (q.dataset.ref ? ', ' + T.theory + refLink(q) : '');
    q.appendChild(src);
    act.querySelector('.chk').addEventListener('click', function () { if (!run || run.review || run.mode === 'exam') return; S(q).done = true; paint(q); stats(); });
    var hb = act.querySelector('.qhelp');
    if (hb) hb.addEventListener('click', function () { if (run && !run.sim) { run.hints[i] = 1; paint(q); } });
    paint(q);
  });

  // ---------- scoring and the answer key (same rule as before: no penalty for a wrong single answer) ----------
  function score(q, s) {
    s = s || st[q.dataset.i] || {}; var pts = ptsOf(q), kind = q.dataset.kind;
    if (kind === 'open') return s.self == null ? null : s.self * pts;
    var sel = s.sel || [], o = q._o;
    if (kind === 'single') return sel.length && o[sel[0]].ok ? pts : 0;
    var nOk = o.filter(function (x) { return x.ok; }).length, v = 0;
    sel.forEach(function (k) { v += o[k].ok ? pts / nOk : -pts / nOk; });
    return Math.max(0, v);
  }
  function verdict(q, s, v) {
    var pts = ptsOf(q), P = fmt(pts), kind = q.dataset.kind, sel = s.sel || [], o = q._o, cls, head;
    var right = o.filter(function (x) { return x.ok; }).map(function (x) { return x.L; }).join(', ');
    if (kind === 'open') {
      if (s.self == null) { cls = 'todo'; head = T.openTodo; }
      else if (s.auto) { cls = 'zero'; head = T.openBlank; }
      else { cls = grade3(q, v); head = T.openMarked(fmt(v), P); }
    } else if (kind === 'single') {
      if (!sel.length) { cls = 'zero'; head = T.blank(right); }
      else if (o[sel[0]].ok) { cls = 'full'; head = T.right(P); }
      else { cls = 'zero'; head = T.wrong(o[sel[0]].L, right); }
    } else {
      var good = sel.filter(function (k) { return o[k].ok; }).map(function (k) { return o[k].L; });
      var bad = sel.filter(function (k) { return !o[k].ok; }).map(function (k) { return o[k].L; });
      var miss = o.filter(function (x) { return x.ok && sel.indexOf(x.k) < 0; }).map(function (x) { return x.L; });
      cls = grade3(q, v);
      head = (cls === 'full' ? T.mFull : cls === 'part' ? T.mPart : T.mZero) + ': ' + fmt(v) + T.of + P + '. ';
      if (!sel.length) head += T.nothing(right);
      else { var p = []; if (good.length) p.push(T.goodT + good.join(', ')); if (bad.length) p.push(T.badT(bad.join(', '))); if (miss.length) p.push(T.missT + miss.join(', '));
        head += p.join('; ').replace(/^./, function (c) { return c.toUpperCase(); }) + '.'; }
    }
    return '<p class="qk-v qk-' + cls + '">' + head + '</p>';
  }
  function paint(q) {
    var i = q.dataset.i, s = st[i] || {}, pts = ptsOf(q), chip = q.querySelector('.q-top .chip');
    q.querySelectorAll('ol.opts li').forEach(function (li, k) { var on = (s.sel || []).indexOf(k) >= 0; li.classList.toggle('sel', on); li.setAttribute('aria-checked', on ? 'true' : 'false'); });
    q.classList.toggle('revealed', !!s.done);
    q.classList.remove('full', 'partial', 'zero', 'todo');
    var v = s.done ? score(q) : null;
    if (s.done && v == null) { q.classList.add('todo'); chip.textContent = T.markOf(fmt(pts)); }
    else if (s.done) { var g = grade3(q, v); q.classList.add(g === 'part' ? 'partial' : g); chip.textContent = fmt(v) + ' / ' + fmt(pts); }
    else chip.textContent = T.pt(fmt(pts));
    q.querySelectorAll('.rubric button').forEach(function (b) { b.setAttribute('aria-pressed', s.self != null && !s.auto && parseFloat(b.dataset.r) === s.self ? 'true' : 'false'); b.disabled = !!(run && run.locked); });
    var ta = q.querySelector('textarea.qtext'); if (ta) { if (ta.value !== (s.text || '')) ta.value = s.text || ''; ta.readOnly = !run || !!run.review || !!s.done; }
    var hb = q.querySelector('.qhelp-box'); if (hb) hb.hidden = !(run && run.hints[i]);
    var kd = q.querySelector('.qkey'); if (kd) kd.innerHTML = s.done ? verdict(q, s, v) : '';
  }
  function clearAll() { st = {}; Q.forEach(paint); }

  // ---------- paging through the run ----------
  var page = 0;
  function pages() { return run ? run.list : []; }
  function stats() {
    var ps = pages(), mk = run && run.marking;
    var an = ps.filter(function (q) { return mk ? (q.dataset.kind !== 'open' || S(q).self != null) : answered(q); }).length;
    $('qz-ans').textContent = an; $('qz-ansl').textContent = mk ? T.marked : T.answered;
    $('qz-n').textContent = ps.length; $('qz-k').textContent = ps.length ? page + 1 : 0;
    $('qz-prog').style.width = ps.length ? Math.round(100 * (page + 1) / ps.length) + '%' : '0';
    grid(); updateBack();
  }
  function belowBar(el) { var bar = sec.querySelector('.run-bar'), off = 52 + (bar ? bar.offsetHeight : 0) + 12; jumpTo(el.getBoundingClientRect().top + window.scrollY - off); }
  function show(n, scroll, toQ) {
    var ps = pages(); if (!ps.length) return; var was = ps[page]; qBank(); page = Math.max(0, Math.min(ps.length - 1, n));
    if (run && !run.review && !run.reading) { run.qIdx = page; run.qOn = Date.now(); }
    var cq = ps[page];
    Q.forEach(function (q) { q.classList.toggle('offpage', q !== cq); });
    Object.keys(HEAD).forEach(function (t) { HEAD[t].classList.toggle('offpage', t !== cq.dataset.test || !!run.noHeads); });
    var pg = $('qz-pager');
    if (!pg) { pg = document.createElement('div'); pg.id = 'qz-pager'; pg.className = 'qpager';
      pg.innerHTML = '<button type="button" class="qbtn ghost" id="qz-prev"></button><span id="qz-pos"></span><button type="button" class="qbtn" id="qz-next"></button>';
      pg.querySelector('#qz-prev').onclick = function () { show(page - 1, true); };
      pg.querySelector('#qz-next').onclick = function () { if (!run) return; if (page < pages().length - 1) show(page + 1, true); else if (run.marking) endMarking(); else if (run.review) exitRun(); else finish(false); }; }
    cq.after(pg);
    $('qz-prev').textContent = T.prev; $('qz-pos').textContent = T.qpos(page + 1, ps.length);
    $('qz-prev').disabled = page === 0;
    $('qz-next').textContent = page < ps.length - 1 ? T.next : run.marking ? (run.sim ? T.seeMark : T.seeScore) : run.review ? T.toResults : T.submitQ;
    stats();
    if (scroll) belowBar(toQ || (was && was !== cq && was.dataset.test === cq.dataset.test) ? cq : $('qz-grid'));
  }
  function grid() {
    var g = $('qz-grid'); if (!g) return; var ps = pages();
    if (g.children.length !== ps.length || g.dataset.rid !== String(run && run.t0)) { g.innerHTML = ''; g.dataset.rid = String(run && run.t0);
      ps.forEach(function (q, k) { var b = document.createElement('button'); b.type = 'button'; b.textContent = k + 1; b.onclick = function () { show(k, true, true); }; g.appendChild(b); }); }
    ps.forEach(function (q, k) { var b = g.children[k];
      b.className = (k === page ? 'on ' : '') + (q.classList.contains('full') ? 'g-full' : q.classList.contains('partial') ? 'g-part' : q.classList.contains('zero') ? 'g-zero' : answered(q) ? 'g-ans' : '');
      b.title = num(q) + ': ' + ((q.querySelector('.q-topic') || {}).textContent || ''); });
  }
  document.addEventListener('keydown', function (e) {
    if (!run || !document.body.classList.contains('view-quiz') || /input|textarea|select/i.test(e.target.tagName)) return;
    if (e.key === 'ArrowRight') show(page + 1, true); else if (e.key === 'ArrowLeft') show(page - 1, true);
  });
  function modeTag() {
    var mt = $('qz-modetag');
    mt.textContent = run.marking ? T.markTag : run.review ? T.keyTag : run.mode === 'exam' ? T.exam(run.mins) : T.study;
    mt.className = 'rb-mode ' + (run.review ? 'review' : run.mode);
    $('qz-exit').textContent = run.review && !run.marking ? T.toResults : T.exit;
    $('qz-submit').textContent = run.marking ? (run.sim ? T.seeMark : T.seeScore) : T.submit;
  }

  // ---------- timer ----------
  var tick = null;
  var QMIN = 20, RMIN = 20;   // minutes a case question gets, and the reading of a whole case before question 1 (Daniel); past them the clock keeps running as overtime
  function stopTimer() { clearInterval(tick); tick = null; var qe = $('qz-qtimer'), rb = $('qz-readdone'); if (qe) qe.hidden = true; if (rb) rb.hidden = true; }
  function endReading() {   // "Start answering", or the first keystroke in an answer: question 1's clock starts
    if (!run || !run.reading) return; run.readMs = Date.now() - run.t0; run.reading = false;
    if (!run.review) { run.qIdx = page; run.qOn = Date.now(); }
    var rb = $('qz-readdone'); if (rb) rb.hidden = true;
  }
  function clock(ms) { var t = Math.floor(ms / 1000), m = Math.floor(t / 60), sx = t % 60; return (m < 10 ? '0' : '') + m + ':' + (sx < 10 ? '0' : '') + sx; }
  function qBank() {   // add the time since the last tick to the question on screen
    if (!run || run.review || run.reading || run.qIdx == null) return; var now = Date.now();
    run.qt[run.qIdx] = (run.qt[run.qIdx] || 0) + (now - run.qOn); run.qOn = now;
  }
  function qSpent(k) { return (run.qt[k] || 0) + (k === run.qIdx && !run.review ? Date.now() - run.qOn : 0); }
  function startTimer() {
    var el = $('qz-timer'), qe = $('qz-qtimer'), rb = $('qz-readdone'); stopTimer(); el.hidden = !(run && !run.review);
    el.dataset.l = T.tTotal;
    if (el.hidden) return;
    if (rb) { rb.textContent = T.readDone; rb.hidden = !run.reading; rb.onclick = endReading; }
    var timed = run.mode === 'exam' && run.mins, end = run.t0 + run.mins * 60 * 1000, me = run;
    function paintT() { if (run !== me || run.review) { stopTimer(); return; }
      if (qe) { var cq = pages()[page], rd = run.reading, open = rd || (cq && cq.dataset.kind === 'open'); qe.hidden = !open; qe.dataset.l = rd ? T.tRead : T.tQ;
        if (open) { var left = rd ? RMIN * 60000 - (Date.now() - run.t0) : QMIN * 60000 - qSpent(page), over = left < 0;
          qe.textContent = over ? '+' + clock(-left) : clock(left + 999);   // red and a plus sign: overtime, no words (Daniel)
          qe.classList.toggle('over', over); qe.classList.toggle('low', !over && left < 3 * 60000); } }
      if (!timed) { el.textContent = clock(Date.now() - run.t0); el.classList.remove('low'); return; }
      var r = Math.max(0, end - Date.now());
      el.textContent = clock(r + 999); el.classList.toggle('low', r < Math.min(5 * 60 * 1000, run.mins * 60 * 1000 / 4));
      if (r <= 0) { stopTimer(); finish(true); } }
    paintT(); tick = setInterval(paintT, 500);
  }
  function qTimes(list, qt, rd) {   // the results line: the reading, then minutes per written question, overtime in red
    var c = [];
    if (rd) { var ro = rd - RMIN * 60000; c.push('<span class="qt-c' + (ro > 0 ? ' over' : '') + '"><b>' + T.tRead + '</b> ' + mmss(Math.round(rd / 1000)) + (ro > 0 ? ' (+' + mmss(Math.round(ro / 1000)) + ')' : '') + '</span>'); }
    list.forEach(function (q, k) { if (q.dataset.kind !== 'open' || !qt || (qt[k] || 0) < 1000) return; var ms = qt[k], ov = ms - QMIN * 60000;
      c.push('<span class="qt-c' + (ov > 0 ? ' over' : '') + '"><b>' + num(q) + '</b> ' + mmss(Math.round(ms / 1000)) + (ov > 0 ? ' (+' + mmss(Math.round(ov / 1000)) + ')' : '') + '</span>'); });
    return c.length ? '<div class="qt-row"><span class="qt-h">' + T.tPerQ + '</span>' + c.join('') + '</div>' : '';
  }

  // ---------- the question pool ----------
  // the chosen case (or bank) narrows the pool to its questions; each filter group narrows it further, none chosen = no filter
  function typeOf(q) { return q.dataset.kind === 'open' ? 'open' : 'mc'; }
  function pool(c) { c = c || cfg; return Q.filter(function (q) {
    if (c.cs && q.dataset.test !== c.cs) return false;
    if (c.types.length && c.types.indexOf(typeOf(q)) < 0) return false;
    if (c.units.length && c.units.indexOf(q.dataset.unit) < 0) return false;
    if (c.only.length) { var h = hist[q.dataset.key];
      if (!((c.only.indexOf('wrong') >= 0 && h && h.last && h.last !== 'full') || (c.only.indexOf('fresh') >= 0 && !h))) return false; }
    return true; }); }
  function with_(o) { var c = JSON.parse(JSON.stringify(cfg)); for (var k in o) c[k] = o[k]; return c; }
  function runSize(p) { return cfg.n === 'all' ? p.length : Math.min(p.length, parseInt(cfg.n, 10)); }
  function isCase(t) { return !!(HEAD[t] && HEAD[t].querySelector('details.case-st')); }   // a case statement: not one of the question banks
  function filtered(c) { c = c || cfg; return c.types.length === 1 || c.units.length > 0 || c.only.length > 0; }
  function whole(c) { c = c || cfg; return !!(c.cs && isCase(c.cs) && !filtered(c)); }   // a case with no filter runs whole, in order
  function shortName(t) { var n = nameOf(t), k = n.indexOf(':'); return k > 0 ? n.slice(0, k) : n; }
  function label(c) { c = c || cfg;
    var f = [], us = ALLU.filter(function (u) { return c.units.indexOf(u) >= 0; }), o = c.only;
    if (c.types.length === 1) f.push((c.types[0] === 'open' ? T.tOpen : T.tMc).toLowerCase());
    if (us.length) f.push(T.units(us));
    return (c.cs ? shortName(c.cs) : T.everything) + (f.length ? ': ' + f.join(', ') : '') + (o.length > 1 ? T.onlyB : o[0] === 'wrong' ? T.onlyW : o[0] === 'fresh' ? T.onlyF : ''); }

  // ---------- runs ----------
  function startRun(list, lab, opt) {
    if (!list.length) return false;
    opt = opt || {}; var md = opt.mode || cfg.mode;
    stopTimer();
    run = { list: list, mode: md, mins: opt.mins != null ? opt.mins : (md === 'exam' ? cfg.mins : 0), label: lab, t0: Date.now(), hints: {}, review: false, marking: false, qt: {}, qIdx: null, qOn: Date.now(), readMs: 0,
            sim: opt.sim || 0, cb: opt.cb || null, noHeads: !!opt.noHeads, cs: opt.cs || '', locked: false };
    last = null; clearAll();
    Q.forEach(function (q) { q.classList.toggle('hide', list.indexOf(q) < 0); });
    var tests = {}; list.forEach(function (q) { tests[q.dataset.test] = 1; });
    Object.keys(HEAD).forEach(function (t) { HEAD[t].classList.toggle('hide', !tests[t] || run.noHeads); });
    sec.classList.remove('home-on', 'reviewing', 'marking'); sec.classList.toggle('exam', md === 'exam'); sec.classList.toggle('sim', !!run.sim);
    $('qz-label').textContent = lab; modeTag();
    run.reading = !!(run.cs && isCase(run.cs));
    page = 0; show(0, false); startTimer(); belowBar($('qz-grid'));
    return true;
  }
  function startFromSetup() {
    if (whole()) return startRun(caseList(cfg.cs), T.caseL(nameOf(cfg.cs)), { cs: cfg.cs });
    if (!cfg.cs && !filtered()) {   // nothing chosen: a whole case picked at random, as in the exam (Daniel)
      var cs = Object.keys(HEAD).filter(isCase), t = cs[Math.floor(Math.random() * cs.length)];
      return startRun(caseList(t), T.caseL(nameOf(t)), { cs: t });
    }
    var p = pool(); if (!p.length) return false;
    if (cfg.order === 'shuffle') p = shuffle(p);
    return startRun(p.slice(0, runSize(p)), label());
  }
  function tally(list, snap) {
    var r = { sc: 0, mx: 0, f: 0, p: 0, z: 0, td: 0, n: list.length, by: {} };
    list.forEach(function (q) { var pts = ptsOf(q), v = score(q, snap ? snap[q.dataset.i] || {} : null), u = q.dataset.unit || '', b = r.by[u] || (r.by[u] = { sc: 0, mx: 0 });
      r.mx += pts; b.mx += pts; if (v == null) { r.td++; return; } r.sc += v; b.sc += v; var g = grade3(q, v); if (g === 'full') r.f++; else if (g === 'part') r.p++; else r.z++; });
    r.pct = r.mx ? Math.max(0, Math.round(100 * r.sc / r.mx)) : 0; return r;
  }
  function finish(forced) {
    if (!run || run.review) return;
    var blank = run.list.filter(function (q) { return !answered(q); }).length;
    if (!forced && blank && !confirm(T.blankQ(blank))) return;
    endReading(); qBank(); run.qIdx = null; stopTimer(); run.dur = Math.round((Date.now() - run.t0) / 1000);
    run.list.forEach(function (q) { var s = S(q); s.done = true;
      if (q.dataset.kind === 'open' && s.self == null && !(s.text && s.text.trim())) { s.self = 0; s.auto = true; } });
    run.review = true; $('qz-timer').hidden = true;
    var todo = run.list.filter(function (q) { return q.dataset.kind === 'open' && S(q).self == null; });
    run.list.forEach(paint);
    if (todo.length) {   // written answers to mark against the model answer before the score exists
      run.marking = true; sec.classList.add('marking'); sec.classList.remove('exam');
      $('qz-label').textContent = T.markLabel(run.label); modeTag();
      show(run.list.indexOf(todo[0]), false); belowBar($('qz-grid')); return;
    }
    done();
  }
  function endMarking() {
    if (!run || !run.marking) return;
    var todo = run.list.filter(function (q) { return q.dataset.kind === 'open' && S(q).self == null; });
    if (todo.length && !confirm(T.unmarkedQ(todo.length))) { show(run.list.indexOf(todo[0]), true, true); return; }
    todo.forEach(function (q) { S(q).self = 0; });
    run.marking = false; sec.classList.remove('marking'); done();
  }
  function snapOf(list) { var o = {}; list.forEach(function (q) { var i = q.dataset.i; if (st[i]) o[i] = JSON.parse(JSON.stringify(st[i])); }); return o; }
  function commit(list, snap) {   // per-question history: only when a run (or a whole simulation) is submitted
    var res = {};
    list.forEach(function (q) { var v = score(q, snap ? snap[q.dataset.i] || {} : null); if (v == null) return;
      var k = q.dataset.key, h = hist[k] || (hist[k] = { tries: 0, right: 0 }), g = grade3(q, v);
      h.tries++; if (g === 'full') h.right++; h.last = g; h.at = Date.now(); res[q.dataset.i] = g; });
    return res;
  }
  function done() {
    run.list.forEach(paint);
    var r = tally(run.list), dur = run.dur || Math.round((Date.now() - run.t0) / 1000);
    if (run.sim) { var cb = run.cb, out = { r: r, list: run.list, snap: snapOf(run.list), dur: dur, qt: run.qt, rd: run.readMs }; run = null; sec.classList.remove('sim', 'marking', 'reviewing'); if (cb) cb(out); return; }
    var res = commit(run.list);
    runs.push({ t: run.label, pct: r.pct, sc: Math.round(Math.max(0, r.sc) * 100) / 100, mx: r.mx, n: run.list.length, f: r.f, mode: run.mode, mins: run.mins, dur: dur, at: Date.now() });
    saveHist();
    last = { r: r, label: run.label, list: run.list, dur: dur, hints: Object.keys(run.hints).length, mode: run.mode, mins: run.mins, idx: runs.length - 1, res: res, cs: run.cs, qt: run.qt, rd: run.readMs };
    run = null; goHome();
  }
  function rescore(q) {   // a mark changed while reviewing the run just submitted
    var r = tally(last.list); last.r = r; var e = runs[last.idx];
    if (e) { e.pct = r.pct; e.sc = Math.round(Math.max(0, r.sc) * 100) / 100; e.f = r.f; }
    var h = hist[q.dataset.key], od = last.res[q.dataset.i], nw = grade3(q, score(q));
    if (h && od && od !== nw) { if (od === 'full') h.right--; if (nw === 'full') h.right++; h.last = nw; last.res[q.dataset.i] = nw; }
    saveHist();
  }
  function reviewList(list, lab, opt) {
    opt = opt || {};
    if (opt.snap) st = JSON.parse(JSON.stringify(opt.snap));
    run = { list: list, mode: 'study', mins: 0, label: lab, t0: Date.now(), hints: {}, review: true, marking: false, sim: 0, cb: null, noHeads: !!opt.noHeads, cs: '', locked: !!opt.locked };
    Q.forEach(function (q) { q.classList.toggle('hide', list.indexOf(q) < 0); });
    Object.keys(HEAD).forEach(function (t) { HEAD[t].classList.toggle('hide', !list.some(function (q) { return q.dataset.test === t; }) || run.noHeads); });
    sec.classList.remove('home-on', 'exam', 'marking', 'sim'); sec.classList.add('reviewing');
    $('qz-label').textContent = T.reviewing(lab); modeTag(); list.forEach(paint);
    page = 0; show(0, false); startTimer(); belowBar($('qz-grid'));
  }
  function review() { if (last) reviewList(last.list, last.label); }
  function exitRun() {
    if (!run || run.marking) return;
    if (run.sim) { if (!confirm(T.simExitQ)) return; abortSim(); return; }
    if (!run.review && pages().some(answered) && !confirm(T.exitQ)) return;
    var wasReview = run.review; stopTimer(); run = null; if (!wasReview) { last = null; clearAll(); } goHome();
  }

  // ---------- setup screen, results and progress ----------
  function chip(g, v, lab, on, n) { return '<button type="button" class="qs-chip' + (on ? ' on' : '') + '" data-g="' + g + '" data-v="' + v + '" aria-pressed="' + on + '">' + lab + (n != null ? ' <small>' + n + '</small>' : '') + '</button>'; }
  function cls(p) { return p >= 70 ? 'good' : p >= 50 ? 'mid' : 'bad'; }
  function bars(by) { return '<div class="qh-bd">' + Object.keys(by).sort(function (a, b) { return a - b; }).map(function (u) { var b = by[u], p = b.mx ? Math.max(0, Math.round(100 * b.sc / b.mx)) : 0;
    return '<div><span>' + esc(uname(u)) + '</span><b>' + p + '%</b><i><b style="width:' + p + '%"></b></i></div>'; }).join('') + '</div>'; }
  // a case-book entry per case (and per question bank), same fields in the same order: name and subtitle; sector, type, time, points;
  // the briefing; the key question; the question count. The texts come from the test head (build.py, from each case's card)
  var filtOpen = false;
  function cap(x) { return x.replace(/^([¿¡«“"]?)(.)/, function (_, a, b) { return a + b.toUpperCase(); }); }
  function caseCard(t) {
    var hd = HEAD[t], d = hd.dataset, nm = nameOf(t), k = nm.indexOf(':'), L = caseList(t), on = cfg.cs === t, c = isCase(t);
    var pts = L.reduce(function (a, q) { return a + ptsOf(q); }, 0), bd = c && hd.querySelector('.case-badge');
    var tags = [d.sector, d.mins ? (+d.mins >= 120 ? +d.mins / 60 + ' h' : d.mins + ' min') : '', kindOf(t) === 'sheet' ? T.ptEach : T.ptsL(fmt(pts))].filter(Boolean);
    return '<button type="button" class="qs-card' + (on ? ' on' : '') + '" data-cs="' + t + '" aria-pressed="' + on + '">' +
      (d.ctype ? '<span class="qc-type">' + esc(d.ctype) + '</span>' : '') +
      '<span class="qc-name"><b>' + esc(k > 0 ? nm.slice(0, k) : nm) + '</b>' + (k > 0 ? '<span>' + esc(cap(nm.slice(k + 1).trim())) + '</span>' : '') + '</span>' +
      '<span class="qc-tags">' + tags.map(function (x) { return '<span>' + esc(x) + '</span>'; }).join('') + '</span>' +
      '<span class="qc-brief">' + esc(d.brief || '') + '</span>' +
      '<span class="qc-ask">' + (d.ask ? '<b>' + T.ask + '</b> ' + esc(d.ask) : '') + '</span>' +
      '<span class="qc-foot"><span>' + T.nq(L.length) + '</span>' + (bd ? bd.outerHTML : '') + '</span></button>';
  }
  function renderHome() {
    var h = '', od = $('qz-home').querySelector('.qs-filt'); if (od) filtOpen = od.open;   // the filters stay open or closed across re-renders
    if (last) { var r = last.r;
      h += '<div class="qh-result" id="qz-result"><h3>' + T.resH + esc(last.label) + '</h3><span class="big">' + r.pct + '%</span>' + T.ptsOf(fmt(Math.max(0, r.sc)), fmt(r.mx)) +
        '<div class="meta">' + T.resMeta(r, mmss(last.dur), last.hints) + '</div>' + qTimes(last.list, last.qt, last.rd) + bars(r.by) +
        '<div class="row"><button type="button" class="qbtn" data-act="review">' + T.bReview + '</button>' + (r.f < last.list.length ? '<button type="button" class="qbtn ghost" data-act="missed">' + T.bMissed + '</button>' : '') +
        '<button type="button" class="qbtn ghost" data-act="again">' + T.bAgain + '</button><button type="button" class="qbtn ghost" data-act="new">' + T.bNew + '</button></div></div>'; }
    var wh = whole(), any = filtered(), p = pool(), n = wh ? caseList(cfg.cs).length : runSize(p), nf = cfg.types.length + cfg.units.length + cfg.only.length;
    var ids = Object.keys(HEAD), cases = ids.filter(isCase), banks = ids.filter(function (t) { return !isCase(t); });
    var mix = !cfg.cs && !any, start = wh ? T.startCase(n) : mix ? T.startRand : T.startB(n), sum = wh ? T.caseL(nameOf(cfg.cs)) : mix ? '' : label();
    var row = function (lab, x) { return '<div class="qs-row"><span class="qs-lab">' + lab + '</span>' + x + '</div>'; };
    // the Start bar sits at the top of the panel, under the three steps, not pinned (Daniel)
    var goBar = '<div class="qs-go"><button type="button" class="qbtn qs-start"' + (n ? '' : ' disabled') + '>' + start + '</button>' + (sum ? ' <span class="qs-sum">' + esc(sum) + '</span>' : '') +
      (n ? '' : '<p class="qs-note">' + T.noMatch + (cfg.only.indexOf('wrong') >= 0 ? T.noWrong : '') + '</p>') + '</div>';
    h += '<div class="qs-panel' + (wh ? ' qs-whole' : '') + '"><h3 class="qs-title">' + T.setH + '</h3><ol class="qs-how">' + T.how.map(function (x) { return '<li>' + x + '</li>'; }).join('') + '</ol>' + goBar +
      '<p class="qh-sub">' + T.s1 + '</p><div class="qs-cards">' + cases.map(caseCard).join('') + '</div>' +
      (banks.length ? '<p class="qh-sub">' + T.sBanks + '</p><div class="qs-cards qs-banks">' + banks.map(caseCard).join('') + '</div>' : '') +
      '<details class="qs-filt"' + (filtOpen ? ' open' : '') + '><summary>' + T.filt + (nf ? ' <small>' + nf + '</small>' : '') + '</summary>' +
        row(T.lType, [['mc', T.tMc], ['open', T.tOpen]].map(function (x) { return chip('types', x[0], x[1], cfg.types.indexOf(x[0]) >= 0, pool(with_({ types: [x[0]] })).length); }).join('')) +
        row(T.lUnit, ALLU.map(function (u) { var k = pool(with_({ units: [u] })).length, on = cfg.units.indexOf(u) >= 0; return k || on ? chip('units', u, esc(TOPN[u]), on, k) : ''; }).join('')) +
        row(T.lOnly, [['wrong', T.oWrong], ['fresh', T.oFresh]].map(function (x) { return chip('only', x[0], x[1], cfg.only.indexOf(x[0]) >= 0, pool(with_({ only: [x[0]] })).length); }).join('')) +
      '</details>' +
      '<p class="qh-sub">' + T.s2 + '</p>' + row(T.lMode, chip('mode', 'study', T.mStudy, cfg.mode === 'study') + chip('mode', 'exam', T.mExam, cfg.mode === 'exam')) +
      (wh || mix ? (wh ? '<p class="qs-note qs-wnote">' + T.wholeNote(n) + '</p>' : '') :
        row(T.lSize, ['10', '20', '30', 'all'].map(function (v) { return chip('n', v, v === 'all' ? T.all : T.qn(v), cfg.n === v); }).join('')) +
        row(T.lOrder, chip('order', 'shuffle', T.shuffled, cfg.order === 'shuffle') + chip('order', 'set', T.inOrder, cfg.order === 'set'))) +
      (cfg.mode === 'exam' ? row(T.lTimer, [10, 15, 30, 45, 60, 90, 180, 0].map(function (m) { return chip('mins', m, m >= 120 ? m / 60 + ' h' : m ? m + ' min' : T.noTimer, cfg.mins === m); }).join('')) : '') +
      '</div>' +
      '<div class="qs-fin"><span>' + T.finBox + '</span><button type="button" class="qbtn qs-final" data-act="final">' + T.finGo + '</button></div>';
    h += dash();
    // a click re-renders the setup: keep the keyboard focus on the same card or chip
    var home = $('qz-home'), ae = document.activeElement;
    var fq = ae && home.contains(ae) && ae.dataset ? (ae.dataset.cs ? '.qs-card[data-cs="' + ae.dataset.cs + '"]' : ae.dataset.g ? '.qs-chip[data-g="' + ae.dataset.g + '"][data-v="' + ae.dataset.v + '"]' : '') : '';
    home.innerHTML = h;
    if (fq) { var fe = home.querySelector(fq); if (fe) try { fe.focus({ preventScroll: true }); } catch (e) {} }
    home.querySelectorAll('.qs-card').forEach(function (b) { b.onclick = function () { var t = b.dataset.cs; cfg.cs = cfg.cs === t ? '' : t; renderHome(); }; });
    home.querySelectorAll('.qs-chip').forEach(function (b) { b.onclick = function () { var g = b.dataset.g, v = b.dataset.v;
      if (g === 'types' || g === 'units' || g === 'only') { var arr = cfg[g], i = arr.indexOf(v); if (i >= 0) arr.splice(i, 1); else arr.push(v); }
      else if (g === 'mins') cfg.mins = parseInt(v, 10); else cfg[g] = v;
      saveCfg(); renderHome(); }; });
    var fd = home.querySelector('.qs-filt'); fd.addEventListener('toggle', function () { filtOpen = fd.open; });
    home.querySelector('.qs-start').onclick = startFromSetup;
    var clr = home.querySelector('#qd-clear'); if (clr) clr.onclick = function () { if (confirm(T.clearQ)) { runs = []; hist = {}; saveHist(); renderHome(); } };
    home.querySelectorAll('[data-retry]').forEach(function (b) { b.onclick = function () { var ks = b.dataset.retry.split('\n'); startRun(Q.filter(function (q) { return ks.indexOf(q.dataset.key) >= 0; }), T.missL); }; });
    home.querySelectorAll('[data-act]').forEach(function (b) { b.onclick = function () { var a = b.dataset.act;
      if (a === 'final') { openFinal(); return; }
      if (!last) return;
      if (a === 'review') review();
      else if (a === 'missed') { var L = last.list.filter(function (q) { var v = score(q); return v == null || v < ptsOf(q) - 1e-9; }); startRun(L, T.retryL(last.label), { mode: last.mode, mins: last.mins }); }
      else if (a === 'again') startRun(last.list.slice(), last.label, { mode: last.mode, mins: last.mins, cs: last.cs });
      else { last = null; run = null; clearAll(); renderHome(); jumpTo(sec.getBoundingClientRect().top + window.scrollY - 64); } }; });
  }
  function dash() {
    var ks = Object.keys(hist), mast = ks.filter(function (k) { return hist[k].last === 'full'; }).length, wrong = ks.length - mast;
    var avg = runs.length ? Math.round(runs.reduce(function (a, r) { return a + r.pct; }, 0) / runs.length) : 0;
    var best = runs.length ? Math.max.apply(null, runs.map(function (r) { return r.pct; })) : 0;
    var vals = [runs.length, runs.length ? avg + '%' : '–', runs.length ? best + '%' : '–', mast + ' / ' + Q.length, wrong];
    var h = '<p class="qh-sub" id="qz-progress">' + T.progH + '</p><div class="qd-tiles">' + T.tiles.map(function (t, i) { return '<div class="qd-tile"><span>' + t + '</span><b>' + vals[i] + '</b></div>'; }).join('') + '</div>';
    var worst = Q.filter(function (q) { var x = hist[q.dataset.key]; return x && x.tries > x.right; }).sort(function (a, b) { var A = hist[a.dataset.key], B = hist[b.dataset.key]; return (B.tries - B.right) - (A.tries - A.right) || (B.at || 0) - (A.at || 0); }).slice(0, 8);
    if (worst.length) h += '<p class="qh-sub">' + T.missH + '</p><ul class="qm-list">' + worst.map(function (q) { var x = hist[q.dataset.key]; return '<li><b>' + esc(num(q)) + '</b> ' + esc((q.querySelector('.q-topic') || {}).textContent || '') + ' <i>' + esc(nameOf(q.dataset.test)) + '</i><span>' + T.missN(x.tries - x.right, x.tries) + '</span></li>'; }).join('') +
      '</ul><button type="button" class="qbtn ghost qm-retry" data-retry="' + esc(worst.map(function (q) { return q.dataset.key; }).join('\n')) + '">' + T.retryN(worst.length) + '</button>';
    var by = {}; runs.forEach(function (r) { (by[r.t] = by[r.t] || []).push(r); });
    var keys = Object.keys(by);
    if (keys.length) {
      h += '<div class="qd-bars">' + keys.slice(-12).map(function (k) { var rs = by[k], lt = rs[rs.length - 1].pct, bst = Math.max.apply(null, rs.map(function (r) { return r.pct; }));
        return '<div class="qd-row"><span class="qd-name">' + esc(k) + '</span><span class="qd-bar"><i class="qd-best" style="width:' + bst + '%"></i><i class="qd-last ' + cls(lt) + '" style="width:' + lt + '%"></i></span><span class="qd-num">' + lt + '% <small>' + T.best + bst + '%</small></span><span class="qd-dots">' +
          rs.slice(-8).map(function (r) { return '<i class="' + cls(r.pct) + '" title="' + new Date(r.at).toLocaleString() + ': ' + r.pct + '%"></i>'; }).join('') + '</span></div>'; }).join('') + '</div>';
      h += '<details class="qd-runs"><summary>' + T.runsH(runs.length) + '</summary><table><thead><tr>' + T.th.map(function (x) { return '<th>' + x + '</th>'; }).join('') + '</tr></thead><tbody>' +
        runs.slice().reverse().slice(0, 50).map(function (r) { var d = new Date(r.at);
          return '<tr><td>' + d.toLocaleDateString() + ' ' + d.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }) + '</td><td>' + esc(r.t) + '</td><td>' + (r.mode === 'exam' ? T.exam(r.mins) : T.study) + '</td><td class="' + cls(r.pct) + '"><b>' + r.pct + '%</b> (' + fmt(r.sc) + ' / ' + fmt(r.mx) + ')</td><td>' + r.f + ' / ' + r.n + '</td><td>' + mmss(r.dur || 0) + '</td></tr>'; }).join('') +
        '</tbody></table><button type="button" class="qbtn ghost" id="qd-clear">' + T.clear + '</button></details>';
    } else h += '<p class="qd-empty">' + T.empty + '</p>';
    return h;
  }
  function goHome(noScroll) {
    stopTimer(); run = null; $('qz-timer').hidden = true;
    sec.classList.add('home-on'); sec.classList.remove('exam', 'reviewing', 'marking', 'sim');
    renderHome(); renderFinal(); updateBack();
    if (!noScroll) jumpTo(sec.getBoundingClientRect().top + window.scrollY - 64);
  }

  // ---------- help: jump to the theory and back ----------
  var back = document.createElement('button'); back.type = 'button'; back.id = 'qz-back'; back.hidden = true; document.body.appendChild(back);
  function updateBack() { back.hidden = !run || !!run.sim; if (run) back.textContent = T.backTo(page + 1, pages().length); }
  back.onclick = function () { var b = document.querySelector('#view-switch button[data-view="quiz"]'); if (b) b.click(); setTimeout(function () { if (run) show(page, true, true); }, 80); };
  function goTheory(ref) {
    var b = document.querySelector('#view-switch button[data-view="key"]'); if (b) b.click();
    // html has scroll-behavior: smooth, and a smooth scroll is cancelled by the next scroll call: jump instantly, twice (late layout)
    function go() { var el = document.getElementById(ref); if (!el) return; openFolds(el);
      // a chapter's first step: show the chapter title too, unless the chapter's intro would push the step down the screen
      var h = el.previousElementSibling, y = el.getBoundingClientRect().top;
      if (h && h.classList.contains('chapter-h') && y - h.getBoundingClientRect().top < window.innerHeight * 0.3) y = h.getBoundingClientRect().top;
      jumpTo(y + window.scrollY - 70); want = el.getBoundingClientRect().top; }
    // then hold the step in place for 1.5 s while late layout (figures, fonts) moves it, unless the reader scrolls first
    var want = null, until = Date.now() + 1500, quit = false;
    function stop() { quit = true; }
    ['wheel', 'touchstart', 'keydown', 'mousedown'].forEach(function (k) { window.addEventListener(k, stop, { once: true, passive: true }); });
    function hold() { if (quit || Date.now() > until) return; var el = document.getElementById(ref);
      if (el && want != null) { var d = el.getBoundingClientRect().top - want; if (Math.abs(d) > 3) jumpTo(window.scrollY + d); }
      requestAnimationFrame(hold); }
    setTimeout(function () { go(); hold(); }, 120);
  }
  sec.addEventListener('click', function (e) { var a = e.target.closest('a.qref'); if (!a) return; e.preventDefault(); e.stopPropagation(); goTheory(a.getAttribute('href').slice(1)); });

  // ---------- final simulation ----------
  function finalOn() { return document.body.classList.contains('pq-final'); }
  function simCases() { return Object.keys(HEAD).filter(function (t) { return kindOf(t) !== 'sheet' && HEAD[t].querySelector('details.case-st') && caseList(t).length >= 6; }); }
  function pickCase() {
    var all = simCases(), lastCs = sims.length ? sims[sims.length - 1].cs : null, started = null, used = {};
    try { started = localStorage.getItem(KSIML); } catch (e) {}
    sims.forEach(function (r) { used[r.cs] = (used[r.cs] || 0) + 1; });
    var c = all.filter(function (t) { return t !== lastCs && t !== started; }); if (!c.length) c = all.filter(function (t) { return t !== lastCs; }); if (!c.length) c = all;
    var lo = Math.min.apply(null, c.map(function (t) { return used[t] || 0; })); c = c.filter(function (t) { return (used[t] || 0) === lo; });
    return c[Math.floor(Math.random() * c.length)];
  }
  function pickPart1(cs, n) {   // up to 3 theory questions of the cases (different units), the rest from the study sheet (one per tool, spread over the phases)
    var mc = Q.filter(function (q) { return q.dataset.kind !== 'open' && q.dataset.test !== cs; });
    var out = [], us = {}, tools = {}, ph = {};
    shuffle(mc.filter(function (q) { return kindOf(q.dataset.test) !== 'sheet'; })).forEach(function (q) { if (out.length < Math.min(3, n) && !us[q.dataset.unit]) { us[q.dataset.unit] = 1; out.push(q); } });
    var cap = Math.ceil((n - out.length) / 4) + 1;
    shuffle(mc.filter(function (q) { return kindOf(q.dataset.test) === 'sheet'; })).forEach(function (q) { var t = q.dataset.tool, p = q.dataset.phase;
      if (out.length >= n || tools[t] || (ph[p] || 0) >= cap) return; tools[t] = 1; ph[p] = (ph[p] || 0) + 1; out.push(q); });
    shuffle(mc).forEach(function (q) { if (out.length < n && out.indexOf(q) < 0) out.push(q); });
    return shuffle(out);
  }
  function startFinal(o) {
    o = o || {};
    if (F || (run && !run.review)) return false;
    var cs = o.cs && HEAD[o.cs] ? o.cs : pickCase(); if (!cs) return false;
    // the exam is one business case: the simulation is that case, timed, with its theory questions inside it
    F = { t0: Date.now(), cs: cs, m2: o.mins2 != null ? o.mins2 : 180, p2: null };
    try { localStorage.setItem(KSIML, cs); } catch (e) {}
    simMsg = ''; lastSim = null;
    showQuiz(); document.body.classList.add('pq-final');
    return startRun(caseList(cs), T.simP2(nameOf(cs)), { mode: 'exam', mins: F.m2, sim: 2, cs: cs, cb: part2Done });
  }
  function part2Done(r) {
    if (!F) return; F.p2 = r;
    var b = r.r;
    F.g = b.mx ? Math.round(100 * Math.max(0, b.sc) / b.mx) / 10 : 0; F.dur = Math.round((Date.now() - F.t0) / 1000);
    commit(r.list, r.snap); saveHist();
    sims.push({ at: Date.now(), g: F.g, p2: b.pct, cs: F.cs, name: nameOf(F.cs), dur: F.dur }); put(KSIM, sims.slice(-50));
    lastSim = F; F = null; clearAll(); goHome();
  }
  function abortSim(quiet) { F = null; stopTimer(); run = null; clearAll(); simMsg = T.cancelled; goHome(!!quiet); }
  function merge(a, b) { var o = {}; [a, b].forEach(function (x) { Object.keys(x).forEach(function (u) { var t = o[u] || (o[u] = { sc: 0, mx: 0 }); t.sc += x[u].sc; t.mx += x[u].mx; }); }); return o; }
  function renderFinal() {
    var box = $('fs-home'); if (!box) return;
    var h = '<p class="fs-back"><button type="button" class="qs-link" data-f="bank">' + T.toBank + '</button></p><h1>' + T.fsH + '</h1><p class="lede">' + T.fsLede + '</p>';
    if (simMsg) h += '<p class="fs-msg">' + simMsg + '</p>';
    if (lastSim) { var b = lastSim.p2;
      h += '<div class="qh-result" id="fs-result"><h3>' + esc(T.fsDone(nameOf(lastSim.cs))) + '</h3><span class="fs-grade">' + lastSim.g.toFixed(1) + ' / 10</span>' +
        '<div class="meta">' + T.fsMeta({ sc: fmt(Math.max(0, b.r.sc)), mx: fmt(b.r.mx), pct: b.r.pct, t: mmss(b.dur) }) + '</div>' + qTimes(b.list, b.qt, b.rd) +
        bars(b.r.by) +
        '<div class="row"><button type="button" class="qbtn" data-f="r2">' + T.fsR2 + '</button><button type="button" class="qbtn ghost" data-f="start">' + T.fsNew + '</button></div></div>'; }
    h += '<div class="fs-parts one">' +
      '<div class="fs-part"><span class="t">' + T.p2t + '</span><h3>' + T.p2h + '</h3><ul>' + T.p2.map(function (x) { return '<li>' + x + '</li>'; }).join('') + '</ul></div></div>' +
      '<button type="button" class="qbtn fs-start" data-f="start">' + T.fsStart + '</button><p class="fs-note">' + T.fsNote + '</p>';
    if (sims.length) h += '<p class="qh-sub">' + T.fsHist + '</p><table class="fs-table"><thead><tr>' + T.fsTh.map(function (x) { return '<th>' + x + '</th>'; }).join('') + '</tr></thead><tbody>' +
      sims.slice().reverse().slice(0, 30).map(function (r) { var d = new Date(r.at);
        return '<tr><td>' + d.toLocaleDateString() + ' ' + d.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }) + '</td><td class="' + cls(r.g * 10) + '"><b>' + r.g.toFixed(1) + '</b></td><td>' + esc(HEAD[r.cs] ? nameOf(r.cs) : (r.name || r.cs)) + ': ' + r.p2 + '%</td><td>' + mmss(r.dur) + '</td></tr>'; }).join('') + '</tbody></table>';
    box.innerHTML = h;
    box.querySelectorAll('[data-f]').forEach(function (b) { b.onclick = function () { var f = b.dataset.f;
      if (f === 'bank') closeFinal();
      else if (f === 'start') startFinal();
      else if (f === 'r2' && lastSim) reviewList(lastSim.p2.list, T.simP2(nameOf(lastSim.cs)), { snap: lastSim.p2.snap, locked: true }); }; });
  }
  // the final simulation as a page of its own (route /practice/final/); returns false when the user chooses to stay
  function setFinal(on) {
    on = !!on;
    if (on === finalOn()) { if (!run) renderFinal(); return true; }
    if (F && !on) { if (!confirm(T.simExitQ)) return false; F = null; stopTimer(); run = null; clearAll(); simMsg = T.cancelled; }
    if (on && run && !run.review) { if (pages().some(answered) && !confirm(T.exitQ)) return false; last = null; clearAll(); }
    run = null; if (!on) simMsg = '';
    document.body.classList.toggle('pq-final', on); goHome(true);
    return true;
  }
  function showQuiz() { var qb = document.querySelector('#view-switch button[data-view="quiz"]'); if (qb && !document.body.classList.contains('view-quiz')) qb.click(); }
  function openFinal() { if (F) { showQuiz(); return; } if (setFinal(true)) { showQuiz(); jumpTo(0); } }
  function closeFinal() { if (setFinal(false)) jumpTo(0); }
  window.__codeFinal = setFinal;
  window.__codeGuard = function (r) { if (!F || r === 'practice/final') return true; if (!confirm(T.simExitQ)) return false; abortSim(true); return true; };
  // switching view in the middle of a simulation cancels it (after asking)
  var vs = $('view-switch');
  if (vs) vs.addEventListener('click', function (e) { var b = e.target.closest('button[data-view]'); if (!b || !F || b.dataset.view === 'quiz') return;
    if (!confirm(T.simExitQ)) { e.stopImmediatePropagation(); e.preventDefault(); return; } abortSim(true); }, true);
  // leaving Practice also leaves the simulation page (nothing runs there by then): the Practice button always opens the bank
  new MutationObserver(function () { var c = document.body.classList; if (c.contains('pq-final') && !c.contains('view-quiz') && !F) c.remove('pq-final'); })
    .observe(document.body, { attributes: true, attributeFilter: ['class'] });
  // the landing card's "go to the final simulation" link sits inside the Practice card: catch it before the card's own link
  document.addEventListener('click', function (e) { var f = e.target.closest && e.target.closest('.lc-fin'); if (!f) return; e.preventDefault(); e.stopPropagation(); openFinal(); }, true);

  // ---------- sidebar and run bar ----------
  $('qz-exit').addEventListener('click', exitRun);
  $('qz-submit').addEventListener('click', function () { if (run && run.marking) endMarking(); else finish(false); });
  ['qz-toc-home', 'qz-toc-dash'].forEach(function (id) { var a = $(id); if (a) a.addEventListener('click', function (e) { e.preventDefault(); e.stopPropagation(); showQuiz();
    if (run && !run.review) { show(page, true, true); return; }
    if (finalOn()) { if (!setFinal(false)) return; } else if (run) goHome(true);
    var d = id === 'qz-toc-dash' ? $('qz-progress') : sec; jumpTo(d.getBoundingClientRect().top + window.scrollY - (id === 'qz-toc-dash' ? 90 : 64)); }); });
  var tf = $('qz-toc-final'); if (tf) tf.addEventListener('click', function (e) { e.preventDefault(); e.stopPropagation(); if (run && run.sim) { showQuiz(); show(page, true, true); return; } openFinal(); });
  document.querySelectorAll('a.qz-case-link').forEach(function (a) { a.addEventListener('click', function (e) {
    e.preventDefault(); e.stopPropagation(); var t = a.dataset.case; if (!HEAD[t]) return;
    if (F) { if (!confirm(T.simExitQ)) return; F = null; simMsg = ''; }
    else if (run && !run.review && pages().some(answered) && !confirm(T.exitQ)) return;
    document.body.classList.remove('pq-final'); showQuiz();
    startRun(caseList(t), T.caseL(nameOf(t)), { cs: t }); }); });

  // hooks for build/test_page.py
  window.__bank = { state: function () { return { run: run && { n: run.list.length, page: page, mode: run.mode, review: run.review, marking: run.marking, sim: run.sim, hints: Object.keys(run.hints).length, mins: run.mins,
                      keys: run.list.map(function (q) { return q.dataset.key; }) }, last: last && { pct: last.r.pct, n: last.list.length, hints: last.hints, label: last.label }, answers: Object.keys(st).length }; },
                    start: startFromSetup, cfg: function (o) { for (var k in o) cfg[k] = o[k]; norm(); saveCfg(); renderHome(); }, setup: function () { return { cs: cfg.cs, whole: whole(), label: label(), n: whole() ? caseList(cfg.cs).length : runSize(pool()) }; }, finish: finish, endMarking: endMarking, show: show };
  window.__final = { start: startFinal, state: function () { return { on: finalOn(), running: !!F, cs: F && F.cs, last: lastSim && { g: lastSim.g, cs: lastSim.cs }, sims: sims.length, msg: simMsg }; }, cases: simCases, pickCase: pickCase };
  if (window.__codeRoute === 'practice/final') document.body.classList.add('pq-final');
  goHome(true);
})();

/* Real URLs for the views. app.js reads ?v= (written by the folder pages and 404.html) or a known path suffix into __codeRoute;
   here the page shows that view, rewrites the address to base + route + '/', pushes a new entry when the view changes and
   switches views on Back and Forward. History is only touched on http(s), never on file://.
   The Spanish edition (es/index.html, served at base + 'es/') works the same way under its own base. */
(function () {
  var sw = document.getElementById('view-switch'); if (!sw) return;
  function clk(v) { var b = sw.querySelector('button[data-view="' + v + '"]'); if (b && !document.body.classList.contains('view-' + v)) b.click(); }
  function fin(on) { if (window.__codeFinal) return window.__codeFinal(on) !== false; document.body.classList.toggle('pq-final', on); return true; }
  var GO = {
    'theory': function () { clk('key'); },
    'framework': function () { clk('frame'); },
    'summary': function () { clk('summary'); },
    'practice': function () { clk('quiz'); fin(false); },
    'practice/final': function () { clk('quiz'); fin(true); }
  };
  function now() { var c = document.body.classList;
    if (c.contains('view-quiz')) return c.contains('pq-final') ? 'practice/final' : 'practice';
    if (c.contains('view-summary')) return 'summary'; if (c.contains('view-frame')) return 'framework'; return 'theory'; }
  function routeOf(el) { var c = el.closest('.cheat'); if (!c) return 'theory';
    return { 'cheat-quiz': el.closest('#fs-home') ? 'practice/final' : 'practice', 'cheat-summary': 'summary', 'cheat-frame': 'framework' }[c.id] || 'theory'; }
  function hashEl() { var h = location.hash; if (h.length < 2) return null; try { return document.getElementById(decodeURIComponent(h.slice(1))); } catch (e) { return null; } }
  var http = /^https?:$/.test(location.protocol), last = null;
  function base() { return window.__codeBase || '/'; }
  function url(r) { return base() + r + '/'; }
  function fromPath() { var p = location.pathname.replace(/[^\/]*\.html?$/, ''), b = base(); var r = p.indexOf(b) === 0 ? p.slice(b.length).replace(/\/+$/, '') : ''; return GO[r] ? r : 'theory'; }
  // the EN/ES pill: open the other edition on the same view and hash (English at base, Spanish at base + 'es/'), without the welcome
  function langHref() {
    var es = /^es/.test(document.documentElement.lang || ''), r = now(), h = location.hash;
    if (http) { var b = base(), ob = es ? b.replace(/es\/$/, '') : b + 'es/'; return ob + r + '/?nointro' + h; }
    return (es ? '../index.html' : 'es/index.html') + '?v=' + r + '&nointro' + h;
  }
  var lk = sw.querySelector('a.vs-lang');
  if (lk) ['mousedown', 'touchstart', 'focus', 'click'].forEach(function (ev) { lk.addEventListener(ev, function () { lk.href = langHref(); }, { passive: true }); });
  function apply(r, keepScroll) { (GO[r] || GO.theory)(); if (!keepScroll) { try { window.scrollTo({ top: 0, behavior: 'instant' }); } catch (e) { window.scrollTo(0, 0); } } }
  function init() {
    var r = window.__codeRoute, t = hashEl();
    if (!r && t) r = routeOf(t);
    if (r && r !== now()) apply(r, !!t);
    last = now(); if (http) history.replaceState({ r: last }, '', url(last) + location.hash);
    new MutationObserver(function () { var n = now(); if (n === last) return; last = n;
      if (http) { var h = hashEl(); history.pushState({ r: n }, '', url(n) + (h && routeOf(h) === n ? location.hash : '')); } })
      .observe(document.body, { attributes: true, attributeFilter: ['class'] });
    window.addEventListener('popstate', function () { var r = fromPath(); if (r === now()) { last = r; return; }
      if (window.__codeGuard && !window.__codeGuard(r)) { if (http) history.pushState({ r: now() }, '', url(now())); last = now(); return; }
      apply(r, false); last = now(); });
    window.__codeRouter = { now: now, url: url, fromPath: fromPath, langHref: langHref };
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', function () { setTimeout(init, 0); }); else setTimeout(init, 0);
})();

/* theory points: one button opens or closes every point of a step */
(function () {
  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('button.pts-all');
    if (!b) return;
    var ds = b.closest('div.pts').querySelectorAll('details.pt');
    var open = !Array.prototype.every.call(ds, function (d) { return d.open; });
    Array.prototype.forEach.call(ds, function (d) { d.open = open; });
    if (!b.dataset.open) b.dataset.open = b.textContent;
    b.textContent = open ? b.dataset.close : b.dataset.open;
  });
})();

/* summary: a card opens a full-screen deck of every card, stepped with arrows, buttons or a swipe */
(function () {
  var ES = document.documentElement.lang === 'es';
  var L = ES ? { prev: 'Anterior', next: 'Siguiente', close: 'Cerrar', open: 'Ver en la teoría', unit: 'Unidad' } : { prev: 'Previous', next: 'Next', close: 'Close', open: 'Open in the theory', unit: 'Unit' };
  var deck, stage, cnt, unit, bar, nav, cards = [], i = 0, uid = 0;
  function build() {
    deck = document.createElement('div'); deck.id = 'sm-deck'; deck.setAttribute('role', 'dialog'); deck.setAttribute('aria-modal', 'true');
    deck.innerHTML = '<div class="dk-top"><span class="dk-unit"></span><span class="dk-n"></span><button type="button" class="dk-x" aria-label="' + L.close + '">×</button></div>' +
      '<button type="button" class="dk-a dk-p" aria-label="' + L.prev + '">‹</button><div class="dk-stage"></div><button type="button" class="dk-a dk-nx" aria-label="' + L.next + '">›</button>' +
      '<div class="dk-bar"><span></span></div><div class="dk-nav"></div>';
    document.body.appendChild(deck);
    nav = deck.querySelector('.dk-nav');
    nav.addEventListener('click', function (e) { var b = e.target.closest('button[data-j]'); if (b) go(+b.dataset.j); });
    deck.addEventListener('mousemove', function (e) { deck.classList.toggle('nv-on', e.clientY > window.innerHeight - 150 || !!e.target.closest('.dk-nav')); });  // the bubble shows near the bottom edge
    stage = deck.querySelector('.dk-stage'); cnt = deck.querySelector('.dk-n'); unit = deck.querySelector('.dk-unit'); bar = deck.querySelector('.dk-bar span');
    deck.querySelector('.dk-x').onclick = close;
    deck.querySelector('.dk-p').onclick = function () { go(i - 1); };
    deck.querySelector('.dk-nx').onclick = function () { go(i + 1); };
    stage.addEventListener('click', function (e) {
      var a = e.target.closest('a.dk-open');
      if (a) { e.preventDefault(); var o = cards[i].querySelector('h4 a'); close(); if (o) o.click(); return; }
      go(i + 1);
    });
    var x0 = null;
    deck.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
    deck.addEventListener('touchend', function (e) { if (x0 === null) return; var dx = e.changedTouches[0].clientX - x0; x0 = null; if (Math.abs(dx) > 40) go(i + (dx < 0 ? 1 : -1)); });
    document.addEventListener('fullscreenchange', function () { if (!document.fullscreenElement && deck.classList.contains('on')) close(); });
  }
  function slide(c) {
    var s = document.createElement('div'); s.className = 'dk-slide' + (c.querySelector('figure') ? '' : ' nofig') + (c.querySelector('ul li, p.sm-rule') ? '' : ' notext') + (c.classList.contains('big') ? ' big' : '') + (c.classList.contains('tex-on') ? ' tex-on' : '');  // a shown example stays shown
    var full = c.querySelector('p.sm-full'); if (full) s.appendChild(full.cloneNode(true));  // an acronym tool's full name, over its title
    var h = c.querySelector('h4').cloneNode(true), a = h.querySelector('a');
    if (a) { a.className = 'dk-open'; a.textContent = L.open + ' ↗'; a.removeAttribute('title'); }
    s.appendChild(h);
    var sub = c.querySelector('p.sm-tsub'); if (sub) s.appendChild(sub.cloneNode(true));
    var tex = c.querySelector('p.sm-tex'); if (tex) s.appendChild(tex.cloneNode(true));
    var f = c.querySelector('.sm-tbody') || c.querySelector('figure');  // a tool brings its how-to page along
    if (f) {  // a copy with its own ids, so arrowheads and gradients resolve inside the deck
      var h = f.outerHTML, ids = [], n = ++uid;
      h.replace(/ id="([^"]+)"/g, function (_, x) { ids.push(x); });
      ids.forEach(function (x) { var y = x + '-dk' + n; h = h.split('id="' + x + '"').join('id="' + y + '"').split('#' + x + ')').join('#' + y + ')').split('#' + x + '"').join('#' + y + '"'); });
      var w = document.createElement('div'); w.innerHTML = h; s.appendChild(w.firstChild);
    }
    var t = document.createElement('div'); t.className = 'dk-text';
    c.querySelectorAll('ul, p.sm-rule').forEach(function (x) { t.appendChild(x.cloneNode(true)); });
    s.appendChild(t);
    return s;
  }
  function go(k) {
    if (k < 0 || k >= cards.length) return;
    i = k; stage.innerHTML = ''; stage.appendChild(slide(cards[i]));
    var u = cards[i].closest('.sm-unit'), uh = u && u.querySelector('h2');
    var cd = cards[i].dataset;
    unit.textContent = uh ? uh.textContent : cd.top ? cd.top : cd.u ? (cd.lab || L.unit) + ' ' + cd.u + ': ' + (cd.us || '') : '';
    cnt.textContent = (i + 1) + ' / ' + cards.length;
    if (window.__smNav) window.__smNav(nav, cards, i);
    bar.style.width = (100 * (i + 1) / cards.length) + '%';
    deck.querySelector('.dk-p').disabled = i === 0; deck.querySelector('.dk-nx').disabled = i === cards.length - 1;
  }
  function open(c) {
    if (!deck) build();
    var box = c.closest('#sm-tools');  // the schemas step among themselves, the unit cards among theirs
    cards = Array.prototype.slice.call(document.querySelectorAll(box ? '#sm-tools .sm-card' : '#cheat-summary .sm-card:not(.tool)'));
    deck.classList.toggle('dk-tools', !!box);
    deck.classList.add('on'); document.documentElement.classList.add('dk-lock');
    go(Math.max(0, cards.indexOf(c)));
    try { if (deck.requestFullscreen) deck.requestFullscreen().catch(function () {}); } catch (e) {}
  }
  function close() {
    deck.classList.remove('on'); document.documentElement.classList.remove('dk-lock');
    if (document.fullscreenElement) { try { document.exitFullscreen(); } catch (e) {} }
    var c = cards[i]; if (!c) return;
    var sh = c.closest('#sm-tools');
    if (sh && window.__smShow) { window.__smShow(c); sh.scrollIntoView({ block: 'center' }); } else c.scrollIntoView({ block: 'center' });
  }
  window.__smDeck = function (c) { open(c); };
  document.addEventListener('click', function (e) {
    var c = e.target.closest && e.target.closest('#cheat-summary .sm-card');
    if (!c || e.target.closest('a')) return;
    open(c);
  });
  document.addEventListener('keydown', function (e) {
    if (!deck || !deck.classList.contains('on')) return;
    var k = e.key;
    if (k === 'ArrowRight' || k === 'PageDown' || k === ' ') { e.preventDefault(); go(i + 1); }
    else if (k === 'ArrowLeft' || k === 'PageUp') { e.preventDefault(); go(i - 1); }
    else if (k === 'Home') { e.preventDefault(); go(0); }
    else if (k === 'End') { e.preventDefault(); go(cards.length - 1); }
    else if (k === 'Escape') { close(); }
  });
})();

/* theory: a click on a part of a schema opens that part's card below it */
(function () {
  document.addEventListener('click', function (e) {
    var g = e.target.closest && e.target.closest('figure.glance g.gk');
    if (!g) return;
    var st = g.closest('.step'); if (!st) return;
    var d = st.querySelector('details.pt[data-gk="' + g.dataset.gk + '"]'); if (!d) return;
    window.openFolds(d);
    st.querySelectorAll('details.pt[open]').forEach(function (x) { if (x !== d) x.open = false; });
    d.open = true;
    d.classList.remove('flash'); void d.offsetWidth; d.classList.add('flash');
    var r = d.getBoundingClientRect();
    if (r.top < 60 || r.bottom > window.innerHeight - 20) d.scrollIntoView({ behavior: 'smooth', block: 'center' });
  });
  /* the intro's schemas door opens the map on its schemas mode */
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[data-map]');
    if (!a) return;
    try { localStorage.setItem('codeMap', a.dataset.map); } catch (x) {}
    setTimeout(function () { if (window.__fw) { window.__fw.ensure(); window.__fw.use(a.dataset.map); } }, 60);
  }, true);
})();

/* framework view: the map bar sits top left, centred on the menu's line (wide screens only) */
(function () {
  function place() {
    var b = document.getElementById('fw-bar'), v = document.getElementById('view-switch'); if (!b || !v) return;
    if (window.innerWidth > 980 && v.offsetHeight) { var r = v.getBoundingClientRect(); b.style.top = Math.round(r.top + (r.height - b.offsetHeight) / 2) + 'px'; }
    else b.style.top = '';
  }
  window.addEventListener('resize', place);
  new MutationObserver(place).observe(document.body, { attributes: true, attributeFilter: ['class'] });
  setTimeout(place, 0); if (document.fonts && document.fonts.ready) document.fonts.ready.then(place);
})();

/* summary: the case tools as a slide show, one schema at a time, centred on the screen;
   a bubble at the bottom (on hover) jumps between units and between the tools of the unit in view */
(function () {
  var ES = document.documentElement.lang === 'es';
  var L = ES ? { prev: 'Anterior', next: 'Siguiente', fs: 'Pantalla completa', unit: 'Unidad' } : { prev: 'Previous', next: 'Next', fs: 'Full screen', unit: 'Unit' };
  function esc(s) { return String(s).replace(/[&<>"]/g, function (ch) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[ch]; }); }
  function sec(c) {
    if (c.dataset.u) return { k: 'u' + c.dataset.u, n: c.dataset.u, name: c.dataset.us || '' };
    var u = c.closest('.sm-unit'), h = u && u.querySelector('h2'), t = h ? h.textContent : '', m = t.match(/(\d+):\s*(.*)$/);
    return { k: u ? u.id : '', n: m ? m[1] : '', name: m ? m[2] : t };
  }
  function title(c) { var h = c.querySelector('h4'); if (!h) return ''; h = h.cloneNode(true); h.querySelectorAll('.n, .sh-k, a').forEach(function (x) { x.remove(); }); return h.textContent.trim(); }
  window.__smNav = function (nav, cards, i) {
    var key = cards.length + ':' + (cards[0] && cards[0].dataset.u ? 't' : 'u');
    if (nav.dataset.k !== key) {
      var S = [], by = {}, of = [];
      cards.forEach(function (c, j) { var s = sec(c); if (!(s.k in by)) { by[s.k] = S.length; s.first = j; S.push(s); } of.push(by[s.k]); });
      nav.innerHTML = '<div class="nv-dots">' + cards.map(function (c, j) { var t = esc(title(c)); return '<button type="button" class="nv-d" data-j="' + j + '" data-s="' + of[j] + '" title="' + t + '" aria-label="' + t + '"></button>'; }).join('') + '</div>' +
        '<div class="nv-chips">' + S.map(function (s, k) { return '<button type="button" class="nv-c" data-j="' + s.first + '" data-s="' + k + '" title="' + esc(s.n + ' ' + s.name) + '"><span>' + (cards[0].dataset.lab || L.unit) + '</span><b>' + esc(s.n) + '</b></button>'; }).join('') + '</div>';
      nav.dataset.k = key; nav._of = of;
      nav.classList.toggle('one', S.length === 1);  // one flat list (the case tools): dots plus the current slide's name
      if (S.length === 1) nav.insertAdjacentHTML('beforeend', '<span class="nv-t"></span>');
    }
    var cur = nav._of[i], nt = nav.querySelector('.nv-t'); if (nt) nt.textContent = title(cards[i]);
    nav.querySelectorAll('.nv-c').forEach(function (c) { c.classList.toggle('on', +c.dataset.s === cur); });
    nav.querySelectorAll('.nv-d').forEach(function (d) { d.hidden = +d.dataset.s !== cur; d.classList.toggle('on', +d.dataset.j === i); });
  };
  var box = document.getElementById('sm-tools'); if (!box) return;
  var cards = Array.prototype.slice.call(box.querySelectorAll('.sm-card.tool')); if (!cards.length) return;
  var i = 0, hot = false;
  cards.forEach(function (c, j) {  // each slide carries its number
    var h = c.querySelector('h4'), a = h && h.querySelector('a'), k = document.createElement('span');
    k.className = 'sh-k'; k.textContent = (j + 1) + ' / ' + cards.length; if (h) h.insertBefore(k, a);
    var f = document.createElement('button'); f.type = 'button'; f.className = 'sh-fs'; f.title = L.fs; f.setAttribute('aria-label', L.fs);
    f.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg>'; if (h) h.insertBefore(f, a);
  });
  box.classList.add('js');
  box.insertAdjacentHTML('beforeend', '<button type="button" class="sh-a sh-p" aria-label="' + L.prev + '">‹</button><button type="button" class="sh-a sh-nx" aria-label="' + L.next + '">›</button>');
  // under the slide, outside its box: the dots, always shown, then the slide's name (Daniel)
  box.insertAdjacentHTML('afterend', '<div class="sh-under"><div class="sh-nav"></div><p class="sh-cap" aria-live="polite"></p></div>');
  var under = box.nextElementSibling, nav = under.querySelector('.sh-nav'), cap = under.querySelector('.sh-cap');
  under.addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b || !b.dataset.j) return; e.stopPropagation(); go(+b.dataset.j); });
  under.addEventListener('mouseenter', function () { hot = true; }); under.addEventListener('mouseleave', function () { hot = false; });
  function go(k) {
    if (k < 0 || k >= cards.length) return; i = k;
    cards.forEach(function (c, j) { c.classList.toggle('on', j === i); });
    window.__smNav(nav, cards, i);
    var nt = nav.querySelector('.nv-t'); cap.textContent = nt ? nt.textContent : ''; cap.hidden = !nt;
    box.querySelector('.sh-p').disabled = i === 0; box.querySelector('.sh-nx').disabled = i === cards.length - 1;
  }
  window.__smShow = function (c) { var k = cards.indexOf(c); if (k >= 0) go(k); };
  box.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b || !box.contains(b)) return;
    e.stopPropagation();  // the card's own click (open the deck) must not fire as well
    if (b.classList.contains('sh-p')) go(i - 1);
    else if (b.classList.contains('sh-nx')) go(i + 1);
    else if (b.classList.contains('sh-fs')) { if (window.__smDeck) window.__smDeck(cards[i]); }
    else if (b.dataset.j) go(+b.dataset.j);
  });
  box.addEventListener('mouseenter', function () { hot = true; }); box.addEventListener('mouseleave', function () { hot = false; });
  document.addEventListener('keydown', function (e) {
    if (!(hot || box.contains(document.activeElement))) return;
    var d = document.getElementById('sm-deck'); if (d && d.classList.contains('on')) return;
    if (e.target.matches && e.target.matches('input, textarea')) return;
    if (e.key === 'ArrowRight') { e.preventDefault(); go(i + 1); } else if (e.key === 'ArrowLeft') { e.preventDefault(); go(i - 1); }
  });
  var x0 = null;
  box.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
  box.addEventListener('touchend', function (e) { if (x0 === null) return; var dx = e.changedTouches[0].clientX - x0; x0 = null; if (Math.abs(dx) > 40) go(i + (dx < 0 ? 1 : -1)); });
  // a link to the tools lands with the show in the middle of the screen
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href="#sm-tools-h"]'); if (!a) return;
    setTimeout(function () { box.scrollIntoView({ block: 'center' }); }, 80);
  });
  go(0);
})();

/* intro in one view: the six doors fill the screen under the title, whatever the title's height */
(function () {
  var land = document.querySelector('nav.land'); if (!land) return;
  function fit() { var r = land.getBoundingClientRect(); if (!r.height && !r.top) return; document.documentElement.style.setProperty('--land-top', Math.max(0, Math.round(r.top + window.scrollY)) + 'px'); }
  window.addEventListener('resize', fit);
  new MutationObserver(fit).observe(document.body, { attributes: true, attributeFilter: ['class'] });
  setTimeout(fit, 0); if (document.fonts && document.fonts.ready) document.fonts.ready.then(fit);
})();

/* "See example" under a tool slide: shows or hides the worked example layer of its drawing, in the slide show and in the full-screen
   deck (capture phase, so the show's and the deck's own click handlers do not also act on it) */
(function () {
  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('.tex-b'); if (!b) return;
    e.stopPropagation(); e.preventDefault();
    var c = b.closest('.sm-card, .dk-slide'); if (!c) return;
    var on = c.classList.toggle('tex-on');
    b.setAttribute('aria-pressed', on ? 'true' : 'false'); b.textContent = on ? b.dataset.hide : b.dataset.show;
  }, true);
})();


/* theory folds: a jump, an anchor or a link that targets something inside a closed fold opens every fold around it first */
function openFolds(el) { var d = el && el.closest ? el.closest('details') : null; while (d) { d.open = true; d = d.parentElement ? d.parentElement.closest('details') : null; } }
window.openFolds = openFolds;
(function () {
  document.addEventListener('click', function (e) { var a = e.target.closest && e.target.closest('a[href^="#"]'); if (!a || a.getAttribute('href').length < 2) return;
    var t = document.getElementById(decodeURIComponent(a.getAttribute('href').slice(1))); if (t && t.closest('details.fold')) openFolds(t); }, true);
  function fromHash() { var h = location.hash; if (h.length < 2) return; var t; try { t = document.getElementById(decodeURIComponent(h.slice(1))); } catch (x) { return; }
    if (t && t.closest('details.fold')) { openFolds(t); setTimeout(function () { t.scrollIntoView({ block: 'start' }); }, 60); } }
  window.addEventListener('hashchange', fromHash); window.addEventListener('load', fromHash);
})();
