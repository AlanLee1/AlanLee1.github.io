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
      var en = root.getAttribute('data-lang') === 'en';
      var label = open ? (en ? 'Close menu' : 'Fechar menu') : (en ? 'Open menu' : 'Abrir menu');
      menuBtn.setAttribute('aria-label', label);
      menuBtn.dataset.ptAriaLabel = open ? 'Fechar menu' : 'Abrir menu';
      menuBtn.setAttribute('data-en-aria-label', open ? 'Close menu' : 'Open menu');
    };
    menuBtn.addEventListener('click', function () {
      setOpen(!header.classList.contains('is-open'));
    });
    header.querySelectorAll('.mobile-menu a').forEach(function (a) {
      a.addEventListener('click', function () { setOpen(false); });
    });
  }

  // ---- PT / EN -------------------------------------------------------------
  // Both languages are in the markup ([data-i18n] spans); CSS shows the one matching
  // <html data-lang>. Attributes with an English variant carry data-en-<attr>.
  var I18N_ATTRS = ['aria-label', 'alt', 'title'];
  var metaDesc = document.querySelector('meta[name="description"]');
  var original = {
    title: root.dataset.titlePt || document.title,
    desc: metaDesc ? metaDesc.getAttribute('content') : ''
  };

  var applyLang = function (lang) {
    var en = lang === 'en';
    root.setAttribute('data-lang', en ? 'en' : 'pt');
    root.setAttribute('lang', en ? 'en' : 'pt-BR');
    document.title = en && root.dataset.titleEn ? root.dataset.titleEn : original.title;
    if (metaDesc) metaDesc.setAttribute('content', en && root.dataset.descEn ? root.dataset.descEn : original.desc);

    I18N_ATTRS.forEach(function (name) {
      document.querySelectorAll('[data-en-' + name + ']').forEach(function (el) {
        var key = 'pt' + name.replace(/-./g, function (m) { return m[1].toUpperCase(); });
        if (!(key in el.dataset)) el.dataset[key] = el.getAttribute(name) || '';
        el.setAttribute(name, en ? el.getAttribute('data-en-' + name) : el.dataset[key]);
      });
    });

    document.querySelectorAll('.lang-toggle button').forEach(function (b) {
      b.setAttribute('aria-pressed', String(b.dataset.lang === (en ? 'en' : 'pt')));
    });
  };

  document.querySelectorAll('.lang-toggle button').forEach(function (btn) {
    btn.addEventListener('click', function () {
      applyLang(btn.dataset.lang);
      try { localStorage.setItem('lang', btn.dataset.lang); } catch (e) {}
    });
  });
  applyLang(root.getAttribute('data-lang'));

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
