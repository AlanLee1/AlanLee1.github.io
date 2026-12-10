# Portfólio — Alan Lee

Static site (HTML + CSS + JS, no build step). Open `index.html`, or serve the folder:

```bash
python -m http.server 5173
```

## Pages

| File | Page |
| --- | --- |
| `index.html` | Home: Sobre, Stack, Trajetória, Portfólio, Contato |
| `profissionais.html` | Projetos Profissionais |
| `pessoais.html` | Projetos Pessoais |
| `artigos.html` | Artigos |
| `palestras.html` | Palestras + Eventos |
| `certificacoes.html` | Certificações |

Styles: `css/styles.css` (light/dark tokens at the top). Behaviour: `js/main.js` (theme toggle saved in `localStorage`, mobile menu, scroll-spy, image fallbacks). `js/theme-init.js` sets the theme before the page paints.

## Images still to add

Until a file is added, a gray `[Imagem]` placeholder shows in its place. Each decorative illustration is simply hidden until its file exists.

- `assets/img/foto.jpg`: home portrait
- `assets/img/projetos/`: `gemeo-digital.jpg`, `turismo.jpg`, `plataforma.jpg`, `moradias.jpg`, `sombra-digital.jpg`
- `assets/img/palestras/`: `latinoware-2026.jpg`, `ieee-2025.jpg`, `latinoware-2025.jpg`, `latinoware-2024.jpg`, `contece-2023.jpg`, `semana-academica-2023.jpg`
- `assets/illustrations/`: `rotor-light.svg` / `rotor-dark.svg` (home hero), `mic-light.svg` / `mic-dark.svg` (Palestras)

The ASP.NET, .NET Core and PostgreSQL icons load from the devicon CDN (jsDelivr). Every other icon is in `assets/icons/`.

## Placeholders from the design

These links still point to `#`: Abrir PDF, Assistir no YouTube, Ver no GitHub, Verificar credencial / Ver certificado, Baixar CV and YouTube in Contato. Projetos Pessoais and the Eventos list still hold the bracketed placeholder text. The EN button is a visual toggle only, because there is no English copy yet.
