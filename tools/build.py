# Generator for the static pages (shared header/footer/backgrounds, PT/EN copy).
import sys, pathlib

OUT = pathlib.Path(sys.argv[1])
SITE = 'https://alanlee1.github.io/'


def t(pt, en=None):
    """Bilingual text: both spans are in the page, CSS shows the active language."""
    if en is None or en == pt:
        return pt
    return f'<span data-i18n="pt">{pt}</span><span data-i18n="en">{en}</span>'


def attr(name, pt, en):
    """Attribute with an English variant that js/main.js swaps in."""
    return f'{name}="{pt}" data-en-{name}="{en}"'


ICON = {
    'sun': '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M4.93 19.07l1.41-1.41M17.66 6.34l1.41-1.41"/></svg>',
    'menu': '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    'back': '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m12 19-7-7 7-7"/><path d="M19 12H5"/></svg>',
    'briefcase': '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 12h.01"/><path d="M16 6V4a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v2"/><path d="M22 13a18.15 18.15 0 0 1-20 0"/><rect width="20" height="14" x="2" y="6" rx="2"/></svg>',
    'cap': '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21.42 10.922a1 1 0 0 0-.019-1.838L12.83 5.18a2 2 0 0 0-1.66 0L2.6 9.08a1 1 0 0 0 0 1.832l8.57 3.908a2 2 0 0 0 1.66 0z"/><path d="M22 10v6"/><path d="M6 12.5V16a6 3 0 0 0 12 0v-3.5"/></svg>',
    'building': '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12h4"/><path d="M10 8h4"/><path d="M14 21v-3a2 2 0 0 0-4 0v3"/><path d="M6 10H4a2 2 0 0 0-2 2v7a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-2"/><path d="M6 21V5a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v16"/></svg>',
    'code': '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m18 16 4-4-4-4"/><path d="m6 8-4 4 4 4"/><path d="m14.5 4-5 16"/></svg>',
    'file': '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"/><path d="M14 2v5a1 1 0 0 0 1 1h5"/><path d="M10 9H8"/><path d="M16 13H8"/><path d="M16 17H8"/></svg>',
    'talk': '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 3h20"/><path d="M21 3v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V3"/><path d="m7 21 5-5 5 5"/></svg>',
    'award': '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m15.477 12.89 1.515 8.526a.5.5 0 0 1-.81.47l-3.58-2.687a1 1 0 0 0-1.197 0l-3.586 2.686a.5.5 0 0 1-.81-.469l1.514-8.526"/><circle cx="12" cy="8" r="6"/></svg>',
    'pulse': '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 12h-2.48a2 2 0 0 0-1.93 1.46l-2.35 8.36a.25.25 0 0 1-.48 0L9.24 2.18a.25.25 0 0 0-.48 0l-2.35 8.36A2 2 0 0 1 4.49 12H2"/></svg>',
    'github': '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 22v-4a4.8 4.8 0 0 0-1-3.5c3 0 6-2 6-5.5.08-1.25-.27-2.48-1-3.5.28-1.15.28-2.35 0-3.5 0 0-1 0-3 1.5-2.64-.5-5.36-.5-8 0C6 2 5 2 5 2c-.3 1.15-.3 2.35 0 3.5A5.403 5.403 0 0 0 4 9c0 3.5 3 5.5 6 5.5-.39.49-.68 1.05-.85 1.65-.17.6-.22 1.23-.15 1.85v4"/><path d="M9 18c-4.51 2-5-2-7-2"/></svg>',
    'youtube': '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2.5 17a24.12 24.12 0 0 1 0-10 2 2 0 0 1 1.4-1.4 49.56 49.56 0 0 1 16.2 0A2 2 0 0 1 21.5 7a24.12 24.12 0 0 1 0 10 2 2 0 0 1-1.4 1.4 49.55 49.55 0 0 1-16.2 0A2 2 0 0 1 2.5 17"/><path d="m10 15 5-3-5-3z"/></svg>',
    'external': '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 3h6v6"/><path d="M10 14 21 3"/><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/></svg>',
    'download': '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 15V3"/><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><path d="m7 10 5 5 5-5"/></svg>',
}

AXES = '<svg class="deco {cls}" aria-hidden="true" focusable="false" viewBox="0 0 96 84" stroke="currentColor" fill="none" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"><path d="M44 48V10M44 48L78.6 68M44 48L9.4 68"/><path d="M40 16L44 9L48 16M71 66L79 68.5L75 61M17 66L9 68.5L13 61"/><circle cx="44" cy="48" r="3" fill="var(--accent)" stroke="none" opacity="0.55"/><text x="50" y="14" font-family="Inter,sans-serif" font-size="11" fill="currentColor" stroke="none">Y</text><text x="82" y="74" font-family="Inter,sans-serif" font-size="11" fill="currentColor" stroke="none">X</text><text x="0" y="80" font-family="Inter,sans-serif" font-size="11" fill="currentColor" stroke="none">Z</text></svg>'

BG = '<svg class="page-bg" aria-hidden="true" focusable="false"><defs><pattern id="bgIso" width="60" height="34.64" patternUnits="userSpaceOnUse"><path d="M0 0L60 34.64M0 34.64L60 0" stroke="currentColor" fill="none" stroke-width="1"/></pattern><linearGradient id="bgFade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff"/><stop offset="0.13" stop-color="#fff"/><stop offset="0.24" stop-color="#262626"/><stop offset="0.76" stop-color="#262626"/><stop offset="0.87" stop-color="#fff"/><stop offset="1" stop-color="#fff"/></linearGradient><mask id="bgMask"><rect width="100%" height="100%" fill="url(#bgFade)"/></mask></defs><rect width="100%" height="100%" fill="url(#bgIso)" mask="url(#bgMask)" opacity="0.4"/></svg>'

# Wireframe construction truck, drawn in the same line style as the page illustrations.
TRUCK = '''<svg class="construction__art" viewBox="0 0 260 160" role="img" aria-label="Ilustração em wireframe de um caminhão de obra" data-en-aria-label="Wireframe illustration of a construction truck" stroke="currentColor" fill="none" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round">
<path d="M8 140H252"/>
<path d="M20 146H60M200 146H240" stroke-dasharray="4 6" opacity="0.6"/>
<path d="M44 58L40 104H148L156 50Z"/>
<path d="M64 104L66 56M88 104L91 54M112 104L116 52M136 104L140 51" stroke-dasharray="3 5" opacity="0.7"/>
<path d="M46 58C70 34 118 26 156 50" stroke-dasharray="4 5"/>
<path d="M64 44C74 38 86 36 96 38M110 36C122 36 134 40 142 44" opacity="0.6"/>
<path d="M30 104H214V116H30Z"/>
<path d="M156 104V64H190L212 92V104"/>
<path d="M162 70H186L202 90H162Z" opacity="0.8"/>
<path d="M172 64V56H184V64" />
<rect x="174" y="58" width="8" height="5" rx="1" fill="var(--accent)" stroke="none" opacity="0.7"/>
<path d="M128 104L112 76" stroke="var(--accent)" stroke-width="2.2" opacity="0.7"/>
<circle cx="70" cy="122" r="16"/><circle cx="70" cy="122" r="6"/>
<circle cx="182" cy="122" r="16"/><circle cx="182" cy="122" r="6"/>
<path d="M214 104H220V112H214"/>
<path d="M228 140L236 108L244 140Z"/><path d="M231 128H241M233 118H239"/>
<circle cx="44" cy="58" r="3" fill="var(--accent)" stroke="none" opacity="0.55"/>
<circle cx="156" cy="50" r="3" fill="var(--accent)" stroke="none" opacity="0.55"/>
<circle cx="8" cy="140" r="3" fill="var(--accent)" stroke="none" opacity="0.55"/>
<circle cx="252" cy="140" r="3" fill="var(--accent)" stroke="none" opacity="0.55"/>
</svg>'''


