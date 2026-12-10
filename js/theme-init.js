// Runs in <head> before paint so the page never flashes the wrong theme or language.
// Defaults: light theme, Portuguese. A choice made with the toggles is remembered.
(function () {
  var root = document.documentElement;
  var theme = 'light';
  var lang = 'pt';
  try {
    theme = localStorage.getItem('theme') || 'light';
    lang = localStorage.getItem('lang') || 'pt';
  } catch (e) {}
  root.setAttribute('data-theme', theme === 'dark' ? 'dark' : 'light');
  root.setAttribute('data-lang', lang === 'en' ? 'en' : 'pt');
  root.setAttribute('lang', lang === 'en' ? 'en' : 'pt-BR');
})();
