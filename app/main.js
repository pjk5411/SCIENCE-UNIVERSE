/* SCIENCE UNIVERSE — 화면
 * app/loader.js 가 넘겨준 데이터만으로 화면을 그린다. 없는 설명·노드를 만들지 않는다.
 */
(function () {
  'use strict';

  /* ------------------------------------------------------------------ 상수 */

  var DOMAINS = [
    { id: 'matter-microscopic', name: '물질과 미시 세계', short: '물질·미시', color: '#a78bfa' },
    { id: 'force-motion', name: '힘·상호작용과 운동', short: '힘·운동', color: '#fb923c' },
    { id: 'field-wave-em', name: '장·파동과 전자기', short: '장·파동', color: '#22d3ee' },
    { id: 'energy-thermal', name: '에너지·열과 평형', short: '에너지·열', color: '#f87171' },
    { id: 'life-complex-system', name: '생명·정보와 복잡계', short: '생명·복잡계', color: '#34d399' },
    { id: 'earth-space', name: '지구와 우주', short: '지구·우주', color: '#60a5fa' }
  ];

  var CATEGORIES = {
    OBJECT: { ko: '물체·대상', color: '#38bdf8' },
    CONCEPT: { ko: '개념·양', color: '#a78bfa' },
    PROCESS: { ko: '과정', color: '#34d399' },
    PRINCIPLE: { ko: '원리', color: '#fbbf24' },
    LAW: { ko: '법칙', color: '#f472b6' },
    THEORY: { ko: '이론', color: '#e879f9' },
    MODEL: { ko: '모델', color: '#94a3b8' }
  };

  var RELATIONS = {
    CAUSES: { ko: '일으킨다', color: '#f97316', directed: true },
    COMPOSED_OF: { ko: '구성된다', color: '#38bdf8', directed: true },
    EXPLAINS: { ko: '설명한다', color: '#22d3ee', directed: true },
    PREREQUISITE: { ko: '선수 개념', color: '#a78bfa', directed: true },
    PRECEDES: { ko: '앞선 단계', color: '#34d399', directed: true },
    REGULATES: { ko: '조절한다', color: '#fbbf24', directed: true },
    SHARES_MATH: { ko: '수학 구조 공유', color: '#94a3b8', directed: false },
    ANALOGY: { ko: '비유·유사', color: '#f472b6', directed: false }
  };

  var PRINCIPLES = {
    'from-phenomenon': { ko: '현상에서 출발', color: '#fbbf24' },
    'understand-investigate': { ko: '이해하고 탐구', color: '#22d3ee' },
    'connect-extend': { ko: '연결하고 확장', color: '#a78bfa' }
  };

  var MODULE_TYPES = {
    observe: '관찰', question: '질문', mechanism: '원리', experiment: '탐구', deep_dive: '심화', extension: '확장'
  };

  var DOMAIN_GLYPH = {
    'matter-microscopic': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="12" cy="12" r="2.6"/><ellipse cx="12" cy="12" rx="10" ry="4.2"/><ellipse cx="12" cy="12" rx="10" ry="4.2" transform="rotate(60 12 12)"/><ellipse cx="12" cy="12" rx="10" ry="4.2" transform="rotate(120 12 12)"/></svg>',
    'force-motion': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><path d="M4 15h8l-2.6-3.4M20 9h-8l2.6 3.4"/><circle cx="12" cy="12" r="2"/></svg>',
    'field-wave-em': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><path d="M2.5 12c2.4-6 4.8-6 7.2 0s4.8 6 7.2 0 3.2-4.4 4.4-3.2"/></svg>',
    'energy-thermal': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><path d="M12 3c2.2 3 4.2 5.2 4.2 8.2A4.2 4.2 0 0 1 12 15.4a4.2 4.2 0 0 1-4.2-4.2C7.8 8.2 9.8 6 12 3Z"/><path d="M9.4 18.4h5.2M10.4 21h3.2"/></svg>',
    'life-complex-system': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><path d="M20 4C10 4 4.5 9 4.5 15.2c0 2 1.2 3.6 3 4.4C12 21 19 15.6 20 4Z"/><path d="M5.5 19.5C8.6 13.4 13 9.2 18.2 6.4"/></svg>',
    'earth-space': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="12" cy="12" r="6.4"/><ellipse cx="12" cy="12" rx="10.4" ry="3.4" transform="rotate(-22 12 12)"/></svg>'
  };

  var LEVELS = [
    { id: 'preschool', label: '유아', extra: true },
    { id: 'elementary', label: '초등', extra: false },
    { id: 'middle', label: '중학', extra: false },
    { id: 'high', label: '고등', extra: false },
    { id: 'university', label: '대학', extra: false },
    { id: 'advanced', label: '심화', extra: true }
  ];

  var REVIEW = {
    DRAFT: { label: 'DRAFT · 검수 중', cls: 'draft' },
    REVIEW_PENDING: { label: 'REVIEW_PENDING · 검수 대기', cls: 'review-pending' },
    REVIEWED: { label: 'REVIEWED · 검수 완료', cls: 'reviewed' }
  };

  var SCI_STATUS = {
    ESTABLISHED: '확립된 지식',
    STANDARD_MODEL: '표준 모델',
    APPROXIMATION: '근사·제한 조건',
    FRONTIER: '연구 진행 중'
  };

  /* ------------------------------------------------------------------ 상태 */

  var state = {
    bundle: null,
    derived: null,
    route: { name: 'home' },
    domain: 'all',
    query: '',
    level: readStored('su.level', 'middle'),
    extraLevels: readStored('su.levelsExtra', 'false') === 'true',
    phenomenonId: null,
    modulePath: [],
    showAllEdges: false,
    drawerConceptId: null,
    map: null,
    lastFocus: null,
    startedAt: Date.now()
  };

  var appEl = document.getElementById('app');

  /* ------------------------------------------------------------------ 유틸 */

  function readStored(key, fallback) {
    try {
      var v = window.localStorage.getItem(key);
      return v === null ? fallback : v;
    } catch (e) { return fallback; }
  }
  function store(key, value) {
    try { window.localStorage.setItem(key, value); } catch (e) { /* 저장 불가 시 무시 */ }
  }

  function esc(value) {
    return String(value === null || value === undefined ? '' : value)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
  }

  function domainMeta(id) {
    return DOMAINS.find(function (d) { return d.id === id; }) || { id: id, name: id || '영역 미지정', short: id || '—', color: '#94a3b8' };
  }
  function categoryMeta(id) {
    return CATEGORIES[id] || { ko: id || '분류 없음', color: '#94a3b8' };
  }
  function relationMeta(id) {
    return RELATIONS[id] || { ko: id || '관계', color: '#94a3b8', directed: true };
  }
  function principleMeta(id) {
    return PRINCIPLES[id] || { ko: id || '원칙 미지정', color: '#8aa4ff' };
  }
  function reviewMeta(id) {
    return REVIEW[id] || { label: id || '상태 없음', cls: 'quiet' };
  }
  function levelLabel(id) {
    var l = LEVELS.find(function (x) { return x.id === id; });
    return l ? l.label : id;
  }

  function nodeTitle(id) {
    var b = state.bundle;
    if (!b) return id;
    if (b.phenomena.has(id)) return b.phenomena.get(id).title;
    if (b.concepts.has(id)) return b.concepts.get(id).title;
    return id;
  }

  function reviewBadge(status, extraClass) {
    var meta = reviewMeta(status);
    return '<span class="badge ' + meta.cls + (extraClass ? ' ' + extraClass : '') + '"><span class="dot"></span>' + esc(meta.label) + '</span>';
  }

  function domainBadge(id) {
    var d = domainMeta(id);
    return '<span class="domain-badge" style="--c:' + d.color + '">' + esc(d.short) + '</span>';
  }

  function toast(message) {
    var el = document.querySelector('.toast');
    if (!el) {
      el = document.createElement('div');
      el.className = 'toast';
      document.body.appendChild(el);
    }
    el.textContent = message;
    el.classList.add('show');
    clearTimeout(el.__t);
    el.__t = setTimeout(function () { el.classList.remove('show'); }, 2600);
  }

  /* ------------------------------------------------------------------ 파생 데이터 */

  function buildDerived(bundle) {
    var derived = {
      phenData: new Map(),
      conceptUsage: new Map(),
      domainPrimary: new Map(),
      domainSecondary: new Map()
    };
    DOMAINS.forEach(function (d) {
      derived.domainPrimary.set(d.id, []);
      derived.domainSecondary.set(d.id, []);
    });

    bundle.phenomena.forEach(function (phen) {
      var conceptIds = [];
      var activityIds = [];
      var modulesById = new Map();
      (phen.modules || []).forEach(function (mod) {
        modulesById.set(mod.id, mod);
        (mod.concept_ids || []).forEach(function (id) { if (conceptIds.indexOf(id) < 0) conceptIds.push(id); });
        (mod.activity_ids || []).forEach(function (id) { if (activityIds.indexOf(id) < 0) activityIds.push(id); });
      });
      (phen.activity_ids || []).forEach(function (id) { if (activityIds.indexOf(id) < 0) activityIds.push(id); });
      activityIds.forEach(function (aid) {
        var act = bundle.activities.get(aid);
        if (!act) return;
        (act.concept_ids || []).forEach(function (id) { if (conceptIds.indexOf(id) < 0) conceptIds.push(id); });
      });

      var conceptSet = new Set(conceptIds);
      var edgeIds = [];
      bundle.edges.forEach(function (edge) {
        var inPhen = edge.source_id === phen.id || edge.target_id === phen.id;
        var touchesConcept = conceptSet.has(edge.source_id) || conceptSet.has(edge.target_id);
        if (inPhen || touchesConcept) edgeIds.push(edge.id);
      });

      var data = {
        phen: phen,
        modulesById: modulesById,
        conceptIds: conceptIds,
        conceptSet: conceptSet,
        activityIds: activityIds,
        edges: bundle.edges.filter(function (e) { return edgeIds.indexOf(e.id) >= 0; }),
        conceptTitles: conceptIds.map(nodeTitle)
      };
      derived.phenData.set(phen.id, data);

      conceptIds.forEach(function (cid) {
        if (!derived.conceptUsage.has(cid)) derived.conceptUsage.set(cid, []);
        derived.conceptUsage.get(cid).push(phen.id);
      });

      var primary = domainMeta(phen.primary_domain);
      if ([].concat(derived.domainPrimary.get(primary.id) || []).length >= 0) {
        var arr = derived.domainPrimary.get(primary.id);
        if (arr && arr.indexOf(phen) < 0) arr.push(phen);
      }
      (phen.secondary_domains || []).forEach(function (sid) {
        var sarr = derived.domainSecondary.get(sid);
        if (sarr && sarr.indexOf(phen) < 0) sarr.push(phen);
      });
    });
    return derived;
  }

  function phenomenonOrder() {
    var order = ['phen-rainbow', 'phen-cellular-respiration'];
    var all = Array.from(state.bundle.phenomena.keys());
    all.sort(function (a, b) {
      var ia = order.indexOf(a); var ib = order.indexOf(b);
      if (ia < 0) ia = 99; if (ib < 0) ib = 99;
      return ia - ib || a.localeCompare(b);
    });
    return all;
  }

  function currentPhen() {
    if (!state.phenomenonId || !state.bundle.phenomena.has(state.phenomenonId)) return null;
    return state.derived.phenData.get(state.phenomenonId);
  }

  function currentModule() {
    var data = currentPhen();
    if (!data) return null;
    var id = state.modulePath[state.modulePath.length - 1];
    return data.modulesById.get(id) || null;
  }

  /* ------------------------------------------------------------------ 부팅 */

  async function boot() {
    if (window.location.protocol === 'file:') {
      renderError({
        title: '데이터를 읽을 수 없습니다',
        message: '이 페이지를 파일로 직접 열면 브라우저가 JSON 데이터를 읽지 못합니다. 저장소 폴더에서 간단한 웹 서버를 띄운 뒤 주소로 열어 주세요.',
        detail: 'python3 -m http.server 8000\n# 그다음 http://localhost:8000/ 을 여세요',
        reason: 'file-protocol'
      });
      return;
    }
    try {
      var bundle = await window.SUData.loadAll();
      state.bundle = bundle;
      state.derived = buildDerived(bundle);
      if (!LEVELS.some(function (l) { return l.id === state.level; })) state.level = 'middle';
      window.addEventListener('hashchange', function () { route(false); });
      route(true);
    } catch (err) {
      renderError(err);
    }
  }

  function renderError(err) {
    var title = '데이터를 불러오지 못했습니다';
    var message = '저장소의 JSON 파일을 읽는 중 문제가 생겼습니다. 아래 안내를 확인하고 다시 시도해 주세요.';
    var detail = '';
    if (err && err.title) title = err.title;
    if (err && err.message) message = err.message;
    if (err && err.detail) {
      if (typeof err.detail === 'string') detail = err.detail;
      else if (err.detail.url) detail = err.detail.url;
      else if (err.detail.reason === 'file-protocol') {
        detail = '저장소 폴더에서:\n  python3 -m http.server 8000\n그다음 브라우저에서:\n  http://localhost:8000/';
      }
    }
    if (err && err.name === 'DataError' && err.detail && err.detail.url && !detail) detail = err.detail.url;

    appEl.innerHTML =
      '<div class="error-screen"><div class="error-card glass" role="alert">' +
      '<div class="glyph">🛰️</div>' +
      '<h1>' + esc(title) + '</h1>' +
      '<p>' + esc(message) + '</p>' +
      '<p class="ov-empty">GitHub Pages 주소라면 잠시 뒤 다시 열어 보세요. 로컬에서 확인할 때는 저장소 루트에서 <code>python3 -m http.server</code>를 실행합니다.</p>' +
      (detail ? '<pre>' + esc(detail) + '</pre>' : '') +
      '<div class="error-actions"><button class="btn primary" id="retry">다시 시도</button>' +
      '<a class="btn ghost" href="./">처음 화면</a></div>' +
      '</div></div>';
    var retry = document.getElementById('retry');
    if (retry) retry.addEventListener('click', function () { window.location.reload(); });
  }

  /* ------------------------------------------------------------------ 라우팅 */

  function parseHash() {
    var hash = window.location.hash || '#/';
    var m = hash.match(/^#\/phen\/([^/?#]+)/);
    if (m) return { name: 'phenomenon', id: decodeURIComponent(m[1]) };
    return { name: 'home' };
  }

  function route(initial) {
    var next = parseHash();
    if (next.name === 'phenomenon' && !state.bundle.phenomena.has(next.id)) {
      toast('요청한 현상을 찾을 수 없습니다.');
      window.location.hash = '#/';
      return;
    }
    closeDrawer(true);
    closeActivity(true);
    if (next.name === 'phenomenon') {
      if (state.phenomenonId !== next.id || !state.modulePath.length) {
        state.phenomenonId = next.id;
        var data = state.derived.phenData.get(next.id);
        state.modulePath = [data.phen.start_module_id];
        state.showAllEdges = false;
      }
      state.route = next;
      renderExplorer();
    } else {
      state.phenomenonId = null;
      state.modulePath = [];
      state.route = next;
      renderHome();
    }
    if (!initial) window.scrollTo({ top: 0, behavior: 'instant' in document.documentElement.style ? 'instant' : 'auto' });
  }

  function go(hash) {
    if (window.location.hash === hash) route(false);
    else window.location.hash = hash;
  }

  /* ------------------------------------------------------------------ 홈 */

  function filteredPhenomena() {
    var q = state.query.trim().toLowerCase();
    var list = phenomenonOrder().map(function (id) { return state.derived.phenData.get(id); });
    return list.filter(function (data) {
      var phen = data.phen;
      if (state.domain !== 'all' && phen.primary_domain !== state.domain) return false;
      if (!q) return true;
      var hay = [phen.title, phen.summary].concat(phen.observation_conditions || []);
      var domainNames = [domainMeta(phen.primary_domain).name].concat((phen.secondary_domains || []).map(function (d) { return domainMeta(d).name; }));
      hay = hay.concat(domainNames);
      var inPhen = hay.some(function (t) { return String(t || '').toLowerCase().indexOf(q) >= 0; });
      if (inPhen) return true;
      return data.conceptIds.some(function (cid) {
        var c = state.bundle.concepts.get(cid);
        if (!c) return false;
        return (c.title + ' ' + c.definition + ' ' + categoryMeta(c.category).ko).toLowerCase().indexOf(q) >= 0;
      });
    });
  }

  function matchedConcepts() {
    var q = state.query.trim().toLowerCase();
    if (!q) return [];
    var out = [];
    var allowed = new Set();
    state.derived.conceptUsage.forEach(function (pids, cid) { if (pids.length) allowed.add(cid); });
    allowed.forEach(function (cid) {
      var c = state.bundle.concepts.get(cid);
      if (!c) return;
      var hay = [c.title, c.definition, categoryMeta(c.category).ko].join(' ').toLowerCase();
      if (hay.indexOf(q) >= 0) out.push(c);
    });
    out.sort(function (a, b) { return a.title.localeCompare(b.title); });
    return out.slice(0, 12);
  }

  function domainChipHtml() {
    var items = [{ id: 'all', name: '전체', short: '전체', color: '#8aa4ff' }].concat(DOMAINS);
    return items.map(function (d) {
      var count = d.id === 'all' ? state.bundle.phenomena.size : (state.derived.domainPrimary.get(d.id) || []).length;
      var ready = d.id !== 'all' && count === 0;
      var pressed = state.domain === d.id;
      return '<button class="chip' + (ready ? ' ready' : '') + '" data-domain="' + esc(d.id) + '" aria-pressed="' + pressed + '" style="--c:' + d.color + '">' +
        (d.id === 'all' ? '' : '<span class="dot"></span>') +
        '<span>' + esc(d.name) + '</span>' +
        (ready ? '<span class="count">준비 중</span>' : '<span class="count">' + count + '</span>') +
        '</button>';
    }).join('');
  }

  function cardHtml(data) {
    var phen = data.phen;
    var d = domainMeta(phen.primary_domain);
    var secondary = (phen.secondary_domains || []).map(function (s) { return domainMeta(s).short; }).join(' · ');
    var art = phen.id === 'phen-rainbow'
      ? '<div class="art-rainbow"><i></i></div>'
      : '<div class="art-cell"><span class="cell-body"></span><span class="atp a">ATP</span><span class="atp b">CO₂</span><span class="atp c">H₂O</span></div>';
    return '<article class="phen-card" style="--c:' + d.color + '" data-phen="' + esc(phen.id) + '">' +
      '<div class="card-art" aria-hidden="true">' + art + '</div>' +
      '<div class="card-body">' +
      '<div class="card-badges">' + domainBadge(phen.primary_domain) + reviewBadge(phen.review_status) + '</div>' +
      '<h3 class="card-title">' + esc(phen.title) + '</h3>' +
      '<p class="card-summary">' + esc(phen.summary) + '</p>' +
      '<div class="card-meta">' +
      '<span>개념 ' + data.conceptIds.length + '</span>' +
      '<span>탐험 모듈 ' + phen.modules.length + '</span>' +
      (secondary ? '<span>보조 영역 · ' + esc(secondary) + '</span>' : '') +
      '</div>' +
      '<button class="card-cta" data-open="' + esc(phen.id) + '">현상 탐험 <span aria-hidden="true">→</span></button>' +
      '</div></article>';
  }

  function cardsHtml() {
    var list = filteredPhenomena();
    if (!list.length) {
      var d = state.domain === 'all' ? null : domainMeta(state.domain);
      var secondaryOf = d ? (state.derived.domainSecondary.get(d.id) || []) : [];
      var body = '<strong>' + (d ? esc(d.name) + ' 영역은 아직 현상이 없습니다 (준비 중)' : '조건에 맞는 현상이 없습니다') + '</strong>';
      if (d) {
        body += '<p>이 영역에는 파일럿 현상이 아직 만들어지지 않았습니다. 화면은 빈 영역을 그대로 표시하고, 없는 현상이나 개념을 임의로 만들지 않습니다.</p>';
        if (secondaryOf.length) {
          body += '<p>다만 ' + secondaryOf.map(function (p) { return '<b>' + esc(p.title) + '</b>'; }).join(', ') +
            ' 이(가) 이 영역을 <b>보조 영역</b>으로 다룹니다.</p>';
        }
      } else {
        body += '<p>검색어를 지우거나 다른 영역을 골라 보세요.</p>';
      }
      return '<div class="empty-state">' + body + '</div>';
    }
    return list.map(cardHtml).join('');
  }

  function conceptResultsHtml() {
    var matches = matchedConcepts();
    if (!matches.length) return '';
    return '<section class="concept-results"><h3>관련 개념 · ' + matches.length + '</h3><div class="mini-concepts">' +
      matches.map(function (c) {
        var meta = categoryMeta(c.category);
        return '<button class="mini-concept" data-concept="' + esc(c.id) + '" style="--c:' + meta.color + '"><i></i>' + esc(c.title) +
          '<small>' + esc(meta.ko) + '</small></button>';
      }).join('') + '</div></section>';
  }

  function diagnosticsHtml() {
    var b = state.bundle;
    var s = b.stats;
    var rows = [];
    rows.push('<h4>로딩한 데이터</h4><ul>' +
      '<li>manifest v' + esc(b.manifest.version || '—') + ' · 파일 ' + s.files + '개</li>' +
      '<li>현상 ' + s.phenomena + ' · 개념 ' + s.concepts + '(읽기 전용 참조 ' + s.referenceConcepts + ') · 활동 ' + s.activities + ' · 표시 Edge ' + s.edges + ' · 출처 ' + s.sources + ' · 교차 원리 ' + s.crossPrinciples + '</li>' +
      (s.outOfScopeEdges ? '<li>범위 밖 현상을 가리키는 Edge ' + s.outOfScopeEdges + '건은 제외했습니다.</li>' : '') +
      '</ul>');
    var fmt = function (list, cls) {
      if (!list.length) return '';
      return '<ul>' + list.map(function (i) { return '<li class="' + cls + '">' + esc(i.message) + '</li>'; }).join('') + '</ul>';
    };
    rows.push('<h4>참조·중복 검사</h4>' +
      (b.errors.length === 0 ? '<p class="ok">오류 0건</p>' : '<p class="err">오류 ' + b.errors.length + '건</p>' + fmt(b.errors, 'err')) +
      (b.warnings.length === 0 ? '<p class="ok">경고 0건</p>' : '<p class="warn">경고 ' + b.warnings.length + '건</p>' + fmt(b.warnings, 'warn')) +
      ((b.infos || []).length ? '<p class="ov-empty">로딩 범위 안내</p>' + fmt(b.infos, '') : ''));
    return rows.join('');
  }

  function renderHome() {
    var b = state.bundle;
    var total = phenomenonOrder().length;
    var unmatchedDomains = DOMAINS.filter(function (d) { return (state.derived.domainPrimary.get(d.id) || []).length === 0; }).length;

    appEl.innerHTML =
      '<div class="home">' +
      '<header class="topbar"><div class="wrap topbar-inner">' +
      '<div class="brand"><div class="brand-orb" aria-hidden="true"></div><div class="brand-text">' +
      '<p class="brand-title">과학 유니버스</p><p class="brand-sub">Science Universe</p></div></div>' +
      '<label class="search' + (state.query ? ' has-value' : '') + '" for="q">' +
      '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>' +
      '<input id="q" type="search" placeholder="현상·개념 검색 (예: 무지개, 분산, ATP)" autocomplete="off" value="' + esc(state.query) + '" aria-label="현상과 개념 검색">' +
      '<button class="search-clear" type="button" aria-label="검색어 지우기">✕</button></label>' +
      '</div></header>' +

      '<main id="main"><div class="wrap">' +
      '<section class="hero"><h1>자연현상에서 출발해,<br><em>과학의 연결</em>을 따라 걷는 지도</h1>' +
      '<p>현상을 고르면 그 안에서 개념·탐구·심화가 이어집니다. 지식의 위계가 아니라 실제로 이어진 관계를 따라갑니다.</p></section>' +

      '<div class="chipbar" role="group" aria-label="과학 영역 필터">' + domainChipHtml() + '</div>' +

      '<section class="map-panel glass" aria-label="지식 연결 지도">' +
      '<div class="map-head"><h2 class="map-title">지식 연결 지도 <span class="pill">파일럿 2 현상</span></h2>' +
      '<div class="map-tools"><span class="map-hint">드래그 이동 · 확대/축소</span>' +
      '<button class="mini-btn" id="map-reset" type="button">전체 보기</button></div></div>' +
      '<div class="map-stage" id="map-stage">' +
      '<svg class="map-links" id="map-links" aria-hidden="true" focusable="false"></svg>' +
      '</div>' +
      '<div class="map-caption" id="map-empty"></div>' +
      '</section>' +

      '<section id="cards-section"><div class="section-head"><h2>탐험할 현상 <span class="n">' + total + '</span></h2>' +
      '<span class="sub">' + (unmatchedDomains ? unmatchedDomains + '개 영역은 준비 중' : '모든 영역에 콘텐츠') + '</span></div>' +
      '<div class="cards" id="cards">' + cardsHtml() + '</div>' +
      '<div id="concept-results">' + conceptResultsHtml() + '</div></section>' +

      '<footer class="site-foot"><div class="foot-row"><p style="margin:0">파일럿 데이터 · 검수 상태 DRAFT · 화면은 JSON을 읽기 전용으로 표시합니다.</p>' +
      '<div class="foot-links"><button class="foot-btn" id="diag-toggle" type="button">데이터 점검</button>' +
      '<a class="foot-btn" href="https://github.com/pjk5411/SCIENCE-UNIVERSE" target="_blank" rel="noopener">저장소</a></div></div>' +
      '<div class="diag" id="diag">' + diagnosticsHtml() + '</div></footer>' +
      '</div></main></div>';

    bindHome();
    mountMap();
  }

  function bindHome() {
    var q = document.getElementById('q');
    if (q) {
      q.addEventListener('input', function () {
        state.query = q.value;
        q.parentElement.classList.toggle('has-value', !!q.value);
        document.getElementById('cards').innerHTML = cardsHtml();
        document.getElementById('concept-results').innerHTML = conceptResultsHtml();
      });
    }
    var clear = document.querySelector('.search-clear');
    if (clear) clear.addEventListener('click', function () {
      state.query = '';
      q.value = '';
      q.parentElement.classList.remove('has-value');
      document.getElementById('cards').innerHTML = cardsHtml();
      document.getElementById('concept-results').innerHTML = conceptResultsHtml();
      q.focus();
    });

    document.querySelectorAll('.chip[data-domain]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        state.domain = btn.getAttribute('data-domain');
        document.querySelectorAll('.chip[data-domain]').forEach(function (b) {
          b.setAttribute('aria-pressed', String(b.getAttribute('data-domain') === state.domain));
        });
        document.getElementById('cards').innerHTML = cardsHtml();
        if (state.map) state.map.setDomainFilter(state.domain);
        var section = document.getElementById('cards-section');
        if (section && window.innerWidth < 760) section.scrollIntoView({ behavior: 'smooth', block: 'start' });
      });
    });

    var diagBtn = document.getElementById('diag-toggle');
    if (diagBtn) diagBtn.addEventListener('click', function () {
      document.getElementById('diag').classList.toggle('open');
    });

    document.querySelectorAll('[data-open]').forEach(function (btn) {
      btn.addEventListener('click', function () { go('#/phen/' + encodeURIComponent(btn.getAttribute('data-open'))); });
    });
  }

  /* ------------------------------------------------------------------ 지도(SVG) */

  function mountMap() {
    var stage = document.getElementById('map-stage');
    var svg = document.getElementById('map-links');
    if (!stage || !svg) return;

    var self = {
      stage: stage, svg: svg,
      nodes: [], links: [],
      nodeEls: new Map(), linkEls: [],
      k: 1, tx: 0, ty: 0,
      W: 0, H: 0,
      focusPhen: null,
      domainFilter: state.domain,
      pointers: new Map(),
      panStart: null, pinchStart: null,
      moved: false, drag: null,
      raf: 0
    };

    function measure() {
      var r = stage.getBoundingClientRect();
      self.W = Math.max(280, r.width);
      self.H = Math.max(260, r.height);
      svg.setAttribute('viewBox', '0 0 ' + self.W + ' ' + self.H);
    }

    function el(tag, attrs) {
      var e = document.createElementNS('http://www.w3.org/2000/svg', tag);
      Object.keys(attrs || {}).forEach(function (k) { e.setAttribute(k, attrs[k]); });
      return e;
    }

    function radius(kind) {
      var small = self.W < 560;
      if (kind === 'domain') return small ? 24 : 30;
      if (kind === 'phenomenon') return small ? 21 : 26;
      return small ? 13 : 15;
    }

    function buildBase() {
      var nodes = [];
      var links = [];
      var cx = self.W / 2;
      var cy = self.H / 2 + 2;
      var rx = Math.max(96, self.W * 0.355);
      var ry = Math.max(76, self.H * 0.285);
      DOMAINS.forEach(function (d, i) {
        var a = -Math.PI / 2 + i * (Math.PI / 3);
        nodes.push({
          id: d.id, kind: 'domain', label: d.short, full: d.name, color: d.color, r: radius('domain'),
          x: cx + Math.cos(a) * rx, y: cy + Math.sin(a) * ry, bx: cx + Math.cos(a) * rx, by: cy + Math.sin(a) * ry,
          vx: 0, vy: 0, pinned: false
        });
      });
      var phens = phenomenonOrder().map(function (id) { return state.derived.phenData.get(id); });
      phens.forEach(function (data, idx) {
        var phen = data.phen;
        var di = DOMAINS.findIndex(function (d) { return d.id === phen.primary_domain; });
        var a = -Math.PI / 2 + Math.max(di, 0) * (Math.PI / 3) + (idx % 2 ? 0.3 : -0.3);
        nodes.push({
          id: phen.id, kind: 'phenomenon', label: phen.title, full: phen.title, color: domainMeta(phen.primary_domain).color,
          r: radius('phenomenon'), phenId: phen.id,
          x: cx + Math.cos(a) * rx * 0.56, y: cy + Math.sin(a) * ry * 0.56,
          bx: cx + Math.cos(a) * rx * 0.56, by: cy + Math.sin(a) * ry * 0.56,
          vx: 0, vy: 0, pinned: false
        });
        links.push({ source: phen.id, target: phen.primary_domain, kind: 'domain-primary' });
        (phen.secondary_domains || []).forEach(function (sd) {
          if (DOMAINS.some(function (d) { return d.id === sd; })) links.push({ source: phen.id, target: sd, kind: 'domain-secondary' });
        });
      });
      self.nodes = nodes;
      self.links = links;
      self.cx = cx; self.cy = cy; self.rx = rx; self.ry = ry;
    }

    function addConcepts(pid) {
      var data = state.derived.phenData.get(pid);
      if (!data) return;
      var ids = data.conceptIds.slice();
      var half = Math.ceil(ids.length / 2);
      var cols = [ids.slice(0, half), ids.slice(half)];
      var top = 54, bottom = self.H - 58;
      var xLeft = Math.max(66, self.W * 0.2);
      var xRight = self.W - Math.max(66, self.W * 0.2);

      cols.forEach(function (list, ci) {
        list.forEach(function (cid, i) {
          if (self.nodes.some(function (n) { return n.id === cid; })) return;
          var c = state.bundle.concepts.get(cid);
          if (!c) return;
          var y = list.length === 1 ? self.H / 2 : top + i * (bottom - top) / (list.length - 1);
          var x = ci === 0 ? xLeft : xRight;
          self.nodes.push({
            id: cid, kind: 'concept', label: c.title, full: c.title, color: categoryMeta(c.category).color,
            r: radius('concept'), conceptId: cid, parent: pid,
            x: x, y: y, bx: x, by: y, vx: 0, vy: 0, pinned: false, labelBottom: true
          });
          self.links.push({ source: pid, target: cid, kind: 'member' });
        });
      });

      data.edges.forEach(function (edge) {
        var s = edge.source_id, t = edge.target_id;
        if (s === pid || t === pid) return;
        if (!data.conceptSet.has(s) || !data.conceptSet.has(t)) return;
        self.links.push({ source: s, target: t, kind: 'edge', relation: edge.relation_type });
      });
      drawAll();
    }

    function layout() {
      self.nodes.forEach(function (n) {
        if (typeof n.bx === 'number') { n.x = n.bx; n.y = n.by; }
        n.vx = 0; n.vy = 0;
      });
      var ticks = 380;
      for (var t = 0; t < ticks; t++) step(1 - t / ticks);
      drawAll();
    }

    function step(alpha) {
      var nodes = self.nodes;
      var i, j, n, m, dx, dy, dist, force;
      for (i = 0; i < nodes.length; i++) {
        n = nodes[i];
        for (j = i + 1; j < nodes.length; j++) {
          m = nodes[j];
          dx = m.x - n.x; dy = m.y - n.y;
          dist = Math.sqrt(dx * dx + dy * dy) || 0.01;
          var gap = n.r + m.r + 18;
          if (dist < gap) {
            force = (gap - dist) * 0.22;
            n.vx -= (dx / dist) * force; n.vy -= (dy / dist) * force;
            m.vx += (dx / dist) * force; m.vy += (dy / dist) * force;
          }
          force = 2400 / (dist * dist);
          n.vx -= (dx / dist) * force; n.vy -= (dy / dist) * force;
          m.vx += (dx / dist) * force; m.vy += (dy / dist) * force;
        }
        n.vx += (self.cx - n.x) * 0.0008 * alpha;
        n.vy += (self.cy - n.y) * 0.0008 * alpha;
      }
      self.links.forEach(function (l) {
        var s = nodeById(l.source), t = nodeById(l.target);
        if (!s || !t) return;
        var fs = s.pinned ? 0 : 1;
        var ft = t.pinned ? 0 : 1;
        if (s.pinned || t.pinned) {
          /* 고정된 현상에 닿은 영역 연결은 끌리지 않게 두고, 개념 연결만 개념 쪽에 건다 */
          if (l.kind !== 'member') return;
        }
        var len = l.kind === 'domain-secondary' ? 168 : l.kind === 'domain-primary' ? 118 : l.kind === 'member' ? 112 : 92;
        var ddx = t.x - s.x, ddy = t.y - s.y;
        var d = Math.sqrt(ddx * ddx + ddy * ddy) || 0.01;
        var f = (d - len) * 0.02 * alpha;
        s.vx += (ddx / d) * f * fs; s.vy += (ddy / d) * f * fs;
        t.vx -= (ddx / d) * f * ft; t.vy -= (ddy / d) * f * ft;
      });
      nodes.forEach(function (node) {
        if (node.pinned) { node.x = node.px; node.y = node.py; node.vx = 0; node.vy = 0; return; }
        node.vx *= 0.8; node.vy *= 0.8;
        var maxV = 7 * alpha + 1;
        if (node.vx > maxV) node.vx = maxV; if (node.vx < -maxV) node.vx = -maxV;
        if (node.vy > maxV) node.vy = maxV; if (node.vy < -maxV) node.vy = -maxV;
        node.x += node.vx; node.y += node.vy;
        var xPad = node.kind === 'domain' ? 44 : node.r + 10;
        node.x = Math.max(xPad, Math.min(self.W - xPad, node.x));
        node.y = Math.max(node.r + 8, Math.min(self.H - node.r - 42, node.y));
        if (node.kind === 'concept' && self.focusPhen) {
          var cdx = node.x - self.cx, cdy = node.y - self.cy;
          var cd = Math.sqrt(cdx * cdx + cdy * cdy) || 0.01;
          var maxR = Math.min(self.W, self.H) * 0.4;
          if (cd > maxR) {
            node.x = self.cx + (cdx / cd) * maxR;
            node.y = self.cy + (cdy / cd) * maxR;
          }
        }
      });
    }

    function nodeById(id) {
      for (var i = 0; i < self.nodes.length; i++) if (self.nodes[i].id === id) return self.nodes[i];
      return null;
    }

    function shortLabel(n) {
      var max = n.kind === 'concept' ? 8 : 10;
      return n.label.length > max ? n.label.slice(0, max) + '…' : n.label;
    }

    function drawAll() {
      self.svg.innerHTML = '';
      self.nodeEls = new Map();
      var linksG = el('g', {});
      self.svg.appendChild(linksG);
      self.linkEls = [];
      self.links.forEach(function (l) {
        var line = el('line', { class: 'mlink ' + (l.kind || '') });
        if (l.kind === 'edge') {
          var rel = RELATIONS[l.relation];
          line.setAttribute('stroke', rel ? rel.color : '#94a3b8');
          line.setAttribute('stroke-opacity', rel && rel.directed ? '.26' : '.2');
          if (rel && !rel.directed) line.setAttribute('stroke-dasharray', '3 5');
        }
        linksG.appendChild(line);
        self.linkEls.push({ el: line, link: l });
      });

      Array.from(stage.querySelectorAll('.mnode')).forEach(function (n) { n.remove(); });

      self.nodes.forEach(function (n) {
        var btn = document.createElement('button');
        btn.type = 'button';
        btn.className = 'mnode kind-' + n.kind;
        btn.style.setProperty('--c', n.color);
        btn.setAttribute('data-node', n.id);
        var inner = '';
        if (n.kind === 'domain') inner = '<span class="m-glyph">' + (DOMAIN_GLYPH[n.id] || '') + '</span>';
        else if (n.kind === 'phenomenon') inner = '<span class="m-core"></span>';
        else inner = '<span class="m-dot"></span>';
        var disc = '<span class="m-disc" aria-hidden="true">' + inner + '</span>';
        var sub = '';
        if (n.kind === 'domain') {
          var count = (state.derived.domainPrimary.get(n.id) || []).length;
          sub = '<span class="m-sub">' + (count ? '현상 ' + count : '준비 중 (빈 영역)') + '</span>';
        }
        if (n.kind === 'concept') btn.classList.add('label-bottom');
        btn.innerHTML = disc + '<span class="m-label">' + esc(shortLabel(n)) + '</span>' + sub;
        btn.setAttribute('aria-label', n.full + (n.kind === 'domain' ? ' 영역' : n.kind === 'phenomenon' ? ' 현상 탐험' : ' 개념 열기'));
        btn.title = n.full;
        stage.appendChild(btn);
        self.nodeEls.set(n.id, btn);
        bindNode(btn, n);
      });
      if (self.focusPhen && self.nodeEls.has(self.focusPhen)) {
        self.nodeEls.get(self.focusPhen).classList.add('selected');
      }
      updatePositions();
      applyFilter();
      stage.classList.toggle('is-focused', !!self.focusPhen);
    }

    function updatePositions() {
      var k = self.k, tx = self.tx, ty = self.ty;
      self.nodeEls.forEach(function (btn, id) {
        var n = nodeById(id);
        if (!n) return;
        btn.style.left = (n.x * k + tx) + 'px';
        btn.style.top = (n.y * k + ty) + 'px';
      });
      self.linkEls.forEach(function (item) {
        var s = nodeById(item.link.source), t = nodeById(item.link.target);
        if (!s || !t) { item.el.setAttribute('visibility', 'hidden'); return; }
        if (self.focusPhen && item.link.kind && item.link.kind.indexOf('domain') === 0) {
          item.el.setAttribute('visibility', 'hidden'); return;
        }
        item.el.setAttribute('x1', s.x * k + tx); item.el.setAttribute('y1', s.y * k + ty);
        item.el.setAttribute('x2', t.x * k + tx); item.el.setAttribute('y2', t.y * k + ty);
      });
    }

    function applyFilter() {
      self.nodeEls.forEach(function (btn, id) {
        var n = nodeById(id);
        if (!n) return;
        var dim = false;
        if (self.domainFilter && self.domainFilter !== 'all') {
          if (n.kind === 'domain') dim = n.id !== self.domainFilter;
          else if (n.kind === 'concept') dim = false;
          else {
            var phen = state.bundle.phenomena.get(n.phenId);
            dim = !(phen && (phen.primary_domain === self.domainFilter || (phen.secondary_domains || []).indexOf(self.domainFilter) >= 0));
          }
        }
        btn.classList.toggle('dim', dim);
      });
    }

    function focusLayout(pid) {
      self.focusPhen = pid;
      self.nodes = self.nodes.filter(function (n) { return n.kind !== 'concept'; });
      self.links = self.links.filter(function (l) { return l.kind !== 'member' && l.kind !== 'edge'; });
      self.nodes.forEach(function (n) { n.pinned = n.id === pid; });
      var phen = nodeById(pid);
      if (phen) { phen.px = self.cx; phen.py = self.cy; phen.x = self.cx; phen.y = self.cy; }
      addConcepts(pid);
    }

    function selectPhenomenon(pid) {
      var already = self.nodes.some(function (n) { return n.kind === 'concept' && n.parent === pid; });
      if (!already) {
        focusLayout(pid);
      } else {
        drawAll();
      }
      self.nodeEls.forEach(function (btn, id) { btn.classList.toggle('selected', id === pid); });
      var data = state.derived.phenData.get(pid);
      var box = document.getElementById('map-empty');
      if (box) {
        box.classList.add('show');
        box.innerHTML = '<span><b>' + esc(data.phen.title) + '</b> · 개념 ' + data.conceptIds.length + '개를 펼쳤습니다. 개념을 누르면 설명이 열립니다.</span>' +
          '<button class="mini-btn" type="button" id="map-go">탐험 시작 →</button>';
        var goBtn = document.getElementById('map-go');
        if (goBtn) goBtn.addEventListener('click', function () { go('#/phen/' + encodeURIComponent(pid)); });
      }
    }

    function clearFocus() {
      self.focusPhen = null;
      self.nodes = self.nodes.filter(function (n) { return n.kind !== 'concept'; });
      self.links = self.links.filter(function (l) { return l.kind !== 'member' && l.kind !== 'edge'; });
      self.nodes.forEach(function (n) { n.pinned = false; });
      var box = document.getElementById('map-empty');
      if (box) box.classList.remove('show');
      layout();
    }

    function bindNode(btn, n) {
      btn.addEventListener('pointerdown', function (ev) {
        ev.stopPropagation();
        var rect = stage.getBoundingClientRect();
        var offsetX = ev.clientX - rect.left - (n.x * self.k + self.tx);
        var offsetY = ev.clientY - rect.top - (n.y * self.k + self.ty);
        self.drag = { node: n, id: n.id, sx: ev.clientX, sy: ev.clientY, ox: offsetX, oy: offsetY };
        self.moved = false;
        try { btn.setPointerCapture(ev.pointerId); } catch (e) { /* noop */ }
        ev.preventDefault();
      });
      btn.addEventListener('pointermove', function (ev) {
        if (!self.drag || self.drag.id !== n.id) return;
        if (Math.abs(ev.clientX - self.drag.sx) + Math.abs(ev.clientY - self.drag.sy) > 6) self.moved = true;
        var rect = stage.getBoundingClientRect();
        n.x = (ev.clientX - rect.left - self.tx - self.drag.ox) / self.k;
        n.y = (ev.clientY - rect.top - self.ty - self.drag.oy) / self.k;
        n.vx = 0; n.vy = 0;
        updatePositions();
      });
      function endDrag(ev) {
        if (!self.drag || self.drag.id !== n.id) return;
        self.drag = null;
        if (!self.focusPhen) {
          for (var i = 0; i < 26; i++) step(0.3 - i / 120);
        }
        updatePositions();
      }
      btn.addEventListener('pointerup', endDrag);
      btn.addEventListener('pointercancel', endDrag);
      btn.addEventListener('click', function (ev) {
        ev.stopPropagation();
        if (self.moved) { self.moved = false; return; }
        if (n.kind === 'domain') {
          state.domain = n.id;
          document.querySelectorAll('.chip[data-domain]').forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-domain') === n.id)); });
          var cards = document.getElementById('cards');
          if (cards) cards.innerHTML = cardsHtml();
          self.setDomainFilter(state.domain);
          var primary = (state.derived.domainPrimary.get(n.id) || []).length;
          toast(domainMeta(n.id).name + (primary ? ' · 현상 ' + primary + '개' : ' · 준비 중 (빈 영역)'));
          if (window.innerWidth < 760) {
            var section = document.getElementById('cards-section');
            if (section) section.scrollIntoView({ behavior: 'smooth', block: 'start' });
          }
        } else if (n.kind === 'phenomenon') {
          if (self.focusPhen === n.id) go('#/phen/' + encodeURIComponent(n.id));
          else selectPhenomenon(n.id);
        } else if (n.kind === 'concept') {
          openDrawer(n.conceptId);
        }
      });
    }

    function applyTransform() {
      updatePositions();
    }

    function resetView() {
      self.k = 1; self.tx = 0; self.ty = 0;
      clearFocus();
    }

    /* zoom & pan */
    stage.addEventListener('wheel', function (ev) {
      ev.preventDefault();
      var rect = stage.getBoundingClientRect();
      var px = ev.clientX - rect.left, py = ev.clientY - rect.top;
      var factor = Math.exp(-ev.deltaY * 0.0014);
      var k2 = Math.max(0.65, Math.min(2.6, self.k * factor));
      self.tx = px - (px - self.tx) * (k2 / self.k);
      self.ty = py - (py - self.ty) * (k2 / self.k);
      self.k = k2;
      applyTransform();
    }, { passive: false });

    stage.addEventListener('pointerdown', function (ev) {
      if (ev.target.closest('.mnode') || ev.target.closest('.map-empty')) return;
      self.pointers.set(ev.pointerId, { x: ev.clientX, y: ev.clientY });
      if (self.pointers.size === 1) {
        self.panStart = { x: ev.clientX, y: ev.clientY, tx: self.tx, ty: self.ty };
        stage.classList.add('dragging');
        try { stage.setPointerCapture(ev.pointerId); } catch (e) { /* noop */ }
      } else if (self.pointers.size === 2) {
        var pts = Array.from(self.pointers.values());
        self.pinchStart = {
          dist: Math.hypot(pts[0].x - pts[1].x, pts[0].y - pts[1].y) || 1,
          k: self.k, tx: self.tx, ty: self.ty
        };
      }
    });
    stage.addEventListener('pointermove', function (ev) {
      if (!self.pointers.has(ev.pointerId)) return;
      self.pointers.set(ev.pointerId, { x: ev.clientX, y: ev.clientY });
      if (self.pointers.size === 2 && self.pinchStart) {
        var rect = stage.getBoundingClientRect();
        var pts = Array.from(self.pointers.values());
        var dist = Math.hypot(pts[0].x - pts[1].x, pts[0].y - pts[1].y) || 1;
        var mx = (pts[0].x + pts[1].x) / 2 - rect.left;
        var my = (pts[0].y + pts[1].y) / 2 - rect.top;
        var k2 = Math.max(0.65, Math.min(2.6, self.pinchStart.k * (dist / self.pinchStart.dist)));
        self.tx = mx - (mx - self.pinchStart.tx) * (k2 / self.pinchStart.k);
        self.ty = my - (my - self.pinchStart.ty) * (k2 / self.pinchStart.k);
        self.k = k2;
        applyTransform();
      } else if (self.panStart) {
        self.tx = self.panStart.tx + (ev.clientX - self.panStart.x);
        self.ty = self.panStart.ty + (ev.clientY - self.panStart.y);
        applyTransform();
      }
    });
    function endPointer(ev) {
      self.pointers.delete(ev.pointerId);
      if (self.pointers.size < 2) self.pinchStart = null;
      if (self.pointers.size === 0) { self.panStart = null; stage.classList.remove('dragging'); }
    }
    stage.addEventListener('pointerup', endPointer);
    stage.addEventListener('pointercancel', endPointer);

    self.setDomainFilter = function (domain) {
      self.domainFilter = domain;
      applyFilter();
    };
    self.resetView = resetView;
    state.map = self;

    var reset = document.getElementById('map-reset');
    if (reset) reset.addEventListener('click', function () { resetView(); });

    measure();
    buildBase();
    layout();

    var resizeTimer = 0;
    var ro = new ResizeObserver(function () {
      clearTimeout(resizeTimer);
      resizeTimer = setTimeout(function () {
        var r = stage.getBoundingClientRect();
        if (!r.width) return;
        if (Math.abs(r.width - self.W) < 24 && Math.abs(r.height - self.H) < 24) return;
        var focus = self.focusPhen;
        measure();
        buildBase();
        self.k = 1; self.tx = 0; self.ty = 0;
        if (focus) focusLayout(focus); else layout();
      }, 220);
    });
    if (window.ResizeObserver) ro.observe(stage);
  }

  /* ------------------------------------------------------------------ 탐험 화면 */

  function renderExplorer() {
    var data = currentPhen();
    if (!data) { go('#/'); return; }
    var phen = data.phen;
    var secondary = (phen.secondary_domains || []).map(domainBadge).join('');

    appEl.innerHTML =
      '<div class="explorer">' +
      '<header class="ex-top"><div class="wrap">' +
      '<div class="ex-top-row">' +
      '<button class="back-btn" id="back" type="button" aria-label="홈으로">←</button>' +
      '<div class="ex-titles"><h1 class="ex-title">' + esc(phen.title) + '</h1>' +
      '<div class="ex-badges">' + domainBadge(phen.primary_domain) + secondary + reviewBadge(phen.review_status) + '</div></div>' +
      '</div>' +
      '<div class="levelbar" id="levelbar" role="group" aria-label="설명 수준"></div>' +
      '</div></header>' +

      '<main id="main"><div class="wrap"><div class="ex-grid">' +
      '<div class="ex-main">' +
      '<div class="crumbs" id="crumbs" aria-label="방문한 모듈 경로"></div>' +
      '<section class="module-card glass" id="module"></section>' +
      '<section class="side-card glass" id="relations"></section>' +
      '</div>' +
      '<aside class="ex-side">' +
      '<section class="side-card glass" id="overview"></section>' +
      '</aside>' +
      '</div></div></main></div>';

    document.getElementById('back').addEventListener('click', function () { go('#/'); });
    renderLevelBar();
    renderOverview();
    renderModule();
    renderRelations();
  }

  function renderLevelBar() {
    var bar = document.getElementById('levelbar');
    if (!bar) return;
    var visible = LEVELS.filter(function (l) { return !l.extra || state.extraLevels || state.level === l.id; });
    bar.innerHTML = visible.map(function (l) {
      return '<button class="leveltab' + (l.extra ? ' extra' : '') + '" type="button" data-level="' + l.id + '" aria-pressed="' + (state.level === l.id) + '">' + l.label + '</button>';
    }).join('') +
      '<button class="level-more" type="button" id="level-more">' + (state.extraLevels ? '유아·심화 접기' : '유아·심화 보기') + '</button>';

    bar.querySelectorAll('[data-level]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        state.level = btn.getAttribute('data-level');
        store('su.level', state.level);
        renderLevelBar();
        renderOverview();
        renderModule();
        if (state.drawerConceptId) renderDrawerBody();
      });
    });
    var more = document.getElementById('level-more');
    if (more) more.addEventListener('click', function () {
      state.extraLevels = !state.extraLevels;
      store('su.levelsExtra', String(state.extraLevels));
      renderLevelBar();
      renderOverview();
    });
  }

  function levelContentHtml(owner, kindLabel) {
    var lc = (owner.level_content || {})[state.level];
    var levelText = levelLabel(state.level);
    if (!lc || !lc.explanation) {
      var available = LEVELS.filter(function (l) {
        var x = (owner.level_content || {})[l.id];
        return x && x.explanation;
      });
      return '<div class="ov-empty"><b>' + levelText + '</b> 수준의 설명은 아직 작성되지 않았습니다. 데이터에 없는 설명을 화면이 만들지 않습니다.' +
        (available.length ? '<div class="ov-actions">' + available.map(function (l) {
          return '<button class="level-jump" type="button" data-jump="' + l.id + '">' + l.label + '</button>';
        }).join('') + '</div>' : '') + '</div>';
    }
    return '<div class="level-content">' +
      '<p class="explain">' + esc(lc.explanation) + '</p>' +
      (lc.equation ? '<div class="equation"><span class="eq-tag">' + esc(levelText) + ' 수준 식</span>' + esc(lc.equation) + '</div>' : '') +
      '</div>';
  }

  function analogyHtml(lc, levelText) {
    if (!lc || !lc.analogy) return '';
    var a = lc.analogy;
    return '<div class="analogy"><span class="a-label">' + esc(levelText) + ' 수준 비유</span>' +
      '<p>' + esc(a.text) + '</p>' +
      '<dl>' + (a.matched_aspects && a.matched_aspects.length ? '<dt>맞는 부분</dt><dd>' + a.matched_aspects.map(esc).join(' · ') + '</dd>' : '') +
      (a.limits && a.limits.length ? '<dt>한계</dt><dd>' + a.limits.map(esc).join(' · ') + '</dd>' : '') +
      '</dl></div>';
  }

  function sourceListHtml(ids) {
    var list = (ids || []).map(function (id) { return state.bundle.sources.get(id); }).filter(Boolean);
    if (!list.length) return '<p class="ov-empty">데이터에 연결된 출처가 없습니다.</p>';
    return '<ul class="src-list">' + list.map(function (s) {
      var meta = [s.author, s.institution, s.publisher, s.publication_year].filter(Boolean).join(' · ');
      var title = s.url ? '<a href="' + esc(s.url) + '" target="_blank" rel="noopener">' + esc(s.title) + '</a>' : '<span class="t">' + esc(s.title) + '</span>';
      return '<li>' + title + (meta ? '<span class="m">' + esc(meta) + '</span>' : '') +
        (s.doi ? '<span class="m">DOI ' + esc(s.doi) + '</span>' : '') + '</li>';
    }).join('') + '</ul>';
  }

  function renderOverview() {
    var el = document.getElementById('overview');
    var data = currentPhen();
    if (!el || !data) return;
    var phen = data.phen;
    var cps = (phen.cross_principles || []).map(function (id) { return state.bundle.crossPrinciples.get(id); }).filter(Boolean);

    el.innerHTML =
      '<h3>현상 개요 <span class="k">' + esc(levelLabel(state.level)) + ' 수준</span></h3>' +
      '<p class="ov-summary">' + esc(phen.summary) + '</p>' +

      '<div class="ov-block"><h4>관찰할 수 있는 조건</h4>' +
      ((phen.observation_conditions || []).length
        ? '<ul>' + phen.observation_conditions.map(function (t) { return '<li>' + esc(t) + '</li>'; }).join('') + '</ul>'
        : '<p class="ov-empty">데이터에 관찰 조건이 없습니다.</p>') + '</div>' +

      ((phen.safety_notes || []).length
        ? '<div class="ov-block safety"><h4>안전 안내</h4><ul>' + phen.safety_notes.map(function (t) { return '<li>' + esc(t) + '</li>'; }).join('') + '</ul></div>'
        : '') +

      '<div class="ov-block"><h4>' + esc(levelLabel(state.level)) + ' 수준 설명</h4>' +
      levelContentHtml(phen, '현상') +
      analogyHtml((phen.level_content || {})[state.level], levelLabel(state.level)) +
      '</div>' +

      (cps.length ? '<div class="ov-block"><h4>교차 원리</h4><div class="cp-chips">' +
        cps.map(function (cp) { return '<span class="cp-chip" title="' + esc(cp.definition) + '">' + esc(cp.name) + '</span>'; }).join('') +
        '</div><p class="cp-note">' + cps.map(function (cp) { return esc(cp.name) + ' — ' + esc(cp.definition); }).join(' ') + '</p></div>' : '') +

      '<details class="more"><summary>출처 ' + (phen.source_ids || []).length + '건</summary>' +
      sourceListHtml(phen.source_ids) + '</details>' +

      '<details class="more"><summary>데이터 정보</summary>' +
      '<div class="dl">' +
      '<dt>검수 상태</dt><dd>' + esc(phen.review_status) + '</dd>' +
      '<dt>모듈</dt><dd>' + phen.modules.length + '개 · 개념 ' + data.conceptIds.length + '개</dd>' +
      '<dt>교차 원리</dt><dd>' + (cps.length ? esc(cps.map(function (c) { return c.name; }).join(', ')) : '없음') + '</dd>' +
      '</div>' +
      ((phen.notes || '').trim() ? '<p class="ov-note">' + esc(phen.notes) + '</p>' : '') +
      '</details>';

    el.querySelectorAll('[data-jump]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        state.level = btn.getAttribute('data-jump');
        store('su.level', state.level);
        renderLevelBar(); renderOverview(); renderModule();
      });
    });
  }

  function crumbsHtml() {
    var data = currentPhen();
    return '<span class="crumb-label">탐험 경로</span>' + state.modulePath.map(function (id, i) {
      var mod = data.modulesById.get(id);
      var last = i === state.modulePath.length - 1;
      return (i ? '<span class="crumb-sep" aria-hidden="true">›</span>' : '') +
        '<button class="crumb" type="button" data-crumb="' + i + '" aria-current="' + last + '">' + esc(mod ? mod.title || mod.id : id) + '</button>';
    }).join('');
  }

  function moduleCardHtml() {
    var data = currentPhen();
    var mod = currentModule();
    if (!mod) return '<p class="ov-empty">모듈을 찾을 수 없습니다.</p>';
    var tag = principleMeta(mod.principle_tag);
    var concepts = (mod.concept_ids || []).map(function (id) {
      var c = state.bundle.concepts.get(id);
      if (!c) return '';
      var meta = categoryMeta(c.category);
      return '<button class="cchip" type="button" data-concept="' + esc(c.id) + '" style="--c:' + meta.color + '" title="' + esc(c.title + ' · ' + meta.ko) + '">' +
        '<i aria-hidden="true"></i>' + esc(c.title) + '<small>' + esc(meta.ko) + '</small></button>';
    }).join('');
    var activities = (mod.activity_ids || []).map(function (id) {
      var act = state.bundle.activities.get(id);
      if (!act) return '';
      return '<button class="activity-card" type="button" data-activity="' + esc(act.id) + '">' +
        '<span class="ac-icon" aria-hidden="true">⚗</span><span class="ac-text"><span class="ac-title">' + esc(act.title) + '</span>' +
        '<span class="ac-purpose">' + esc(act.purpose) + '</span></span><span class="ac-go" aria-hidden="true">›</span></button>';
    }).join('');

    var nav = '';
    var nextIds = mod.next_ids || [];
    var options = mod.next_options || [];
    var prev = state.modulePath.length > 1
      ? '<button class="btn ghost" type="button" data-nav="prev">← 이전 모듈</button>' : '';

    if (options.length) {
      nav = '<div class="branch"><span class="branch-label">다음 갈래 고르기</span>' +
        options.map(function (opt) {
          var target = data.modulesById.get(opt.target_id);
          if (!target) return '';
          var valid = nextIds.indexOf(opt.target_id) >= 0;
          return '<button class="branch-btn" type="button" data-goto="' + esc(opt.target_id) + '" style="--tag:' + tag.color + '"' + (valid ? '' : ' disabled') + '>' +
            '<span class="bi" aria-hidden="true">◇</span><span>' + esc(opt.label) + '</span><span class="bgo" aria-hidden="true">→</span></button>';
        }).join('') + '</div>';
    } else if (nextIds.length === 1) {
      var target = data.modulesById.get(nextIds[0]);
      nav = '<div class="branch"><span class="branch-label">다음 단계</span>' +
        '<button class="branch-btn" type="button" data-goto="' + esc(nextIds[0]) + '" style="--tag:' + tag.color + '">' +
        '<span class="bi" aria-hidden="true">→</span><span>' + esc(target ? target.title : nextIds[0]) + '</span><span class="bgo" aria-hidden="true">→</span></button></div>';
    } else if (nextIds.length > 1) {
      nav = '<div class="branch"><span class="branch-label">다음 단계를 고르세요</span>' +
        nextIds.map(function (id) {
          var target = data.modulesById.get(id);
          return '<button class="branch-btn" type="button" data-goto="' + esc(id) + '" style="--tag:' + tag.color + '">' +
            '<span class="bi" aria-hidden="true">◇</span><span>' + esc(target ? target.title : id) + '</span><span class="bgo" aria-hidden="true">→</span></button>';
        }).join('') + '</div>';
    } else {
      nav = '<div class="end-card"><div class="orb" aria-hidden="true">🌌</div><h3>이 현상의 탐험 경로 끝</h3>' +
        '<p>방문한 모듈 ' + state.modulePath.length + '개를 지나왔습니다. 다른 갈래는 현상 화면을 다시 열어 탐험할 수 있습니다.</p>' +
        '<div class="nav-row" style="justify-content:center"><button class="btn primary" type="button" data-nav="restart">처음부터 다시</button>' +
        '<button class="btn ghost" type="button" id="end-home">다른 현상 보기</button></div></div>';
    }

    return '<div class="module-meta"><span class="tag" style="--tag:' + tag.color + '">' + esc(tag.ko) + '</span>' +
      '<span class="tnum">' + esc(MODULE_TYPES[mod.type] || mod.type) + '</span></div>' +
      '<h2 class="module-title">' + esc(mod.title || mod.id) + '</h2>' +
      '<p class="module-prompt">' + esc(mod.learner_prompt || '') + '</p>' +
      (concepts ? '<div class="concept-strip"><span class="label">이 모듈의 개념</span><div class="concept-chips">' + concepts + '</div></div>' : '') +
      (activities ? '<div class="activities"><span class="label" style="font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--ink-faint)">탐구 활동</span>' + activities + '</div>' : '') +
      '<div class="module-nav">' + nav + (prev ? '<div class="nav-row">' + prev + '<span class="nav-hint">방문 경로를 따라 되돌아갑니다.</span></div>' : '') + '</div>';
  }

  function renderModule() {
    var el = document.getElementById('module');
    if (!el) return;
    el.innerHTML = moduleCardHtml();
    document.getElementById('crumbs').innerHTML = crumbsHtml();

    el.querySelectorAll('[data-activity]').forEach(function (btn) {
      btn.addEventListener('click', function () { openActivity(btn.getAttribute('data-activity')); });
    });
    el.querySelectorAll('[data-goto]').forEach(function (btn) {
      btn.addEventListener('click', function () { navigateModule(btn.getAttribute('data-goto')); });
    });
    el.querySelectorAll('[data-nav="prev"]').forEach(function (btn) {
      btn.addEventListener('click', function () { goBackModule(); });
    });
    el.querySelectorAll('[data-nav="restart"]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var data = currentPhen();
        state.modulePath = [data.phen.start_module_id];
        renderModule(); renderRelations(); window.scrollTo({ top: 0, behavior: 'smooth' });
      });
    });
    var endHome = document.getElementById('end-home');
    if (endHome) endHome.addEventListener('click', function () { go('#/'); });

    document.querySelectorAll('[data-crumb]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var i = parseInt(btn.getAttribute('data-crumb'), 10);
        state.modulePath = state.modulePath.slice(0, i + 1);
        renderModule(); renderRelations();
      });
    });
  }

  function navigateModule(targetId) {
    var data = currentPhen();
    var mod = currentModule();
    if (!data || !mod) return;
    if (!data.modulesById.has(targetId)) { toast('연결된 모듈을 찾을 수 없습니다.'); return; }
    if ((mod.next_ids || []).indexOf(targetId) < 0) {
      toast('이 모듈에서 바로 갈 수 있는 다음 단계가 아닙니다.');
      return;
    }
    state.modulePath.push(targetId);
    renderModule(); renderRelations();
    var crumbsEl = document.getElementById('crumbs');
    var headerEl = document.querySelector('.ex-top');
    if (crumbsEl) {
      var offset = (headerEl ? headerEl.getBoundingClientRect().height : 0) + 10;
      var y = crumbsEl.getBoundingClientRect().top + window.scrollY - offset;
      window.scrollTo({ top: Math.max(0, y), behavior: 'smooth' });
    }
  }

  function goBackModule() {
    if (state.modulePath.length < 2) return;
    state.modulePath.pop();
    renderModule(); renderRelations();
  }

  /* ------------------------------------------------------------------ 관계망 */

  function edgeKey(e) { return e.id; }

  function directEdges() {
    var data = currentPhen(); var mod = currentModule();
    if (!data || !mod) return [];
    var conceptSet = new Set(mod.concept_ids || []);
    var list = data.edges.filter(function (e) {
      if (e.source_id === data.phen.id || e.target_id === data.phen.id) {
        if (e.source_id === data.phen.id || e.target_id === data.phen.id) return true;
      }
      return conceptSet.has(e.source_id) || conceptSet.has(e.target_id);
    });
    var seen = new Set();
    return list.filter(function (e) {
      if (seen.has(edgeKey(e))) return false;
      seen.add(edgeKey(e));
      return true;
    }).sort(function (a, b) {
      var ac = conceptSet.has(a.source_id) || conceptSet.has(a.target_id) ? 0 : 1;
      var bc = conceptSet.has(b.source_id) || conceptSet.has(b.target_id) ? 0 : 1;
      return ac - bc || a.id.localeCompare(b.id);
    });
  }

  function allEcosystemEdges() {
    var data = currentPhen();
    if (!data) return [];
    return data.edges.slice().sort(function (a, b) {
      var ap = a.source_id === data.phen.id || a.target_id === data.phen.id ? 1 : 0;
      var bp = b.source_id === data.phen.id || b.target_id === data.phen.id ? 1 : 0;
      return ap - bp || a.id.localeCompare(b.id);
    });
  }

  function edgeHtml(edge) {
    var rel = relationMeta(edge.relation_type);
    var data = currentPhen();
    var directSet = new Set((currentModule() || {}).concept_ids || []);
    var isDirect = (edge.source_id === data.phen.id || edge.target_id === data.phen.id) ||
      directSet.has(edge.source_id) || directSet.has(edge.target_id);
    var source = state.bundle.phenomena.has(edge.source_id) ? state.bundle.phenomena.get(edge.source_id)
      : state.bundle.concepts.get(edge.source_id);
    var target = state.bundle.phenomena.has(edge.target_id) ? state.bundle.phenomena.get(edge.target_id)
      : state.bundle.concepts.get(edge.target_id);
    var sName = source ? source.title : edge.source_id;
    var tName = target ? target.title : edge.target_id;
    var arrow = rel.directed ? '→' : '↔';
    var dirLabel = rel.directed ? '방향 있음' : '방향 없음';

    var sAttrs = edge.source_id === data.phen.id ? ' data-phen-link="' + esc(edge.source_id) + '"' : ' data-concept="' + esc(edge.source_id) + '"';
    var tAttrs = edge.target_id === data.phen.id ? ' data-phen-link="' + esc(edge.target_id) + '"' : ' data-concept="' + esc(edge.target_id) + '"';

    return '<li class="edge' + (isDirect ? ' head' : '') + (rel.directed ? '' : ' undirected') + '">' +
      '<div class="edge-head"><span class="rel" style="--rc:' + rel.color + '">' + esc(edge.relation_type) + '</span>' +
      '<span class="rel-ko">' + esc(rel.ko) + '</span>' +
      '<span class="dir-chip">' + esc(dirLabel) + (rel.directed ? '' : ' · 점선') + '</span></div>' +
      '<div class="edge-pair"><button type="button"' + sAttrs + '>' + esc(sName) + '</button>' +
      '<span class="arrow" aria-hidden="true">' + arrow + '</span>' +
      '<button type="button"' + tAttrs + '>' + esc(tName) + '</button></div>' +
      '<p class="edge-desc' + ((edge.description || '').length > 110 ? ' clamp' : '') + '">' + esc(edge.description) + '</p>' +
      ((edge.description || '').length > 110 ? '<button class="edge-more" type="button">더 보기</button>' : '') +
      ((edge.conditions || []).length ? '<details class="edge-cond"><summary>적용 조건 ' + edge.conditions.length + '개</summary><ul>' +
        edge.conditions.map(function (c) { return '<li>' + esc(c) + '</li>'; }).join('') + '</ul></details>' : '') +
      '</li>';
  }

  function renderRelations() {
    var el = document.getElementById('relations');
    var data = currentPhen();
    if (!el || !data) return;
    var phenId = data.phen.id;
    var direct = directEdges();
    var moduleConceptEdges = direct.filter(function (e) { return e.source_id !== phenId && e.target_id !== phenId; });
    var phenEdges = direct.filter(function (e) { return e.source_id === phenId || e.target_id === phenId; });
    var all = allEcosystemEdges();

    function section(title, edges, hiddenCount, note) {
      if (!edges.length) return '';
      return '<h4 class="rel-group">' + title + ' <span>' + edges.length + '</span></h4>' +
        '<ul class="rel-list">' + edges.map(edgeHtml).join('') + '</ul>' +
        (note ? '<p class="rel-note">' + note + '</p>' : '');
    }

    var body = '';
    if (state.showAllEdges) {
      body = section('현상 전체 관계망', all, 0, '');
    } else {
      body = section('이 모듈의 개념', moduleConceptEdges, 0, '');
      var shownPhen = phenEdges.slice(0, 3);
      body += section('현상에 닿은 관계', shownPhen, phenEdges.length - shownPhen.length,
        phenEdges.length > shownPhen.length ? '현상에 닿은 관계 ' + phenEdges.length + '개 중 ' + shownPhen.length + '개를 보여 줍니다.' : '');
      if (!moduleConceptEdges.length && !phenEdges.length) {
        body = '<p class="side-empty">이 모듈의 개념과 현상 사이에 저장된 관계가 없습니다.' + (all.length ? ' 아래에서 전체 관계망을 펼쳐 볼 수 있습니다.' : '') + '</p>';
      }
    }

    var totalDirect = moduleConceptEdges.length + phenEdges.length;
    el.innerHTML = '<h3>관계망 <span class="k">' + (state.showAllEdges ? '전체 ' + all.length + '개' : '직접 연결 ' + totalDirect + '개') + '</span></h3>' +
      body +
      (all.length > totalDirect || state.showAllEdges
        ? '<button class="btn ghost rel-more" type="button" id="edge-toggle">' + (state.showAllEdges ? '직접 연결만 보기' : '전체 관계망 보기 (+' + (all.length - totalDirect) + ')') + '</button>'
        : '') +
      '<p class="rel-note">화살표(→)는 방향이 있는 관계, 점선(↔)은 방향이 없는 관계입니다. 설명은 데이터의 담당 역할 문장을 그대로 보여 줍니다.</p>';

    var toggle = document.getElementById('edge-toggle');
    if (toggle) toggle.addEventListener('click', function () {
      state.showAllEdges = !state.showAllEdges;
      renderRelations();
    });
    el.querySelectorAll('[data-phen-link]').forEach(function (btn) {
      btn.addEventListener('click', function () { go('#/phen/' + encodeURIComponent(btn.getAttribute('data-phen-link'))); });
    });
    el.querySelectorAll('.edge-more').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var p = btn.previousElementSibling;
        if (!p) return;
        var clamped = p.classList.toggle('clamp');
        btn.textContent = clamped ? '더 보기' : '접기';
      });
    });
  }

  /* ------------------------------------------------------------------ 개념 드로어 */

  function ensureScrim() {
    var scrim = document.querySelector('.scrim');
    if (!scrim) {
      scrim = document.createElement('div');
      scrim.className = 'scrim';
      scrim.addEventListener('click', function () { closeDrawer(); closeActivity(); });
      document.body.appendChild(scrim);
    }
    return scrim;
  }

  function ensureSheet() {
    var scrim = ensureScrim();
    var sheet = document.getElementById('concept-sheet');
    if (!sheet) {
      sheet = document.createElement('aside');
      sheet.id = 'concept-sheet';
      sheet.className = 'sheet';
      sheet.setAttribute('role', 'dialog');
      sheet.setAttribute('aria-modal', 'true');
      sheet.setAttribute('aria-labelledby', 'sheet-title');
      sheet.innerHTML = '<button class="sheet-grab" type="button" aria-label="닫기"></button>' +
        '<div class="sheet-head"><div class="sh-text"><h2 class="sheet-title" id="sheet-title"></h2><div class="sheet-badges" id="sheet-badges"></div></div>' +
        '<button class="close-btn" type="button" aria-label="닫기">✕</button></div>' +
        '<div class="sheet-body" id="sheet-body"></div>';
      document.body.appendChild(sheet);
      sheet.querySelector('.close-btn').addEventListener('click', function () { closeDrawer(); });
      sheet.querySelector('.sheet-grab').addEventListener('click', function () { closeDrawer(); });
    }
    return sheet;
  }

  function openDrawer(conceptId) {
    var c = state.bundle.concepts.get(conceptId);
    if (!c) return;
    state.lastFocus = document.activeElement;
    state.drawerConceptId = conceptId;
    var sheet = ensureSheet();
    ensureScrim().classList.add('open');
    sheet.classList.add('open');
    document.body.style.overflow = 'hidden';
    renderDrawerBody();
    var close = sheet.querySelector('.close-btn');
    if (close) close.focus();
  }

  function renderDrawerBody() {
    var sheet = document.getElementById('concept-sheet');
    if (!sheet || !state.drawerConceptId) return;
    var c = state.bundle.concepts.get(state.drawerConceptId);
    if (!c) { closeDrawer(); return; }
    var meta = categoryMeta(c.category);
    var d = domainMeta(c.primary_domain);
    var secondary = (c.secondary_domains || []).map(function (id) { return domainMeta(id).short; }).join(' · ');
    var cps = (c.cross_principles || []).map(function (id) { return state.bundle.crossPrinciples.get(id); }).filter(Boolean);
    var lc = (c.level_content || {})[state.level];

    sheet.querySelector('#sheet-title').textContent = c.title;
    sheet.querySelector('#sheet-badges').innerHTML =
      '<span class="domain-badge" style="--c:' + meta.color + '">' + esc(meta.ko) + ' · ' + esc(c.category) + '</span>' +
      reviewBadge(c.review_status) +
      '<span class="badge quiet">' + esc(SCI_STATUS[c.scientific_status] || c.scientific_status) + '</span>';

    var body = '';
    body += '<p class="def">' + esc(c.definition) + '</p>';
    body += '<dl class="dl">' +
      '<dt>주 영역</dt><dd>' + esc(d.name) + '</dd>' +
      (secondary ? '<dt>보조 영역</dt><dd>' + esc(secondary) + '</dd>' : '') +
      (cps.length ? '<dt>교차 원리</dt><dd>' + cps.map(function (x) { return esc(x.name); }).join(', ') + '</dd>' : '') +
      '</dl>';

    body += '<div class="sheet-sec"><h3>' + esc(levelLabel(state.level)) + ' 수준 설명</h3>' + levelContentHtml(c, '개념') + '</div>';
    var analogy = analogyHtml(lc, levelLabel(state.level));
    if (analogy) body += '<div class="sheet-sec"><h3>비유</h3>' + analogy + '</div>';

    if ((c.common_misconceptions || []).length) {
      body += '<div class="sheet-sec"><h3>흔한 오개념 ' + c.common_misconceptions.length + '개</h3><div class="mis">' +
        c.common_misconceptions.map(function (m) {
          return '<div class="mis-item"><span class="q">✕ ' + esc(m.misconception) + '</span>' +
            '<span class="w">왜 틀렸나: ' + esc(m.why_wrong) + '</span>' +
            '<span class="c">바로 알기: ' + esc(m.correct_explanation) + '</span>' +
            (m.check_question ? '<span class="k">확인 질문 · ' + esc(m.check_question) + '</span>' : '') + '</div>';
        }).join('') + '</div></div>';
    }

    body += '<div class="sheet-sec"><h3>출처 ' + (c.source_ids || []).length + '건</h3>' + sourceListHtml(c.source_ids) + '</div>';

    sheet.querySelector('#sheet-body').innerHTML = body;
    sheet.querySelectorAll('[data-jump]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        state.level = btn.getAttribute('data-jump');
        store('su.level', state.level);
        renderLevelBar(); renderOverview(); renderModule(); renderDrawerBody();
      });
    });
  }

  function closeDrawer(silent) {
    var sheet = document.getElementById('concept-sheet');
    var scrim = document.querySelector('.scrim');
    if (sheet) sheet.classList.remove('open');
    if (scrim && !document.querySelector('.modal.open')) scrim.classList.remove('open');
    if (!document.querySelector('.modal.open')) document.body.style.overflow = '';
    state.drawerConceptId = null;
    if (!silent && state.lastFocus && state.lastFocus.focus) {
      try { state.lastFocus.focus(); } catch (e) { /* noop */ }
    }
  }

  /* ------------------------------------------------------------------ 활동 모달 */

  function openActivity(id) {
    var act = state.bundle.activities.get(id);
    if (!act) return;
    state.lastFocus = document.activeElement;
    var modal = document.getElementById('activity-modal');
    if (!modal) {
      modal = document.createElement('div');
      modal.id = 'activity-modal';
      modal.className = 'modal';
      modal.setAttribute('role', 'dialog');
      modal.setAttribute('aria-modal', 'true');
      modal.setAttribute('aria-labelledby', 'act-title');
      document.body.appendChild(modal);
    }
    var vars = act.variables || {};
    var varBlock = function (label, arr) {
      return '<div class="var-row"><span class="vk">' + label + '</span><span class="vv">' + (arr && arr.length ? arr.map(esc).join(', ') : '—') + '</span></div>';
    };
    modal.innerHTML =
      '<div class="act-head"><div class="sh-text"><h2 class="sheet-title" id="act-title">' + esc(act.title) + '</h2>' +
      '<div class="sheet-badges"><span class="badge quiet">탐구 활동</span>' +
      (act.levels || []).map(function (l) { return '<span class="badge quiet">' + esc(levelLabel(l)) + '</span>'; }).join('') +
      reviewBadge(act.review_status) + '</div></div>' +
      '<button class="close-btn" type="button" aria-label="닫기" data-close-act>✕</button></div>' +
      '<div class="act-body">' +
      (act.purpose ? '<h4>목적</h4><p>' + esc(act.purpose) + '</p>' : '') +
      (act.question ? '<h4>탐구 질문</h4><p>' + esc(act.question) + '</p>' : '') +
      ((act.materials || []).length ? '<h4>준비물</h4><ul>' + act.materials.map(function (m) { return '<li>' + esc(m) + '</li>'; }).join('') + '</ul>' : '') +
      ((act.procedure || []).length ? '<h4>과정</h4><ol>' + act.procedure.map(function (m) { return '<li>' + esc(m) + '</li>'; }).join('') + '</ol>' : '') +
      '<h4>변수</h4><div class="vars">' + varBlock('조작', vars.manipulated) + varBlock('통제', vars.controlled) + varBlock('측정', vars.measured) + '</div>' +
      ((act.observation_points || []).length ? '<h4>관찰 포인트</h4><ul>' + act.observation_points.map(function (m) { return '<li>' + esc(m) + '</li>'; }).join('') + '</ul>' : '') +
      (act.interpretation ? '<h4>해석</h4><p>' + esc(act.interpretation) + '</p>' : '') +
      (act.scientific_explanation ? '<h4>과학적 설명</h4><p>' + esc(act.scientific_explanation) + '</p>' : '') +
      ((act.safety_notes || []).length ? '<h4>안전</h4><div class="safety"><ul>' + act.safety_notes.map(function (m) { return '<li>' + esc(m) + '</li>'; }).join('') + '</ul></div>' : '') +
      '<h4>출처</h4>' + sourceListHtml(act.source_ids) +
      '</div>';
    ensureScrim().classList.add('open');
    modal.classList.add('open');
    document.body.style.overflow = 'hidden';
    modal.querySelector('[data-close-act]').addEventListener('click', function () { closeActivity(); });
    var close = modal.querySelector('[data-close-act]');
    if (close) close.focus();
  }

  function closeActivity(silent) {
    var modal = document.getElementById('activity-modal');
    if (modal) modal.classList.remove('open');
    var sheetOpen = document.getElementById('concept-sheet') && document.getElementById('concept-sheet').classList.contains('open');
    var scrim = document.querySelector('.scrim');
    if (scrim && !sheetOpen) scrim.classList.remove('open');
    if (!sheetOpen) document.body.style.overflow = '';
    if (!silent && state.lastFocus && state.lastFocus.focus) {
      try { state.lastFocus.focus(); } catch (e) { /* noop */ }
    }
  }

  document.addEventListener('keydown', function (ev) {
    if (ev.key === 'Escape') {
      if (document.getElementById('activity-modal') && document.getElementById('activity-modal').classList.contains('open')) closeActivity();
      else if (state.drawerConceptId) closeDrawer();
    }
  });

  /* ------------------------------------------------------------------ 공통 위임 */

  document.addEventListener('click', function (ev) {
    var target = ev.target && ev.target.closest ? ev.target.closest('[data-concept]') : null;
    if (target) openDrawer(target.getAttribute('data-concept'));
  });

  /* ------------------------------------------------------------------ 시작 */

  boot();
})();