def _skyline():
    p = ['<path d="M0 108H1440"/>', '<path d="M340 56H1010M340 62H1010M340 56L300 108M340 84H1000" stroke-dasharray="4 6" opacity="0.7"/>']
    p += ['<path d="M%d 62V108" opacity="0.8"/>' % x for x in range(346, 995, 24)]
    p.append('<path d="M1010 56H1272M1010 62H1272M1010 56V108"/>')
    p += ['<rect x="%d" y="62" width="30" height="14" rx="2"/>' % x for x in range(1026, 1227, 40)]
    p.append('<path d="M1010 76C1100 82 1200 98 1290 108"/>')
    p += ['<path d="M%d 80C%d 90 %d 100 %d 108" stroke-dasharray="3 6" opacity="0.7"/>' % (x, x + 22, x + 44, x + 66) for x in range(1040, 1201, 40)]
    for d in (0, 1200):
        p += [
            '<path d="M%g 108L%g 30L%g 108"/>' % (122 + d, 140 + d, 158 + d),
            '<path d="M%g 44H%g M%g 58H%g"/>' % (118 + d, 162 + d, 124 + d, 156 + d),
            '<path d="M%g 52H%g"/>' % (134.9 + d, 145.1 + d),
            '<path d="M%g 66H%g"/>' % (131.7 + d, 148.3 + d),
            '<path d="M%g 80H%g"/>' % (128.5 + d, 151.5 + d),
            '<path d="M%g 95H%g"/>' % (125 + d, 155 + d),
            '<path d="M%g 30L%g 52M%g 30L%g 52" opacity="0.7"/>' % (140 + d, 145.1 + d, 140 + d, 134.9 + d),
            '<path d="M%g 52L%g 66M%g 52L%g 66" opacity="0.7"/>' % (134.9 + d, 148.3 + d, 145.1 + d, 131.7 + d),
            '<path d="M%g 66L%g 80M%g 66L%g 80" opacity="0.7"/>' % (131.7 + d, 151.5 + d, 148.3 + d, 128.5 + d),
            '<path d="M%g 80L%g 95M%g 80L%g 95" opacity="0.7"/>' % (128.5 + d, 155 + d, 151.5 + d, 125 + d),
        ]
    p.append('<path d="M118 44C80 50 40 54 0 52M122 58C80 64 40 68 0 66"/>')
    p.append('<path d="M1362 44C1400 50 1420 54 1440 52M1358 58C1400 64 1420 68 1440 66"/>')
    return ('<svg class="skyline" aria-hidden="true" focusable="false" viewBox="0 0 1440 110" preserveAspectRatio="xMidYMax meet" '
            'stroke="currentColor" fill="none" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round">' + ''.join(p) + '</svg>')


SKYLINE = _skyline()

NAV = [('home', 'Home', 'Home'), ('sobre', 'Sobre', 'About'), ('stack', 'Stack', 'Stack'),
       ('trajetoria', 'Trajetória', 'Journey'), ('portfolio', 'Portfólio', 'Portfolio'), ('contato', 'Contato', 'Contact')]

LANG = '''<div class="lang-toggle" role="group" aria-label="Idioma" data-en-aria-label="Language">
<button type="button" data-lang="pt" aria-pressed="true" lang="pt-BR" title="Português">PT</button>
<button type="button" data-lang="en" aria-pressed="false" lang="en" title="English">EN</button>
</div>'''

EXT = 'target="_blank" rel="noopener"'


def header(home):
    def link(sid, pt, en):
        if home:
            cur = ' aria-current="location"' if sid == 'home' else ''
            return f'<a href="#{sid}" data-spy="{sid}"{cur}>{t(pt, en)}</a>'
        href = 'index.html' if sid == 'home' else 'index.html#' + sid
        cur = ' aria-current="page"' if sid == 'portfolio' else ''
        return f'<a href="{href}"{cur}>{t(pt, en)}</a>'
    links = '\n'.join(link(*n) for n in NAV)
    brand = '#home' if home else 'index.html'
    return f'''<a class="skip-link" href="#conteudo">{t('Pular para o conteúdo', 'Skip to content')}</a>
<header class="site-header">
<div class="container site-header__inner">
<a href="{brand}" class="brand">Alan Lee</a>
<nav class="main-nav" {attr('aria-label', 'Principal', 'Main')}>
{links}
</nav>
<div class="header-tools">
{LANG}
<button type="button" class="icon-btn" data-theme-toggle {attr('aria-label', 'Alternar tema claro e escuro', 'Toggle light and dark theme')}>{ICON['sun']}</button>
<button type="button" class="icon-btn icon-btn--square menu-toggle" aria-expanded="false" aria-controls="mobile-menu" {attr('aria-label', 'Abrir menu', 'Open menu')}>{ICON['menu']}</button>
</div>
</div>
<div class="mobile-menu" id="mobile-menu">
<nav {attr('aria-label', 'Principal (celular)', 'Main (mobile)')}>
{links}
</nav>
{LANG}
</div>
</header>'''


def page(filename, title_pt, title_en, desc_pt, desc_en, body, home=False):
    footer_top = '#home' if home else '#topo'
    url = SITE + ('' if filename == 'index.html' else filename)
    html = f'''<!doctype html>
<html lang="pt-BR" data-theme="light" data-lang="pt" data-title-pt="{title_pt}" data-title-en="{title_en}" data-desc-en="{desc_en}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title_pt}</title>
<meta name="description" content="{desc_pt}">
<meta name="author" content="Alan de Oliveira Lee">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title_pt}">
<meta property="og:description" content="{desc_pt}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}assets/img/home/foto.jpg">
<meta property="og:locale" content="pt_BR">
<meta property="og:locale:alternate" content="en_US">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="#f0f0e8">
<link rel="icon" href="assets/icons/favicon.svg" type="image/svg+xml">
<script src="js/theme-init.js"></script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&amp;family=Space+Grotesk:wght@500;700&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/styles.css">
</head>
<body>
<div class="page" id="topo">
{BG}

{header(home)}

{body}

<footer class="site-footer">
<div class="container">
<span>© 2026 Alan de Oliveira Lee</span>
<a href="{footer_top}">{t('Voltar ao topo', 'Back to top')}</a>
</div>
</footer>
</div>
<script src="js/main.js"></script>
</body>
</html>
'''
    if filename == '404.html':
        # Served for any missing path, so asset links must be absolute.
        for pre in ('assets/', 'css/', 'js/', 'index.html', 'profissionais.html', 'pessoais.html', 'artigos.html', 'palestras.html', 'certificacoes.html'):
            html = html.replace(f'="{pre}', f'="/{pre}')
    (OUT / filename).write_text(html, encoding='utf-8')


