// Theme toggle, mobile menu, PT/EN switch state, scroll-spy and image fallbacks.
(function () {
  var root = document.documentElement;

  // ---- Theme ---------------------------------------------------------------
  document.querySelectorAll('[data-theme-toggle]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      try { localStorage.setItem('theme', next); } catch (e) {}
    });
  });

  // ---- Mobile menu ---------------------------------------------------------
  var header = document.querySelector('.site-header');
  var menuBtn = document.querySelector('.menu-toggle');
  if (header && menuBtn) {
    var setOpen = function (open) {
      header.classList.toggle('is-open', open);
      menuBtn.setAttribute('aria-expanded', String(open));
      menuBtn.setAttribute('aria-label', open ? 'Fechar menu' : 'Abrir menu');
    };
    menuBtn.addEventListener('click', function () {
      setOpen(!header.classList.contains('is-open'));
    });
    header.querySelectorAll('.mobile-menu a').forEach(function (a) {
      a.addEventListener('click', function () { setOpen(false); });
    });
  }

  // ---- PT / EN -------------------------------------------------------------
  // Only Portuguese copy exists for now; the switch keeps its pressed state.
  document.querySelectorAll('.lang-toggle').forEach(function (group) {
    var buttons = group.querySelectorAll('button');
    buttons.forEach(function (btn) {
      btn.addEventListener('click', function () {
        document.querySelectorAll('.lang-toggle button').forEach(function (b) {
          b.setAttribute('aria-pressed', String(b.dataset.lang === btn.dataset.lang));
        });
      });
    });
  });

  // ---- Scroll-spy (home only) ---------------------------------------------
  var spyLinks = document.querySelectorAll('[data-spy]');
  if (spyLinks.length) {
    var sections = [];
    spyLinks.forEach(function (link) {
      var el = document.getElementById(link.dataset.spy);
      if (el && sections.indexOf(el) === -1) sections.push(el);
    });
    var setActive = function (id) {
      spyLinks.forEach(function (link) {
        if (link.dataset.spy === id) link.setAttribute('aria-current', 'location');
        else link.removeAttribute('aria-current');
      });
    };
    var ticking = false;
    var update = function () {
      ticking = false;
      // Active = the last section whose top has passed just below the sticky header.
      var line = header ? header.offsetHeight + 120 : 120;
      var current = sections[0];
      sections.forEach(function (s) {
        if (s.getBoundingClientRect().top <= line) current = s;
      });
      // At the very bottom, the last section wins even if it is short.
      if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 2) {
        current = sections[sections.length - 1];
      }
      setActive(current.id);
    };
    window.addEventListener('scroll', function () {
      if (!ticking) { ticking = true; requestAnimationFrame(update); }
    }, { passive: true });
    update();
  }

  // ---- Missing images ------------------------------------------------------
  // Photos live in assets/img/. Until a file is added, show the labelled placeholder.
  document.querySelectorAll('.media img').forEach(function (img) {
    var markMissing = function () { img.closest('.media').classList.add('is-missing'); };
    if (img.complete && img.naturalWidth === 0) markMissing();
    else img.addEventListener('error', markMissing);
  });

  // Decorative illustrations that haven't been exported yet simply disappear.
  document.querySelectorAll('img.deco').forEach(function (img) {
    var hide = function () { img.style.display = 'none'; };
    if (img.complete && img.naturalWidth === 0) hide();
    else img.addEventListener('error', hide);
  });
})();
