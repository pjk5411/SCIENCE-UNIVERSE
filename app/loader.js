/* SCIENCE UNIVERSE — 데이터 로더
 * 저장소의 JSON 파일만 읽는다. 데이터를 고치거나 새로 만들지 않는다.
 * app/manifest.json 의 base 기준 경로로 파일을 불러오고, ID 색인과 참조 검사를 만든 뒤 돌려준다.
 */
(function (global) {
  'use strict';

  var DATA_TYPES = ['phenomena', 'concepts', 'activities', 'edges', 'sources', 'crossPrinciples'];
  var LEVEL_KEYS = ['preschool', 'elementary', 'middle', 'high', 'university', 'advanced'];

  function DataError(message, detail) {
    var err = new Error(message);
    err.name = 'DataError';
    err.detail = detail || null;
    return err;
  }

  function isPlainObject(v) {
    return v !== null && typeof v === 'object' && !Array.isArray(v);
  }

  function addIssue(list, level, code, message) {
    list.push({ level: level, code: code, message: message });
  }

  async function fetchJson(url) {
    var res;
    try {
      res = await fetch(url, { cache: 'no-cache' });
    } catch (e) {
      throw DataError('fetch 실패: ' + url, { url: url, cause: String(e && e.message || e) });
    }
    if (!res.ok) {
      throw DataError('HTTP ' + res.status + ' · ' + url, { url: url, status: res.status });
    }
    var text = await res.text();
    try {
      return JSON.parse(text);
    } catch (e) {
      throw DataError('JSON 문법 오류: ' + url, { url: url, cause: String(e && e.message || e) });
    }
  }

  function resolveFile(manifestUrl, base, file) {
    var baseUrl = new URL(base || './', manifestUrl);
    return new URL(file, baseUrl).href;
  }

  async function loadManifest(manifestUrl) {
    if (global.location && global.location.protocol === 'file:') {
      throw DataError('file:// 로 열려 데이터를 읽을 수 없습니다.', { reason: 'file-protocol' });
    }
    return fetchJson(manifestUrl);
  }

  function index(list, type, sourceLabel, issues) {
    var map = new Map();
    (list || []).forEach(function (item) {
      if (!item || typeof item.id !== 'string' || !item.id) {
        addIssue(issues, 'error', 'missing-id', sourceLabel + ': id가 없는 항목이 있습니다.');
        return;
      }
      if (map.has(item.id)) {
        addIssue(issues, 'error', 'duplicate-id', sourceLabel + ': ID 중복 · ' + item.id);
        return;
      }
      map.set(item.id, item);
    });
    return map;
  }

  async function loadAll(options) {
    options = options || {};
    var manifestUrl = new URL(options.manifest || 'app/manifest.json', document.baseURI).href;
    var issues = [];
    var manifest = await loadManifest(manifestUrl);
    var base = manifest.base || './';

    var fileTasks = [];
    DATA_TYPES.forEach(function (type) {
      (manifest[type] || []).forEach(function (entry) {
        if (!entry || !entry.file) return;
        fileTasks.push({ type: type, entry: entry, url: resolveFile(manifestUrl, base, entry.file) });
      });
    });

    var results = await Promise.all(fileTasks.map(function (task) {
      return fetchJson(task.url).then(function (json) {
        task.json = json;
        return task;
      }).catch(function (err) {
        err.task = task;
        throw err;
      });
    }));

    var raw = { phenomena: [], concepts: [], activities: [], edges: [], sources: [], crossPrinciples: [] };
    results.forEach(function (task) {
      var json = task.json;
      if (task.type === 'edges') {
        if (!json || !Array.isArray(json.edges)) {
          addIssue(issues, 'error', 'bad-file', task.entry.file + ': edges 배열이 없습니다.');
          return;
        }
        json.edges.forEach(function (edge) {
          var copy = Object.assign({}, edge);
          copy.__file = task.entry.file;
          copy.__collection = task.entry.id;
          raw.edges.push(copy);
        });
      } else if (task.type === 'sources') {
        if (!json || !Array.isArray(json.sources)) {
          addIssue(issues, 'error', 'bad-file', task.entry.file + ': sources 배열이 없습니다.');
          return;
        }
        json.sources.forEach(function (source) {
          var copy = Object.assign({}, source);
          copy.__file = task.entry.file;
          raw.sources.push(copy);
        });
      } else if (task.type === 'crossPrinciples') {
        if (!json || !Array.isArray(json.cross_principles)) {
          addIssue(issues, 'error', 'bad-file', task.entry.file + ': cross_principles 배열이 없습니다.');
          return;
        }
        json.cross_principles.forEach(function (principle) {
          var copy = Object.assign({}, principle);
          copy.__file = task.entry.file;
          raw.crossPrinciples.push(copy);
        });
      } else {
        var items = Array.isArray(json) ? json : [json];
        items.forEach(function (item) {
          if (!isPlainObject(item)) {
            addIssue(issues, 'error', 'bad-item', task.entry.file + ': 항목이 객체가 아닙니다.');
            return;
          }
          var copy = Object.assign({}, item);
          copy.__file = task.entry.file;
          if (task.type === 'concepts') {
            copy.__scope = task.entry.scope === 'reference' ? 'reference' : 'core';
          }
          raw[task.type].push(copy);
        });
      }
    });

    var phenomena = index(raw.phenomena, 'phenomena', '현상', issues);
    var concepts = index(raw.concepts, 'concepts', '개념', issues);
    var activities = index(raw.activities, 'activities', '활동', issues);
    var sources = index(raw.sources, 'sources', '출처', issues);
    var crossPrinciples = index(raw.crossPrinciples, 'crossPrinciples', '교차 원리', issues);
    var edgeIds = new Set();
    raw.edges.forEach(function (edge) {
      if (!edge.id) addIssue(issues, 'error', 'missing-id', edge.__file + ': id가 없는 Edge가 있습니다.');
      else if (edgeIds.has(edge.id)) addIssue(issues, 'error', 'duplicate-id', 'Edge ID 중복 · ' + edge.id);
      else edgeIds.add(edge.id);
    });

    var stats = {
      phenomena: phenomena.size,
      concepts: concepts.size,
      coreConcepts: Array.from(concepts.values()).filter(function (c) { return c.__scope !== 'reference'; }).length,
      referenceConcepts: Array.from(concepts.values()).filter(function (c) { return c.__scope === 'reference'; }).length,
      activities: activities.size,
      edges: raw.edges.length,
      sources: sources.size,
      crossPrinciples: crossPrinciples.size,
      files: fileTasks.length,
      outOfScopeEdges: 0
    };

    /* ------- 참조 검사: 현상 → 모듈·개념·활동·출처·교차 원리 ------- */
    function requireText(obj, field, where) {
      if (typeof obj[field] !== 'string' || !obj[field].trim()) {
        addIssue(issues, 'error', 'missing-field', where + ': ' + field + '가 없습니다.');
      }
    }

    function checkSourceIds(owner, where) {
      (owner.source_ids || []).forEach(function (id) {
        if (!sources.has(id)) addIssue(issues, 'error', 'missing-source', where + ': 출처 ID를 찾을 수 없습니다 · ' + id);
      });
    }

    function checkConceptIds(list, where, allowReference) {
      (list || []).forEach(function (id) {
        var concept = concepts.get(id);
        if (!concept) {
          addIssue(issues, 'error', 'missing-concept', where + ': 개념 ID를 찾을 수 없습니다 · ' + id);
        } else if (!allowReference && concept.__scope === 'reference') {
          addIssue(issues, 'warn', 'reference-scope', where + ': 읽기 전용 참조 개념을 현상이 직접 씁니다 · ' + id);
        }
      });
    }

    phenomena.forEach(function (phen) {
      var where = '현상 ' + phen.id;
      ['title', 'summary', 'primary_domain', 'start_module_id'].forEach(function (field) {
        requireText(phen, field, where);
      });
      if (!Array.isArray(phen.modules) || phen.modules.length === 0) {
        addIssue(issues, 'error', 'missing-modules', where + ': modules 배열이 비어 있습니다.');
        return;
      }
      var byId = new Map();
      phen.modules.forEach(function (mod) {
        if (!mod || !mod.id) {
          addIssue(issues, 'error', 'missing-module-id', where + ': id 없는 모듈이 있습니다.');
          return;
        }
        if (byId.has(mod.id)) addIssue(issues, 'error', 'duplicate-id', where + ': 모듈 ID 중복 · ' + mod.id);
        else byId.set(mod.id, mod);
        if (!Array.isArray(mod.next_ids)) addIssue(issues, 'error', 'bad-next-ids', where + ' ' + mod.id + ': next_ids가 배열이 아닙니다.');
        if (mod.next_options && !Array.isArray(mod.next_options)) {
          addIssue(issues, 'error', 'bad-next-options', where + ' ' + mod.id + ': next_options가 배열이 아닙니다.');
        }
        checkConceptIds(mod.concept_ids, where + ' ' + mod.id, true);
        (mod.activity_ids || []).forEach(function (id) {
          if (!activities.has(id)) addIssue(issues, 'error', 'missing-activity', where + ' ' + mod.id + ': 활동 ID를 찾을 수 없습니다 · ' + id);
        });
        (mod.next_options || []).forEach(function (opt) {
          if (!opt || !opt.target_id) addIssue(issues, 'error', 'bad-option', where + ' ' + mod.id + ': target_id 없는 선택지');
          else if (!(mod.next_ids || []).includes(opt.target_id)) {
            addIssue(issues, 'error', 'option-not-in-next', where + ' ' + mod.id + ': 선택지 대상이 next_ids에 없습니다 · ' + opt.target_id);
          }
        });
      });
      (phen.modules || []).forEach(function (mod) {
        (mod.next_ids || []).forEach(function (id) {
          if (!byId.has(id)) addIssue(issues, 'error', 'missing-next', where + ' ' + mod.id + ': 다음 모듈 ID를 찾을 수 없습니다 · ' + id);
        });
      });
      if (!byId.has(phen.start_module_id)) {
        addIssue(issues, 'error', 'missing-start', where + ': start_module_id가 모듈에 없습니다 · ' + phen.start_module_id);
      } else {
        var seen = new Set();
        var stack = [phen.start_module_id];
        while (stack.length) {
          var cur = stack.pop();
          if (seen.has(cur)) continue;
          seen.add(cur);
          var mod = byId.get(cur);
          if (!mod) continue;
          (mod.next_ids || []).forEach(function (id) { stack.push(id); });
        }
        var unreachable = Array.from(byId.keys()).filter(function (id) { return !seen.has(id); });
        if (unreachable.length) {
          addIssue(issues, 'warn', 'unreachable-module', where + ': 시작점에서 도달할 수 없는 모듈 · ' + unreachable.join(', '));
        }
      }
      (phen.activity_ids || []).forEach(function (id) {
        if (!activities.has(id)) addIssue(issues, 'error', 'missing-activity', where + ': 활동 ID를 찾을 수 없습니다 · ' + id);
      });
      checkSourceIds(phen, where);
      (phen.cross_principles || []).forEach(function (id) {
        if (!crossPrinciples.has(id)) addIssue(issues, 'error', 'missing-cross-principle', where + ': 교차 원리 ID를 찾을 수 없습니다 · ' + id);
      });
      if (isPlainObject(phen.level_content)) {
        var missing = LEVEL_KEYS.filter(function (k) { return !phen.level_content[k]; });
        if (missing.length) addIssue(issues, 'warn', 'level-keys', where + ': level_content 키 누락 · ' + missing.join(', '));
      }
      if (isPlainObject(phen.level_content)) {
        LEVEL_KEYS.forEach(function (level) {
          var lc = phen.level_content[level];
          if (lc && lc.analogy && (!Array.isArray(lc.analogy.matched_aspects) || !Array.isArray(lc.analogy.limits))) {
            addIssue(issues, 'warn', 'analogy-shape', where + ' ' + level + ': analogy 하위 키가 불완전합니다.');
          }
        });
      }
    });

    concepts.forEach(function (concept) {
      var where = '개념 ' + concept.id;
      ['title', 'definition', 'category', 'primary_domain', 'scientific_status', 'review_status'].forEach(function (field) {
        requireText(concept, field, where);
      });
      checkSourceIds(concept, where);
      (concept.cross_principles || []).forEach(function (id) {
        if (!crossPrinciples.has(id)) addIssue(issues, 'error', 'missing-cross-principle', where + ': 교차 원리 ID를 찾을 수 없습니다 · ' + id);
      });
    });

    activities.forEach(function (activity) {
      var where = '활동 ' + activity.id;
      requireText(activity, 'title', where);
      (activity.phenomenon_ids || []).forEach(function (id) {
        if (!phenomena.has(id)) addIssue(issues, 'error', 'missing-phenomenon', where + ': 현상 ID를 찾을 수 없습니다 · ' + id);
      });
      checkConceptIds(activity.concept_ids, where, true);
      checkSourceIds(activity, where);
    });

    var phenomenonIds = new Set(Array.from(phenomena.keys()));
    var outOfScopeEdges = [];
    raw.edges.forEach(function (edge) {
      var where = 'Edge ' + edge.id;
      ['source_id', 'target_id', 'relation_type'].forEach(function (field) {
        requireText(edge, field, where);
      });
      var outOfScope = false;
      [edge.source_id, edge.target_id].forEach(function (id) {
        if (!id || concepts.has(id) || phenomenonIds.has(id)) return;
        if (id.indexOf('phen-') === 0) {
          /* MVP에 싣지 않은 현상을 가리키는 Edge: 데이터 오류가 아니라 로딩 범위 밖이다. */
          outOfScope = true;
        } else {
          addIssue(issues, 'error', 'missing-endpoint', where + ': Edge 끝점을 찾을 수 없습니다 · ' + id);
        }
      });
      if (outOfScope) {
        edge.__skip = true;
        outOfScopeEdges.push(edge.id);
        return;
      }
      if (edge.source_id && edge.target_id && edge.source_id === edge.target_id) {
        addIssue(issues, 'error', 'self-edge', where + ': 시작과 끝이 같습니다.');
      }
      checkSourceIds(edge, where);
    });

    if (outOfScopeEdges.length) {
      addIssue(issues, 'info', 'out-of-scope-edges',
        'MVP에 포함하지 않은 현상을 가리키는 Edge ' + outOfScopeEdges.length + '건은 화면에 싣지 않았습니다 · ' + outOfScopeEdges.join(', '));
    }

    var errors = issues.filter(function (i) { return i.level === 'error'; });
    var warnings = issues.filter(function (i) { return i.level === 'warn'; });
    var infos = issues.filter(function (i) { return i.level === 'info'; });
    stats.outOfScopeEdges = outOfScopeEdges.length;

    return {
      manifest: manifest,
      manifestUrl: manifestUrl,
      phenomena: phenomena,
      concepts: concepts,
      activities: activities,
      edges: raw.edges.filter(function (e) { return !e.__skip; }),
      sources: sources,
      crossPrinciples: crossPrinciples,
      issues: issues,
      errors: errors,
      warnings: warnings,
      infos: infos,
      stats: stats
    };
  }

  global.SUData = { loadAll: loadAll, LEVEL_KEYS: LEVEL_KEYS };
})(window);