def deco_pair(name, cls):
    return (f'<img class="deco only-light {cls}" src="assets/illustrations/{name}-light.svg" alt="" aria-hidden="true">\n'
            f'<img class="deco only-dark {cls}" src="assets/illustrations/{name}-dark.svg" alt="" aria-hidden="true">')


def page_hero(title, lead, count, deco, main_id=None):
    return f'''<section class="page-hero">
<div class="container page-hero__inner">
{deco}
<a href="index.html#portfolio" class="back-link">{ICON['back']} {t('Portfólio', 'Portfolio')}</a>
<h1 class="display">{title}</h1>
<p class="lead">{lead}</p>
<p class="small muted">{count}</p>
</div>
</section>'''


def media(src, alt_pt, alt_en, cls='', style='', eager=False):
    st = f' style="{style}"' if style else ''
    loading = '' if eager else ' loading="lazy"'
    return f'<div class="media {cls}"><img src="{src}" {attr("alt", alt_pt, alt_en)}{loading}{st}></div>'


def tags(items):
    return '<div class="tags">' + ''.join(f'<span class="pill">{x}</span>' for x in items) + '</div>'


# ================================================================== Home ====
DEVICON = 'https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/'
STACK = [
    (('Back-end', 'Back-end'), [('C#', 'assets/icons/csharp.svg'), ('ASP.NET', DEVICON + 'dot-net/dot-net-original.svg'),
                                ('.NET Core', DEVICON + 'dotnetcore/dotnetcore-original.svg'), ('REST APIs', 'assets/icons/rest.svg')]),
    (('Mensageria e dados', 'Messaging and data'), [('Kafka', 'assets/icons/kafka.svg'), ('RabbitMQ', 'assets/icons/rabbitmq.svg'),
                                                    ('Redis', 'assets/icons/redis.svg'), ('PostgreSQL', DEVICON + 'postgresql/postgresql-original.svg')]),
    (('3D e ferramentas', '3D and tools'), [('Unity', 'assets/icons/unity.svg'), ('WebGL', 'assets/icons/webgl.svg'),
                                            ('Docker', 'assets/icons/docker.svg'), ('Git', 'assets/icons/git.svg')]),
]

JOBS = [
    ('briefcase', ('mar. 2022 — atual · Foz do Iguaçu, PR · Híbrido', 'Mar 2022 — present · Foz do Iguaçu, Brazil · Hybrid'),
     ('Analista de Sistemas · Itaipu Parquetec', 'Systems Analyst · Itaipu Parquetec')),
    ('cap', ('jan. 2023 — out. 2023', 'Jan 2023 — Oct 2023'),
     ('MBA em Arquitetura de Software e Soluções · Instituto de Gestão e Tecnologia da Informação', 'MBA in Software Architecture and Solutions · Instituto de Gestão e Tecnologia da Informação')),
    ('briefcase', ('jun. 2019 — mai. 2021', 'Jun 2019 — May 2021'),
     ('Estagiário · Tribunal Regional Eleitoral de Santa Catarina', 'Intern · Regional Electoral Court of Santa Catarina')),
    ('cap', ('jan. 2017 — ago. 2021', 'Jan 2017 — Aug 2021'),
     ('Bacharelado em Sistemas de Informação · Instituto Federal do Paraná - Campus Palmas', "Bachelor's in Information Systems · Federal Institute of Paraná - Palmas Campus")),
]

# (icon, href or None, title, count, summary)
CARDS = [
    ('building', 'profissionais.html', ('Projetos Profissionais', 'Professional Projects'), ('5 itens', '5 items'), ('Imagem e descrição de cada projeto.', 'Image and description of each project.')),
    ('code', 'pessoais.html', ('Projetos Pessoais', 'Personal Projects'), ('Em construção', 'Under construction'), ('Projetos próprios, com descrição e link do GitHub.', 'Side projects, with description and GitHub link.')),
    ('file', 'artigos.html', ('Artigos', 'Papers'), ('6 itens', '6 items'), ('Textos publicados, com PDF para abrir ou baixar.', 'Published papers, with a PDF to open or download.')),
    ('talk', 'palestras.html', ('Palestras', 'Talks'), ('6 itens', '6 items'), ('Fotos, título e descrição de cada palestra.', 'Photos, title and description of each talk.')),
    ('award', 'certificacoes.html', ('Certificações', 'Certifications'), ('5 itens', '5 items'), ('Emissor, data e credencial de cada certificado.', 'Issuer, date and credential of each certificate.')),
    ('pulse', None, ('Agora', 'Now'), ('Em breve', 'Coming soon'), ('O que estou construindo e estudando.', "What I'm building and studying.")),
]

STACK_DECO = '<svg class="deco stack__deco" aria-hidden="true" focusable="false" viewBox="0 0 420 560" stroke="currentColor" fill="none" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="150" cy="40" r="5"/><circle cx="150" cy="40" r="2" fill="var(--accent)" stroke="none" opacity="0.55"/><circle cx="210" cy="40" r="5"/><circle cx="210" cy="40" r="2" fill="var(--accent)" stroke="none" opacity="0.55"/><circle cx="270" cy="40" r="5"/><circle cx="270" cy="40" r="2" fill="var(--accent)" stroke="none" opacity="0.55"/><path d="M150 46V96H270V46M210 46V120"/><path d="M205 114L210 120L215 114"/><rect x="170" y="120" width="80" height="40" rx="8"/><path d="M186 140H234" opacity="0.7"/><path d="M210 160V200"/><path d="M205 194L210 200L215 194"/><rect x="150" y="200" width="120" height="64" rx="8"/><path d="M164 218H256M164 232H256M164 246H236" opacity="0.7"/><path d="M210 264V290M120 290H300M120 290V330M210 290V330M300 290V330"/><path d="M115 324L120 330L125 324"/><path d="M205 324L210 330L215 324"/><path d="M295 324L300 330L305 324"/><ellipse cx="120" cy="340" rx="26" ry="8"/><path d="M94 340V382M146 340V382"/><path d="M94 382A26 8 0 0 0 146 382"/><path d="M94 361A26 8 0 0 0 146 361" opacity="0.6"/><rect x="184" y="332" width="52" height="50" rx="6" stroke-dasharray="4 4"/><path d="M196 350H224M196 364H214" opacity="0.7"/><path d="M300 332L322.5 345V371L300 384L277.5 371V345ZM300 358L277.5 345M300 358L322.5 345M300 358V384"/><path d="M120 382V430M210 382V430M300 384V430M120 430H300M210 430V470"/><path d="M205 464L210 470L215 464"/><rect x="150" y="470" width="120" height="66" rx="6"/><path d="M164 520H256"/><path d="M174 520V500M192 520V488M210 520V506M228 520V494M246 520V510" opacity="0.8"/><path d="M270 232H420M170 140H70" stroke-dasharray="4 6" opacity="0.8"/><circle cx="70" cy="140" r="3" fill="var(--accent)" stroke="none" opacity="0.55"/><circle cx="420" cy="232" r="3" fill="var(--accent)" stroke="none" opacity="0.55"/><circle cx="210" cy="96" r="3" fill="var(--accent)" stroke="none" opacity="0.55"/><circle cx="210" cy="290" r="3" fill="var(--accent)" stroke="none" opacity="0.55"/><circle cx="210" cy="430" r="3" fill="var(--accent)" stroke="none" opacity="0.55"/></svg>'


