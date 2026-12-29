(function () {
  var STORAGE_KEY = 'ds-color-scheme';
  var root = document.documentElement;
  var meta = document.querySelector('meta[name="color-scheme"]');
  var btn = document.getElementById('global-theme-toggle');
  var label = document.getElementById('global-theme-label');

  function getSystemTheme() {
    try {
      return window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
    } catch (e) {
      return 'light';
    }
  }

  function readStoredTheme() {
    try {
      var saved = window.localStorage.getItem(STORAGE_KEY);
      if (saved === 'light' || saved === 'dark') {
        return saved;
      }
    } catch (e) {
      return null;
    }
    return null;
  }

  function writeStoredTheme(theme) {
    try {
      var sys = getSystemTheme();
      if (theme === sys) {
        window.localStorage.removeItem(STORAGE_KEY);
        if (meta) meta.content = 'light dark';
      } else {
        window.localStorage.setItem(STORAGE_KEY, theme);
        if (meta) meta.content = theme;
      }
    } catch (e) {
      // Storage unavailable (sandboxed/private context): keep theme in memory only.
    }
  }

  function syncHexLabels(theme) {
    var nodes = document.querySelectorAll('[data-hex-light]');
    for (var i = 0; i < nodes.length; i += 1) {
      var el = nodes[i];
      var nextVal = theme === 'dark' ? el.getAttribute('data-hex-dark') : el.getAttribute('data-hex-light');
      if (nextVal) {
        el.textContent = nextVal;
      }
    }
  }

  function isKnownChildFrame(source) {
    var frames = document.querySelectorAll('iframe[data-ds-component-frame]');
    for (var i = 0; i < frames.length; i += 1) {
      if (frames[i].contentWindow === source) {
        return true;
      }
    }
    return false;
  }

  function isTrustedThemeMessage(event) {
    if (!event || !event.data || typeof event.data !== 'object') {
      return false;
    }
    if (event.data.type !== 'ds-theme') {
      return false;
    }
    if (event.data.theme !== 'light' && event.data.theme !== 'dark') {
      return false;
    }
    var currentOrigin = window.location && window.location.origin ? window.location.origin : 'null';
    if (currentOrigin !== 'null') {
      if (event.origin !== currentOrigin) {
        return false;
      }
    } else if (event.origin !== 'null') {
      return false;
    }
    return event.source === window.parent || event.source === window || isKnownChildFrame(event.source);
  }

  function applyTheme(theme, broadcast) {
    var resolved = theme === 'dark' ? 'dark' : 'light';
    root.dataset.theme = resolved;
    if (label) {
      label.textContent = resolved === 'dark' ? 'Dark' : 'Light';
    }
    if (btn) {
      btn.setAttribute('aria-pressed', String(resolved === 'dark'));
    }
    syncHexLabels(resolved);
    if (broadcast) {
      var targetOrigin = window.location && window.location.origin && window.location.origin !== 'null'
        ? window.location.origin
        : '*';
      var frames = document.querySelectorAll('iframe[data-ds-component-frame]');
      for (var i = 0; i < frames.length; i += 1) {
        try {
          frames[i].contentWindow.postMessage({ type: 'ds-theme', theme: resolved }, targetOrigin);
        } catch (e) {
          // Ignore cross-origin frame postMessage failures.
        }
      }
    }
  }

  var initial = readStoredTheme() || getSystemTheme();
  if (meta && (initial === 'light' || initial === 'dark')) {
    meta.content = readStoredTheme() ? initial : 'light dark';
  }
  applyTheme(initial, false);

  if (btn) {
    btn.addEventListener('click', function () {
      var current = root.dataset.theme === 'dark' ? 'dark' : 'light';
      var target = current === 'dark' ? 'light' : 'dark';
      writeStoredTheme(target);
      applyTheme(target, true);
    });
  }

  window.addEventListener('message', function (event) {
    if (!isTrustedThemeMessage(event)) {
      return;
    }
    if (meta) {
      meta.content = event.data.theme;
    }
    applyTheme(event.data.theme, false);
  });

  window.addEventListener('storage', function (event) {
    if (event.key === STORAGE_KEY) {
      var next = (event.newValue === 'light' || event.newValue === 'dark') ? event.newValue : getSystemTheme();
      if (meta) {
        meta.content = event.newValue || 'light dark';
      }
      applyTheme(next, true);
    }
  });

  // === Shared Accessible Tablist Controller (Component & Prototype Shells) ===
  var tablists = Array.prototype.slice.call(document.querySelectorAll('[role="tablist"]'));
  tablists.forEach(function (tablist) {
    var tabs = Array.prototype.slice.call(tablist.querySelectorAll('[role="tab"]'));
    if (!tabs.length) return;
    var tabIds = tabs.map(function (t) { return t.id; });
    var panels = Array.prototype.slice.call(document.querySelectorAll('[role="tabpanel"]')).filter(function (p) {
      return tabIds.indexOf(p.getAttribute('aria-labelledby')) !== -1;
    });

    function selectTab(nextTab, moveFocus) {
      tabs.forEach(function (tab) {
        var isSelected = tab === nextTab;
        tab.setAttribute('aria-selected', String(isSelected));
        tab.tabIndex = isSelected ? 0 : -1;
        if (typeof tab.toggleAttribute === 'function') {
          tab.toggleAttribute('focusgroupstart', isSelected);
        }
      });
      panels.forEach(function (panel) {
        var match = panel.getAttribute('aria-labelledby') === nextTab.id;
        if (match) panel.removeAttribute('hidden');
        else panel.setAttribute('hidden', 'until-found');
      });
      if (moveFocus) {
        nextTab.focus();
        if (typeof nextTab.scrollIntoView === 'function') {
          try { nextTab.scrollIntoView({ block: 'nearest', inline: 'nearest' }); } catch (e) {}
        }
      }
    }

    tabs.forEach(function (tab, index) {
      tab.addEventListener('click', function () { selectTab(tab, false); });
      tab.addEventListener('keydown', function (event) {
        var nextIndex = null;
        if (event.key === 'ArrowRight') nextIndex = (index + 1) % tabs.length;
        else if (event.key === 'ArrowLeft') nextIndex = (index - 1 + tabs.length) % tabs.length;
        else if (event.key === 'Home') nextIndex = 0;
        else if (event.key === 'End') nextIndex = tabs.length - 1;
        if (nextIndex !== null) {
          event.preventDefault();
          selectTab(tabs[nextIndex], true);
        }
      });
    });

    panels.forEach(function (panel) {
      panel.addEventListener('beforematch', function () {
        var ownerId = panel.getAttribute('aria-labelledby');
        var owner = ownerId ? document.getElementById(ownerId) : null;
        if (owner) selectTab(owner, false);
      });
    });
  });

  // === Shared Generic Filter Group Helper (e.g. Component State Reference filters) ===
  Array.prototype.slice.call(document.querySelectorAll('[data-filter-root]')).forEach(function (filterRoot) {
    var attrName = filterRoot.getAttribute('data-filter-attr') || 'data-size-filter';
    var buttons = Array.prototype.slice.call(filterRoot.querySelectorAll('[data-filter-value]'));
    buttons.forEach(function (b) {
      b.addEventListener('click', function () {
        var val = b.getAttribute('data-filter-value') || 'all';
        filterRoot.setAttribute(attrName, val);
        buttons.forEach(function (other) {
          other.setAttribute('aria-pressed', String(other === b));
        });
      });
    });
  });

  // === Agnostic Motion Showcase Controller (DESIGN.html Layer 7) ===
  var motionSection = document.getElementById('layer-7-motion');
  if (motionSection) {
    var reducedMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)');
    var speedMultiplier = 1;
    var rafHandles = typeof WeakMap === 'function' ? new WeakMap() : null;

    function parseBezier(str) {
      if (!str) return [0.2, 0.0, 0.0, 1.0];
      var parts = str.split(',').map(function (s) { return parseFloat(s.trim()); });
      if (parts.length === 4 && parts.every(function (n) { return !isNaN(n); })) {
        return parts;
      }
      return [0.2, 0.0, 0.0, 1.0];
    }

    function solveCubicBezier(t, pts) {
      var x1 = pts[0], y1 = pts[1], x2 = pts[2], y2 = pts[3];
      function bx(u) { return 3 * (1 - u) * (1 - u) * u * x1 + 3 * (1 - u) * u * u * x2 + u * u * u; }
      function by(u) { return 3 * (1 - u) * (1 - u) * u * y1 + 3 * (1 - u) * u * u * y2 + u * u * u; }
      var lo = 0, hi = 1, u = t;
      for (var i = 0; i < 14; i += 1) {
        u = (lo + hi) * 0.5;
        if (bx(u) < t) lo = u;
        else hi = u;
      }
      return { x: bx(u), y: by(u) };
    }

    function runRaf(keyEl, durationMs, onFrame, onDone) {
      if (rafHandles) {
        var prev = rafHandles.get(keyEl);
        if (prev) cancelAnimationFrame(prev);
      }
      var start = performance.now();
      var total = Math.max(60, durationMs * speedMultiplier);
      function tick(now) {
        var raw = Math.min(1, (now - start) / total);
        onFrame(raw);
        if (raw < 1) {
          var id = requestAnimationFrame(tick);
          if (rafHandles) rafHandles.set(keyEl, id);
        } else {
          if (rafHandles) rafHandles.delete(keyEl);
          if (onDone) onDone();
        }
      }
      var firstId = requestAnimationFrame(tick);
      if (rafHandles) rafHandles.set(keyEl, firstId);
    }

    function getTokenNum(varName, fallback) {
      if (!varName) return fallback;
      var raw = getComputedStyle(root).getPropertyValue(varName).trim();
      var parsed = parseFloat(raw);
      return isNaN(parsed) ? fallback : parsed;
    }

    function playDurationRow(row) {
      var fill = row.querySelector('.mt-bar-fill');
      var dot = row.querySelector('.mt-bar-dot');
      if (!fill || !dot) return;
      var fallbackMs = parseFloat(row.getAttribute('data-duration-ms')) || 150;
      var dur = getTokenNum(row.getAttribute('data-token'), fallbackMs);
      var pts = parseBezier(row.getAttribute('data-bezier'));
      runRaf(row, dur, function (t) {
        var eased = solveCubicBezier(t, pts).y;
        var clamped = Math.max(0, Math.min(1, eased));
        fill.style.transform = 'scaleX(' + clamped.toFixed(4) + ')';
        dot.style.left = (clamped * 100).toFixed(2) + '%';
      });
    }

    var durationRows = Array.prototype.slice.call(motionSection.querySelectorAll('[data-motion-row]'));
    durationRows.forEach(function (row) {
      row.addEventListener('click', function () { playDurationRow(row); });
      row.addEventListener('keydown', function (e) {
        if (e.key === 'Enter' || e.key === ' ') {
          e.preventDefault();
          playDurationRow(row);
        }
      });
    });

    var speedBtn = document.getElementById('btn-motion-speed');
    if (speedBtn) {
      speedBtn.addEventListener('click', function () {
        var slow = speedMultiplier === 1;
        speedMultiplier = slow ? 4 : 1;
        speedBtn.setAttribute('aria-pressed', String(slow));
        speedBtn.textContent = slow ? 'Speed: 0.25x' : 'Speed: 1x';
      });
    }

    var replayAllBtn = document.getElementById('btn-replay-durations');
    if (replayAllBtn) {
      replayAllBtn.addEventListener('click', function () {
        durationRows.forEach(playDurationRow);
      });
    }

    function playEasingBlock(block) {
      var track = block.querySelector('.mt-easing-track');
      var dot = block.querySelector('[data-easing-dot]');
      var linDot = block.querySelector('[data-linear-dot]');
      var svgPt = block.querySelector('[data-easing-point]');
      if (!track || !dot || !linDot || !svgPt) return;
      var pts = parseBezier(block.getAttribute('data-bezier'));
      var plotAttr = (block.getAttribute('data-plot') || '16,104,140,88,0,1').split(',').map(parseFloat);
      var x0 = plotAttr[0], yBottom = plotAttr[1], w = plotAttr[2], h = plotAttr[3], yMin = plotAttr[4], yMax = plotAttr[5];
      var ySpan = (yMax - yMin) || 1;
      runRaf(track, 650, function (t) {
        var pt = solveCubicBezier(t, pts);
        var pct = Math.max(0, Math.min(1, pt.y)) * 100;
        dot.style.left = pct.toFixed(2) + '%';
        linDot.style.left = (t * 100).toFixed(2) + '%';
        svgPt.setAttribute('cx', (x0 + w * pt.x).toFixed(2));
        svgPt.setAttribute('cy', (yBottom - h * ((pt.y - yMin) / ySpan)).toFixed(2));
      });
    }

    var easingBlocks = Array.prototype.slice.call(motionSection.querySelectorAll('[data-easing-block]'));
    easingBlocks.forEach(function (block) {
      var replayBtn = block.querySelector('[data-easing-replay]');
      if (replayBtn) {
        replayBtn.addEventListener('click', function () { playEasingBlock(block); });
      }
    });

    var replayAllEasings = document.getElementById('btn-replay-easings');
    if (replayAllEasings) {
      replayAllEasings.addEventListener('click', function () {
        easingBlocks.forEach(playEasingBlock);
      });
    }

    Array.prototype.slice.call(motionSection.querySelectorAll('[data-scale-replay]')).forEach(function (scaleBtn) {
      scaleBtn.addEventListener('click', function () {
        var inner = scaleBtn.querySelector('.mt-scale-inner');
        if (!inner) return;
        var mode = scaleBtn.getAttribute('data-scale-replay');
        var fallbackScale = parseFloat(scaleBtn.getAttribute('data-scale')) || 0.97;
        var scaleVal = getTokenNum(scaleBtn.getAttribute('data-token'), fallbackScale);
        var pts = parseBezier(scaleBtn.getAttribute('data-bezier'));
        scaleBtn.setAttribute('data-active', 'true');
        if (mode === 'press') {
          runRaf(scaleBtn, 280, function (t) {
            var p = t < 0.5 ? solveCubicBezier(t * 2, pts).y : solveCubicBezier((1 - t) * 2, pts).y;
            var sc = 1 - (1 - scaleVal) * p;
            inner.style.transform = 'scale(' + sc.toFixed(4) + ')';
          }, function () {
            inner.style.transform = 'scale(1)';
            scaleBtn.removeAttribute('data-active');
          });
        } else {
          runRaf(scaleBtn, 260, function (t) {
            var e = solveCubicBezier(t, pts).y;
            var sc = scaleVal + (1 - scaleVal) * e;
            inner.style.transform = 'scale(' + sc.toFixed(4) + ')';
            inner.style.opacity = (0.25 + 0.75 * Math.max(0, Math.min(1, e))).toFixed(3);
          }, function () {
            inner.style.transform = 'scale(1)';
            inner.style.opacity = '1';
            scaleBtn.removeAttribute('data-active');
          });
        }
      });
    });

    if ('IntersectionObserver' in window && (!reducedMotion || !reducedMotion.matches)) {
      var playedOnce = false;
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting && !playedOnce) {
            playedOnce = true;
            durationRows.forEach(playDurationRow);
            easingBlocks.forEach(playEasingBlock);
            io.disconnect();
          }
        });
      }, { threshold: 0.2 });
      io.observe(motionSection);
    }
  }
})();