def stack_rows():
    out = []
    for (pt, en), tiles in STACK:
        lis = '\n'.join(f'<li class="tile"><div class="tile__icon"><img src="{src}" alt="" loading="lazy"></div><span>{label}</span></li>' for label, src in tiles)
        out.append(f'<div class="stack-row">\n<h3>{t(pt, en)}</h3>\n<ul>\n{lis}\n</ul>\n</div>')
    return '\n'.join(out)


def jobs():
    return '\n'.join(f'<li>\n<span class="timeline__icon">{ICON[i]}</span>\n<p class="small muted">{t(*p)}</p>\n<h3>{t(*r)}</h3>\n</li>' for i, p, r in JOBS)


def cards():
    out = []
    for icon, href, title, count, summary in CARDS:
        if href:
            action = f'<a href="{href}" class="btn btn--sm">{t("Ver itens", "View items")}<span class="visually-hidden"> — {t(*title)}</span></a>'
        else:
            action = f'<span class="pill pill--accent cat-card__soon">{t("Em breve", "Coming soon")}</span>'
        out.append(f'''<article class="cat-card">
<div class="cat-card__top">
<span class="small muted">{t(*count)}</span>
<div class="cat-card__icon">{ICON[icon]}</div>
</div>
<h3 class="card-title">{t(*title)}</h3>
<p class="body-sm muted">{t(*summary)}</p>
{action}
</article>''')
    return '\n'.join(out)


home_body = f'''<main id="conteudo">

<section id="home">
<div class="container hero__inner">
{deco_pair('rotor', 'hero__rotor')}
{AXES.format(cls='hero__axes')}
<div class="hero__text">
<p class="hero__eyebrow">{t('Olá, eu sou Alan Lee', "Hi, I'm Alan Lee")}</p>
<h1 class="display">{t('Desenvolvo software, do backend ao 3D em tempo real.', 'I build software, from the backend to real-time 3D.')}</h1>
<p class="lead">{t('Projeto e construo sistemas de ponta a ponta. Hoje, meu foco são gêmeos digitais que transformam dados de sensores em visualizações 3D.',
                   'I design and build systems end to end. Today my focus is digital twins that turn sensor data into 3D visualizations.')}</p>
<div class="hero__ctas">
<a href="#portfolio" class="btn btn--primary">{t('Ver portfólio', 'View portfolio')}</a>
<a href="#contato" class="btn">{t('Contato', 'Contact')}</a>
</div>
</div>
<div class="hero__photo">
{media('assets/img/home/foto.jpg', 'Foto de Alan Lee com montanhas e um lago ao fundo', 'Photo of Alan Lee with mountains and a lake in the background', eager=True)}
</div>
</div>
</section>

<section id="sobre" class="section">
<div class="container section__inner about">
<div class="about__title"><h2 class="section-title">{t('Sobre', 'About')}</h2></div>
<div class="about__body">
<p>{t('Desenvolvo sistemas que levam dados de campo até uma réplica digital viva. No back-end, crio serviços em C# e .NET com APIs REST, mensageria (Kafka e RabbitMQ), cache em Redis e dados em PostgreSQL.',
      'I build systems that carry field data all the way to a living digital replica. On the back end, I create C# and .NET services with REST APIs, messaging (Kafka and RabbitMQ), Redis caching and PostgreSQL data.')}</p>
<p>{t('No front, uso Unity para transformar esses dados em visualizações 3D e painéis que mostram o estado real do sistema.',
      'On the front end, I use Unity to turn that data into 3D visualizations and dashboards that show the real state of the system.')}</p>
</div>
</div>
</section>

<section id="stack" class="section">
<div class="container section__inner stack">
{STACK_DECO}
<div class="section-head">
<h2 class="section-title">Stack</h2>
<p class="muted">{t('Tecnologias e ferramentas que uso, agrupadas por categoria.', 'Technologies and tools I use, grouped by category.')}</p>
</div>
{stack_rows()}
</div>
</section>

<section id="trajetoria" class="section">
<div class="container section__inner section__inner--stack">
<div class="timeline-head">
<div class="section-head">
<h2 class="section-title">{t('Trajetória', 'Journey')}</h2>
<p class="muted">{t('Experiência e formação, da mais recente à mais antiga.', 'Experience and education, most recent first.')}</p>
</div>
<a href="assets/cv/alan-lee-cv-pt.pdf" class="btn" data-i18n="pt" download>{ICON['download']} Baixar CV (PDF)</a>
<a href="assets/cv/alan-lee-cv-en.pdf" class="btn" data-i18n="en" download>{ICON['download']} Download resume (PDF)</a>
</div>
<ol class="timeline">
{jobs()}
</ol>
</div>
</section>

<section id="portfolio" class="section">
<div class="container section__inner section__inner--stack">
<div class="section-head">
<h2 class="section-title">{t('Portfólio', 'Portfolio')}</h2>
<p class="muted">{t('Escolha uma categoria para abrir os itens.', 'Pick a category to see its items.')}</p>
</div>
<div class="cards">
{cards()}
</div>
</div>
</section>

<section id="contato" class="section has-skyline">
{SKYLINE}
<div class="container section__inner contact">
<div class="contact__intro">
<h2 class="section-title">{t('Contato', 'Contact')}</h2>
<p class="muted">{t('Vamos conversar sobre Digital Twins? Escreva ou me encontre nas redes.', "Let's talk about digital twins. Send me an email or find me online.")}</p>
</div>
<div class="contact__links">
<a href="mailto:alandeoliveiralee@gmail.com" class="contact__email">alandeoliveiralee@gmail.com</a>
<div class="socials">
<a href="https://www.linkedin.com/in/alan-lee0/" {EXT}>LinkedIn</a>
<a href="https://github.com/AlanLee1" {EXT}>GitHub</a>
</div>
</div>
</div>
</section>

</main>'''

page('index.html', 'Alan Lee — Portfólio', 'Alan Lee — Portfolio',
     'Alan de Oliveira Lee — desenvolvedor de software, do backend ao 3D em tempo real. Digital twins, C#, .NET e Unity.',
     'Alan de Oliveira Lee — software developer, from the backend to real-time 3D. Digital twins, C#, .NET and Unity.',
     home_body, home=True)

# ========================================================= Profissionais ====
PROJ_TECH = {
    'gemeo': ['C#', '.NET 8', 'React 19', 'TypeScript (Vite 8)', 'PostgreSQL 16', 'Unity 6', 'Cesium', 'WebGPU'],
    'turismo': ['C#', 'Unity 2022'],
    'plataforma': ['C#', 'Unity 2022'],
    'moradias': ['C#', 'Unity 2020'],
    'sombra': ['C#', 'Unity 2019', 'WebGL', 'Java', 'Spring Boot', 'PostgreSQL'],
}
PROJECTS = [
    ('gemeo', ('Gêmeo Digital da Barragem de Itaipu', 'Itaipu Dam Digital Twin'), ('dez. 2025 — out. 2026', 'Dec 2025 — Oct 2026'), 'gemeo-digital.jpg',
     ('Sistema Web com representação virtual da barragem, com foco inicial no vertedouro, integrando modelos 3D, sensores e simulações para monitoramento em tempo real e análises preditivas.',
      'Web system with a virtual representation of the dam, initially focused on the spillway, integrating 3D models, sensors and simulations for real-time monitoring and predictive analysis.')),
    ('turismo', ('Turismo - Painéis Interativos e Tour 360°', 'Tourism - Interactive Panels and 360° Tour'), ('set. 2025 — fev. 2026', 'Sep 2025 — Feb 2026'), 'turismo.jpg',
     ('Soluções tecnológicas para o turismo que ampliam a interação e a imersão nos passeios: painéis interativos associados à Unidade Geradora e um vídeo 360° que garante acessibilidade no circuito especial, cobrindo a tampa da unidade geradora, a sala de controle e o eixo da turbina.',
      'Technology for tourism that makes the tours more interactive and immersive: interactive panels about the Generating Unit and a 360° video that makes the special circuit accessible, covering the generating unit cover, the control room and the turbine shaft.')),
    ('plataforma', ('Plataforma Técnica de Gestão de Conhecimento dos Equipamentos de Alta Tensão', 'Technical Knowledge Management Platform for High-Voltage Equipment'), ('nov. 2023 — jul. 2025', 'Nov 2023 — Jul 2025'), 'plataforma.jpg',
     ('Plataforma baseada em CAE para centralizar dados técnicos em ambiente virtual 3D, permitindo análises, simulações, acesso a dados, documentos técnicos e modelos digitais de equipamentos de alta tensão.',
      'CAE-based platform that centralizes technical data in a 3D virtual environment, enabling analysis, simulation, and access to data, technical documents and digital models of high-voltage equipment.')),
    ('moradias', ('Moradias', 'Moradias (Housing)'), ('abr. 2025 — jun. 2025', 'Apr 2025 — Jun 2025'), 'moradias.jpg',
     ('Representação virtual 3D do loteamento 01 da iniciativa habitacional de casas populares sustentáveis, voltada a famílias que viviam em áreas de risco e de preservação ambiental. A aplicação exibe em detalhe o sistema construtivo woodframe.',
      'Virtual 3D representation of lot 01 of a sustainable affordable-housing initiative for families who lived in risk and environmental protection areas. The application shows the woodframe construction system in detail.')),
    ('sombra', ('Sombra Digital da Unidade Geradora de Itaipu', 'Itaipu Generating Unit Digital Shadow'), ('mai. 2022 — abr. 2024', 'May 2022 — Apr 2024'), 'sombra.jpg',
     ('Sistema Web interativo em 3D que permite visualizar componentes das unidades geradoras e monitorar dados em tempo real, apoiando manutenção e diagnóstico remoto.',
      'Interactive 3D web system for viewing generating unit components and monitoring data in real time, supporting maintenance and remote diagnosis.')),
]

prof_items = '\n'.join(f'''<article class="item-card">
<div class="item-card__media">{media('assets/img/projetos/' + img, title[0], title[1])}</div>
<div class="item-card__body">
<p class="small muted">Itaipu Parquetec · {t(*period)}</p>
<h2 class="card-title">{t(*title)}</h2>
<p class="body-sm justify">{t(*summary)}</p>
{tags(PROJ_TECH[key])}
</div>
</article>''' for key, title, period, img, summary in PROJECTS)

page('profissionais.html', 'Projetos Profissionais — Alan Lee', 'Professional Projects — Alan Lee',
     'Projetos profissionais de Alan Lee no Itaipu Parquetec: gêmeos digitais, plataformas 3D e soluções para turismo.',
     'Professional projects by Alan Lee at Itaipu Parquetec: digital twins, 3D platforms and tourism solutions.',
     f'''<main id="conteudo">
{page_hero(t('Projetos Profissionais', 'Professional Projects'), t('Projetos em que trabalhei, com a imagem e a descrição de cada um.', "Projects I've worked on, with an image and description of each."), t('5 projetos', '5 projects'), deco_pair('notebook', 'page-hero__deco--notebook'), 'profissionais')}
<section class="has-skyline">
{SKYLINE}
<div class="container list">
{prof_items}
</div>
</section>
</main>''')

# ============================================================== Pessoais ====
page('pessoais.html', 'Projetos Pessoais — Alan Lee', 'Personal Projects — Alan Lee',
     'Projetos pessoais de Alan Lee. Seção em construção.', 'Personal projects by Alan Lee. Section under construction.',
     f'''<main id="conteudo">
{page_hero(t('Projetos Pessoais', 'Personal Projects'), t('Projetos que construí por conta própria, com imagem, descrição e o link do GitHub.', 'Projects I built on my own, with an image, description and GitHub link.'), t('Em construção', 'Under construction'), AXES.format(cls='page-hero__deco--axes'))}
<section class="has-skyline">
{SKYLINE}
<div class="container list">
<article class="item-card construction">
{TRUCK}
<div class="construction__body">
<span class="pill pill--accent">{t('Em manutenção', 'Under maintenance')}</span>
<h2 class="card-title">{t('Esta seção está em construção', 'This section is under construction')}</h2>
<p class="body-sm">{t('Estou preparando os projetos que desenvolvo por conta própria, com imagem, descrição e link do código. Enquanto isso, você pode acompanhar meus repositórios no GitHub.',
                     "I'm putting together the projects I build on my own, with images, descriptions and links to the code. In the meantime, you can follow my repositories on GitHub.")}</p>
<a href="https://github.com/AlanLee1" class="btn btn--sm" {EXT}>{ICON['github']} {t('Ver meu GitHub', 'See my GitHub')}</a>
</div>
</article>
</div>
</section>
</main>''')

# =============================================================== Artigos ====
ME = '<strong>Alan de Oliveira Lee</strong>'
CONG = ('Congresso', 'Conference')
JOUR = ('Periódico', 'Journal')
ENG = ('Inglês', 'English')
POR = ('Português', 'Portuguese')
ARTICLES = [
    (CONG, ('set. 2025', 'Sep 2025'), ENG, '500 kV SF<sub>6</sub>-Insulated Circuit Breaker Maintenance Simulator',
     f'Gustavo C. Domingues, Leticia Z. de Oliveira, Thaynara N. de Jesus, Jose Lucas H. Macedo, Fabiana F. F. Peres, Claudio R. M. Mauricio, Adriano Peretti, {ME}',
     ('Anais do SVR Estendido 2025 · Workshop de Experiências de XR, 27º Simpósio de Realidade Virtual e Aumentada, Salvador, BA · SBC, p. 47–52',
      'SVR Estendido 2025 Proceedings · XR Experiences Workshop, 27th Symposium on Virtual and Augmented Reality, Salvador, Brazil · SBC, pp. 47–52'),
     ('Simulador em realidade virtual para treinar a manutenção de disjuntores de 500 kV isolados a SF<sub>6</sub>: guia o usuário pela desmontagem, limpeza, troca de componentes e remontagem, sem os riscos do treinamento convencional.',
      'Virtual reality simulator for training the maintenance of 500 kV SF<sub>6</sub>-insulated circuit breakers: it guides the user through disassembly, cleaning, part replacement and reassembly, without the risks of conventional training.'),
     '2025-svr-simulador-disjuntor-500kv.pdf', 'https://doi.org/10.5753/svr_estendido.2025.15770'),
    (CONG, ('jun. 2025', 'Jun 2025'), ENG, 'Integrating Extended Reality into Educational Contexts: Insights from a Postgraduate VR Course at UNIOESTE',
     f'Claudio Roberto M. Maurício, Fabiana Peres, João Marcelo Teixeira, Wallesa D. M. Q. dos Santos, Adriano Peretti, Andréia Aparecida Brecher, Lucas Rodrigues M. dos Santos, {ME}, Lucia Renata da Silva Butzen',
     ('Anais do ACM IMXw 2025 · Workshops da 25ª Conferência Internacional ACM IMX, Niterói, RJ · SBC, p. 133–135',
      'ACM IMXw 2025 Proceedings · Workshops of the 25th ACM IMX International Conference, Niterói, Brazil · SBC, pp. 133–135'),
     ('Resultados de uma disciplina de pós-graduação em realidade virtual na UNIOESTE (2024): três grupos criaram soluções de realidade estendida para Geografia, dinossauros e Matemática, e o artigo discute desafios e caminhos futuros.',
      'Results from a postgraduate virtual reality course at UNIOESTE (2024): three groups built extended reality solutions for Geography, dinosaurs and Mathematics, and the paper discusses challenges and future directions.'),
     '2025-imxw-extended-reality-unioeste.pdf', 'https://doi.org/10.5753/imxw.2025.2982'),
    (JOUR, ('jun. 2025', 'Jun 2025'), POR, 'Uma expedição virtual às Cataratas do Iguaçu com alunos do Ensino Fundamental I: integrando a tecnologia às práticas pedagógicas',
     f'Lucia Renata da Silva Butzen, Fabrício Baron Mussi, {ME}',
     ('Revista Inovação, Projetos e Tecnologias (IPTEC), v. 13, n. 1, p. 1–20, e27746', 'IPTEC Journal (Revista Inovação, Projetos e Tecnologias), v. 13, no. 1, pp. 1–20, e27746'),
     ('Relato de experiência de Geografia no Ensino Fundamental I: um vídeo 360º visto com o dispositivo Cardboard leva os alunos às Cataratas do Iguaçu para discutir sustentabilidade e preservação ambiental.',
      'Experience report from an elementary school Geography class: a 360° video viewed with a Cardboard headset takes students to Iguaçu Falls to discuss sustainability and environmental preservation.'),
     '2025-iptec-expedicao-virtual-cataratas.pdf', 'https://doi.org/10.5585/2025.27746'),
    (CONG, ('out. 2024', 'Oct 2024'), POR, 'Uma expedição virtual às Cataratas do Iguaçu com alunos do Ensino Fundamental I: relato de experiência',
     f'Lucia Renata da Silva Butzen, Fabrício Baron Mussi, {ME}',
     ('Anais do XII SINGEP-CIK · UNINOVE, São Paulo, SP', 'XII SINGEP-CIK Proceedings · UNINOVE, São Paulo, Brazil'),
     ('Relato de experiência apresentado no congresso: realidade virtual na disciplina de Geografia, com uma imersão nas Cataratas do Iguaçu para trabalhar sustentabilidade com alunos do Ensino Fundamental I.',
      'Experience report presented at the conference: virtual reality in Geography classes, with an immersion in Iguaçu Falls to teach sustainability to elementary school students.'),
     '2024-singep-expedicao-virtual-cataratas.pdf', None),
    (CONG, ('2023', '2023'), ENG, 'Development of a 3D Graphic Interface for Monitoring Generating Units at UHE Itaipu',
     f'{ME}, Edson Luis Marques, Adriano Peretti da Silva Santos',
     ('CCS 2023 — Conference on Complex Systems · Salvador, BA', 'CCS 2023 — Conference on Complex Systems · Salvador, Brazil'),
     ('Implantação de gêmeos digitais em uma interface homem-máquina 3D para monitorar os 20 geradores da usina de Itaipu, integrada ao software SOMA e ao sistema Matrix-UG.',
      'Deployment of digital twins in a 3D human-machine interface that monitors the 20 generators of the Itaipu power plant, integrated with the SOMA software and the Matrix-UG system.'),
     '2023-ccs-3d-interface-generating-units.pdf', None),
    (CONG, ('nov. 2023', 'Nov 2023'), POR, 'Desenvolvimento de interface gráfica 3D de monitoramento das unidades geradoras da UHE Itaipu',
     f'Edson Luis Marques, Adriano Peretti da Silva Santos, {ME}, Julio Cesar Gracino Gonçalves, Nilton Sergio Ramos Quoirin, André Tomaz de Carvalho, Hugo Mauricio Zárate Duarte, Yuri Fernando Tiecher Sefrin',
     ('XXVII SNPTEE — Seminário Nacional de Produção e Transmissão de Energia Elétrica · Brasília, DF', 'XXVII SNPTEE — National Seminar on Electric Power Generation and Transmission · Brasília, Brazil'),
     ('Experiência da Itaipu com gêmeos digitais em uma interface homem-máquina 3D para monitorar a condição dos hidrogeradores: projetos de P&amp;D, preparação dos modelos, navegação 3D e monitoramento em tempo real.',
      "Itaipu's experience with digital twins in a 3D human-machine interface that monitors the condition of its hydrogenerators: R&amp;D projects, model preparation, 3D navigation and real-time monitoring."),
     '2023-snptee-interface-3d-unidades-geradoras.pdf', None),
]


def article(kind, date, lang, title, authors, venue, summary, pdf, doi):
    doi_btn = f'\n<a href="{doi}" class="btn btn--sm" {EXT}>{ICON["external"]} {t("Ver DOI", "View DOI")}</a>' if doi else ''
    return f'''<article class="item-card">
<div class="article-meta">
<span class="pill pill--accent">{t(*kind)}</span>
<span>{t(*date)}</span>
<span>{t(*lang)}</span>
</div>
<div class="item-card__body">
<h2 class="card-title">{title}</h2>
<p class="authors">{authors}</p>
<p class="venue">{t(*venue)}</p>
<p class="body-sm">{t(*summary)}</p>
<div class="actions">
<a href="assets/artigos/{pdf}" class="btn btn--sm btn--primary" {EXT}>{ICON["file"]} {t("Abrir PDF", "Open PDF")}</a>{doi_btn}
</div>
</div>
</article>'''


page('artigos.html', 'Artigos — Alan Lee', 'Papers — Alan Lee',
     'Artigos publicados por Alan de Oliveira Lee sobre gêmeos digitais, realidade virtual e interfaces 3D, com PDF.',
     'Papers by Alan de Oliveira Lee on digital twins, virtual reality and 3D interfaces, with PDFs.',
     f'''<main id="conteudo">
{page_hero(t('Artigos', 'Papers'), t('Trabalhos publicados como autor ou coautor, com o PDF de cada um.', 'Work published as author or co-author, each with its PDF.'), t('6 publicações', '6 publications'), deco_pair('artigos', 'page-hero__deco--artigos'))}
<section class="has-skyline">
{SKYLINE}
<div class="container list">
{chr(10).join(article(*a) for a in ARTICLES)}
</div>
</section>
</main>''')

# ============================================================= Palestras ====
LW = ('Congresso Latino-Americano de Software Livre e Tecnologias Abertas', 'Latin American Congress on Free Software and Open Technologies')
# (youtube_url or None, tag, year, image, focus, contain, venue, title, summary)
TALKS = [
    ('https://youtu.be/Zr6toBZieGY?t=29077', 'Latinoware', '2026', '2026-latinoware.jpg', '50% 45%', False, LW,
     ('Do vertedouro ao navegador: Um gêmeo digital de Itaipu utilizando Unity, Cesium e WebGL', 'From spillway to browser: an Itaipu digital twin with Unity, Cesium and WebGL'),
     ('Foi apresentado o desenvolvimento do Gêmeo Digital para Segurança de Barragens (GDSB), um MVP do vertedouro de Itaipu que roda direto no navegador, sem instalação. A palestra abordou o contexto de gêmeos digitais e os módulos da plataforma: dados operativos, instrumentação, imagens 360°, análise de risco e simulação, além de ferramentas como plano de corte e régua 3D. Detalhou o pipeline do cenário, da captura LiDAR e do modelo BIM até a otimização na Unity, que reduziu o modelo de 48 para 4 milhões de polígonos, e do terreno em Cesium e 3D Tiles. Encerrou com a programação em Unity e a comunicação com a aplicação web, por meio de agregador de eventos e ponte jslib.',
      'This talk presented the Digital Twin for Dam Safety (GDSB), an MVP of the Itaipu spillway that runs directly in the browser with no installation. It covered the context of digital twins and the platform modules: operational data, instrumentation, 360° imagery, risk analysis and simulation, plus tools such as a section plane and a 3D ruler. It detailed the scene pipeline, from LiDAR capture and the BIM model to optimization in Unity, which cut the model from 48 to 4 million polygons, and the terrain in Cesium and 3D Tiles. It closed with the Unity programming and the communication with the web application through an event aggregator and a jslib bridge.')),
    (None, 'IEEE', '2025', '2025-ieee.jpg', '65% 50%', False,
     ('Instituto de Engenheiros Eletricistas e Eletrônicos · Evento Itaipu Parquetec e IEEE', 'Institute of Electrical and Electronics Engineers · Itaipu Parquetec and IEEE event'),
     ('Conexões Digitais: Pesquisa e Desenvolvimento em Digital Twins', 'Digital Connections: Research and Development in Digital Twins'),
     ('Foi apresentado um panorama sobre pesquisa e desenvolvimento em Gêmeos Digitais (Digital Twins), partindo da missão do CEASB e do Laboratório de Ambientes Virtuais do Itaipu Parquetec. A palestra cobriu os fundamentos do tema (definições, modelo de cinco dimensões, classificações e características) e um case prático, o Digital Shadow da Unidade Geradora de Itaipu, com seu workflow e seus desafios. Encerrou com a perspectiva do Gêmeo Digital da Barragem de Itaipu e as formas de cada área se envolver.',
      "This talk gave an overview of research and development in digital twins, starting from the mission of CEASB and the Virtual Environments Lab at Itaipu Parquetec. It covered the fundamentals (definitions, the five-dimension model, classifications and characteristics) and a practical case, the Itaipu Generating Unit Digital Shadow, with its workflow and challenges. It closed with the outlook for the Itaipu Dam Digital Twin and how each team can get involved.")),
    (None, 'Latinoware', '2025', '2025-latinoware.jpg', '50% 40%', False, LW,
     ('Desenvolvimento de jogos sérios aplicados a usinas hidrelétricas', 'Serious game development for hydropower plants'),
     ('Foi apresentado o desenvolvimento de jogos sérios aplicados a usinas hidrelétricas, percorrendo os fundamentos de game design, arte 3D e programação, e o conceito de jogos sérios como aplicações com propósito além do entretenimento. A palestra foi ilustrada por dois estudos de caso desenvolvidos no CEASB (Itaipu Parquetec): o Projeto PGSEC, uma plataforma de gestão de conhecimento 3D para as chaves seccionadoras da subestação isolada a gás (GIS) de Itaipu, e o Digital Shadow da Unidade Geradora, com mapa de cores para visualização em tempo real de cerca de 500 sensores, usando shaders na Unity.',
      "This talk presented serious game development for hydropower plants, covering the fundamentals of game design, 3D art and programming, and the idea of serious games as applications with a purpose beyond entertainment. It was illustrated by two case studies built at CEASB (Itaipu Parquetec): the PGSEC project, a 3D knowledge management platform for the disconnect switches of Itaipu's gas-insulated substation (GIS), and the Generating Unit Digital Shadow, with a color map for real-time visualization of about 500 sensors using shaders in Unity.")),
    ('https://youtu.be/TTD36SA_iRk?t=6385', 'Latinoware', '2024', '2024-latinoware.jpg', '75% 40%', False, LW,
     ('Game Dev para a Indústria', 'Game Dev for Industry'),
     ('Foi apresentado um panorama de desenvolvimento de jogos voltado para a indústria, percorrendo a evolução histórica, o pipeline de arte 3D, game design, programação e game engines, além do mercado de trabalho. A palestra também mostrou o workflow utilizado no Itaipu Parquetec (CAD, Blender, Substance Painter e Unity) e dois projetos desenvolvidos: o Digital Shadow da Unidade Geradora de Itaipu e o Simulador da Revisão do Acionamento Hidráulico dos Disjuntores.',
      'This talk gave an overview of game development for industry, covering its history, the 3D art pipeline, game design, programming and game engines, as well as the job market. It also showed the workflow used at Itaipu Parquetec (CAD, Blender, Substance Painter and Unity) and two projects: the Itaipu Generating Unit Digital Shadow and the Circuit Breaker Hydraulic Drive Overhaul Simulator.')),
    (None, 'ConTECE', '2023', '2023-contece.jpg', '50% 50%', True,
     ('Congresso de Tecnologias, Engenharias e Ciências Exatas · Unioeste (Universidade Estadual do Oeste do Paraná). Evento acadêmico e científico promovido pela Universidade',
      'Congress on Technology, Engineering and Exact Sciences · Unioeste (Western Paraná State University). Academic and scientific event hosted by the university'),
     ('Desenvolvimento de Jogos', 'Game Development'),
     ('Foi apresentado um panorama introdutório sobre desenvolvimento de jogos, abordando as áreas de conhecimento envolvidas na sua criação, a programação e as game engines, e as áreas de atuação que vão além do entretenimento. Além de demonstrar um estudo de caso de projeto aplicado ao Parque Tecnológico Itaipu: um sistema 3D, desenvolvido em CAD, Blender e Unity, para o monitoramento em tempo real das unidades geradoras da usina, com mais de 400 sensores.',
      'This talk gave an introductory overview of game development, covering the fields of knowledge involved, programming and game engines, and career paths beyond entertainment. It also presented a case study from Itaipu Technology Park: a 3D system built with CAD, Blender and Unity for real-time monitoring of the plant\'s generating units, with more than 400 sensors.')),
    (None, ('Semana Acadêmica', 'Academic Week'), '2023', '2023-semana-academica-ifpr.jpg', '50% 50%', False,
     ('IFPR (Instituto Federal do Paraná) · Evento acadêmico para graduandos do curso de Análise e Desenvolvimento de Sistemas',
      'IFPR (Federal Institute of Paraná) · Academic event for Systems Analysis and Development students'),
     ('Desenvolvimento de Jogos', 'Game Development'),
     ('Foi apresentado um panorama introdutório sobre desenvolvimento de jogos, percorrendo desde a evolução histórica da área até o pipeline de arte 3D, a parte técnica da programação, o mercado de trabalho e o workflow utilizado no Parque Tecnológico Itaipu.',
      'This talk gave an introductory overview of game development, from the history of the field to the 3D art pipeline, the technical side of programming, the job market and the workflow used at Itaipu Technology Park.')),
]


def talk(yt, tag, year, img, pos, contain, venue, title, summary):
    tag_html = t(*tag) if isinstance(tag, tuple) else tag
    tag_txt = tag[0] if isinstance(tag, tuple) else tag
    tag_en = tag[1] if isinstance(tag, tuple) else tag
    yt_btn = f'\n<a href="{yt}" class="btn btn--sm talk-card__yt" {EXT}>{ICON["youtube"]} {t("Assistir no YouTube", "Watch on YouTube")}</a>' if yt else ''
    cls = 'talk-card__media' + (' talk-card__media--contain' if contain else '')
    return f'''<article class="item-card">
<div class="item-card__body talk-card__body">
<div class="talk-head">
<span class="talk-tag">{tag_html}</span>
<span class="talk-year">{year}</span>
</div>
<h2 class="card-title">{t(*title)}</h2>
<p class="authors">{t(*venue)}</p>
<p class="body-sm justify">{t(*summary)}</p>{yt_btn}
</div>
{media('assets/img/palestras/' + img, f'Foto da palestra {title[0]} ({tag_txt} {year})', f'Photo from the talk {title[1]} ({tag_en} {year})', cls=cls, style=f'object-position:{pos}')}
</article>'''


event = '''<li>
<span class="events__date">[Mês e ano]</span>
<div class="events__body">
<h3>[Nome do evento]</h3>
<p class="small muted">[Local] · [Como participei: palestrante, ouvinte, organizador]</p>
<p class="body-sm">[Descrição curta: o que foi o evento e o que levei dele]</p>
</div>
</li>'''

page('palestras.html', 'Palestras — Alan Lee', 'Talks — Alan Lee',
     'Palestras de Alan Lee sobre gêmeos digitais, jogos sérios e desenvolvimento de jogos para a indústria.',
     'Talks by Alan Lee on digital twins, serious games and game development for industry.',
     f'''<main id="conteudo">
{page_hero(t('Palestras', 'Talks'), t('Apresentações e palestras, com imagem, título e descrição de cada uma.', 'Talks and presentations, each with a photo, title and description.'), t('6 palestras', '6 talks'), deco_pair('mic', 'page-hero__deco--mic'))}
<section class="has-skyline">
{SKYLINE}
<div class="container list list--tight">
{chr(10).join(talk(*x) for x in TALKS)}
</div>
<div class="container events">
<h2>{t('Eventos de que participei', 'Events I attended')}</h2>
<p>{t('Congressos, feiras e encontros em que estive presente.', "Conferences, fairs and meetups I've been to.")}</p>
<ul>
{chr(10).join([event] * 4)}
</ul>
</div>
</section>
</main>''')

# ========================================================= Certificações ====
# (meta, title, detail, image, image background, credential url or None, action)
CERTS = [
    (('Unity Technologies · 30 out 2025', 'Unity Technologies · Oct 30, 2025'), ('Unity Certified Associate: Programmer', 'Unity Certified Associate: Programmer'),
     ('Válido até 30 out 2028.', 'Valid until Oct 30, 2028.'), 'unity-associate-programmer.png', 'badge', 'https://www.credly.com/badges/036c9825-c56a-4c47-ad7f-966e6c1909fb', ('Verificar credencial', 'Verify credential')),
    (('Cisco Networking Academy · 28 jul 2023', 'Cisco Networking Academy · Jul 28, 2023'), ('Introduction to Cybersecurity', 'Introduction to Cybersecurity'),
     ('Curso concluído, nível estudante.', 'Course completed, student level.'), 'cisco-intro-cybersecurity.png', 'badge', 'https://www.credly.com/badges/d39e2459-9015-4c03-866f-c0105895f3ed', ('Verificar credencial', 'Verify credential')),
    (('Mentorama · 27 dez 2022', 'Mentorama · Dec 27, 2022'), ('Unity do zero ao PRO', 'Unity from Zero to PRO'),
     ('30 módulos · 30 h de teoria · 70 h de prática.', '30 modules · 30 h of theory · 70 h of practice.'), 'mentorama-logo.svg', 'logo-dark', None, ('Ver certificado', 'View certificate')),
    (('Mentorama · 27 dez 2022', 'Mentorama · Dec 27, 2022'), ('C# para Jogos', 'C# for Games'),
     ('12 módulos · 14 h de teoria · 35 h de prática.', '12 modules · 14 h of theory · 35 h of practice.'), 'mentorama-logo.svg', 'logo-dark', None, ('Ver certificado', 'View certificate')),
    (('SCRUMstudy · 12 dez 2018', 'SCRUMstudy · Dec 12, 2018'), ('Scrum Fundamentals Certified (SFC™)', 'Scrum Fundamentals Certified (SFC™)'),
     ('Certificado nº 674124.', 'Certificate no. 674124.'), 'scrumstudy-sfc.png', 'logo-light', None, ('Ver certificado', 'View certificate')),
]


def cert(meta, title, detail, img, kind, url, action):
    btn = f'\n<a href="{url}" class="btn btn--sm" {EXT}>{ICON["external"]} {t(*action)}</a>' if url else ''
    return f'''<article class="cert-card">
<div class="media cert-card__media cert-card__media--{kind}"><img src="assets/img/certificacoes/{img}" {attr("alt", "Selo: " + title[0], "Badge: " + title[1])} loading="lazy"></div>
<div class="cert-card__body">
<p class="small muted">{t(*meta)}</p>
<h2>{t(*title)}</h2>
<p class="body-sm">{t(*detail)}</p>{btn}
</div>
</article>'''


page('certificacoes.html', 'Certificações — Alan Lee', 'Certifications — Alan Lee',
     'Certificações de Alan Lee: Unity Certified Associate Programmer, Cisco, Mentorama e SCRUMstudy.',
     'Certifications held by Alan Lee: Unity Certified Associate Programmer, Cisco, Mentorama and SCRUMstudy.',
     f'''<main id="conteudo">
{page_hero(t('Certificações', 'Certifications'), t('Certificados e cursos concluídos, com a instituição, a data e a credencial de cada um.', 'Certificates and completed courses, with the issuer, date and credential of each.'), t('5 certificações', '5 certifications'), deco_pair('certificado', 'page-hero__deco--certificado'))}
<section class="has-skyline">
{SKYLINE}
<div class="container cert-grid">
{chr(10).join(cert(*c) for c in CERTS)}
</div>
</section>
</main>''')

# ================================================================== 404 ====
page('404.html', 'Página não encontrada — Alan Lee', 'Page not found — Alan Lee',
     'Página não encontrada.', 'Page not found.',
     f'''<main id="conteudo">
<section class="page-hero has-skyline notfound">
{SKYLINE}
<div class="container page-hero__inner">
<p class="small muted">404</p>
<h1 class="display">{t('Página não encontrada', 'Page not found')}</h1>
<p class="lead">{t('O endereço pode ter mudado ou não existe mais.', 'The address may have changed or no longer exists.')}</p>
<div class="hero__ctas"><a href="index.html" class="btn btn--primary">{t('Voltar para o início', 'Back to home')}</a></div>
</div>
</section>
</main>''')

print('built', sorted(p.name for p in OUT.glob('*.html')))
