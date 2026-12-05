"""Build the GitHub profile artwork and offline review preview. Python 3 only."""
from pathlib import Path
from html import escape
from datetime import date, timedelta
from functools import lru_cache
import base64, json, re, textwrap
from fetch_activity import validate_snapshot

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets'
LOCAL = ROOT / 'local'
DATA = json.loads((ROOT / 'profile.json').read_text(encoding='utf-8'))
ACTIVITY = validate_snapshot(json.loads((ROOT / 'data' / 'activity.json').read_text(encoding='utf-8')), DATA['username'])
SERIF = "'Profile Serif', Georgia, serif"
MONO = "'Profile Mono', monospace"
SANS = "'Profile Sans', Arial, sans-serif"
FONTS = [
    ('Profile Serif', 'ProfileSerif-Semibold.woff', 600, 'normal'),
    ('Profile Serif', 'ProfileSerif-Italic.woff', 400, 'italic'),
    ('Profile Sans', 'ProfileSans-Regular.woff', 400, 'normal'),
    ('Profile Mono', 'ProfileMono-Regular.woff', 400, 'normal'),
]
PALETTES = {
    'light': dict(canvas='#d2c5b3', card='#f3eee6', ink='#26231f', muted='#574e43', rule='#b6a995', accent='#9c5140'),
    'dark': dict(canvas='#0d1729', card='#18263c', ink='#eee7db', muted='#b3b9c4', rule='#35455d', accent='#c3ac87'),
}
ICONS = [
    ('Java', 'Java'), ('Go', 'GoLang'), ('Python', 'Python'),
    ('TypeScript', 'TypeScript'), ('JavaScript', 'JavaScript'), ('SQL', 'SQL'),
    ('Spring Boot', 'Spring'), ('NestJS', 'NestJS'),
    ('Next.js', 'NextJS'), ('ConnectRPC', 'ConnectRPC'), ('Protobuf', 'Protobuf'),
    ('Restate', 'Restate'), ('REST', 'REST'), ('Keycloak', 'Keycloak'),
    ('OAuth 2.0', 'OAuth'), ('OpenID Connect', 'OpenID'),
    ('PostgreSQL', 'PostgreSQL'), ('MySQL', 'MySQL'), ('SQLite', 'SQLite'),
    ('Redis', 'Redis'), ('RabbitMQ', 'RabbitMQ'), ('MinIO', 'MinIO'),
    ('Stripe', 'Stripe'), ('JUnit 5', 'JUnit'),
    ('MockMvc', 'MockMvc'), ('Testcontainers', 'Testcontainers'), ('Docker', 'Docker'),
    ('Kubernetes', 'Kubernetes'), ('GitHub Actions', 'GithubActions'), ('Git', 'Git'),
]
TOOL_COLUMNS = 10
TOOL_SLOT_WIDTH = '8.333333%'
TOOL_URLS = {
    'Java': 'https://dev.java/',
    'Go': 'https://go.dev/',
    'Python': 'https://www.python.org/',
    'TypeScript': 'https://www.typescriptlang.org/',
    'JavaScript': 'https://developer.mozilla.org/en-US/docs/Web/JavaScript',
    'Spring Boot': 'https://spring.io/projects/spring-boot/',
    'NestJS': 'https://nestjs.com/',
    'Next.js': 'https://nextjs.org/',
    'Keycloak': 'https://www.keycloak.org/',
    'JUnit 5': 'https://junit.org/',
    'PostgreSQL': 'https://www.postgresql.org/',
    'MySQL': 'https://www.mysql.com/',
    'SQLite': 'https://www.sqlite.org/',
    'Redis': 'https://redis.io/',
    'RabbitMQ': 'https://www.rabbitmq.com/',
    'Testcontainers': 'https://testcontainers.com/',
    'Docker': 'https://www.docker.com/',
    'Kubernetes': 'https://kubernetes.io/',
    'GitHub Actions': 'https://github.com/features/actions',
    'Git': 'https://git-scm.com/',
    'Restate': 'https://restate.dev/',
    'ConnectRPC': 'https://connectrpc.com/',
    'Protobuf': 'https://protobuf.dev/',
    'Stripe': 'https://stripe.com/',
    'MinIO': 'https://www.min.io/',
    'SQL': 'https://www.postgresql.org/docs/current/sql.html',
    'REST': 'https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm',
    'OAuth 2.0': 'https://oauth.net/2/',
    'OpenID Connect': 'https://openid.net/developers/how-connect-works/',
    'MockMvc': 'https://docs.spring.io/spring-framework/reference/testing/mockmvc.html',
}
ACTIVITY_COLORS = {
    'light': ['#e5dccf', '#d4b7a2', '#c49478', '#af6d51', '#934a36'],
    'dark': ['#25344a', '#4d5360', '#7b746e', '#a2957c', '#d1b98f'],
}


def activity_dates():
    start = date.fromisoformat(ACTIVITY['days'][0]['date'])
    end = date.fromisoformat(ACTIVITY['days'][-1]['date'])
    return f'{start:%d %b %Y} – {end:%d %b %Y}'


def activity_summary():
    return f'{ACTIVITY["total"]:,} GitHub contributions · {activity_dates()}.'

def txt(x, y, text, size=16, color=None, family=SANS, **attrs):
    if family == SERIF and attrs.get('font_style') != 'italic':
        attrs.setdefault('font_weight', 600)
    attr = ' '.join(f'{k.replace("_","-")}="{escape(str(v),quote=True)}"' for k,v in attrs.items())
    return f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" fill="{color or "currentColor"}" {attr}>{escape(text)}</text>'

def line(x1,y1,x2,y2,color):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="1"/>'

def label(x,y,text,p,size=11,**attrs):
    return txt(x,y,text,size,p['muted'],MONO,letter_spacing='1.2',**attrs)

def image_uri(path):
    mime = 'image/jpeg' if path.suffix=='.jpg' else 'image/svg+xml'
    return 'data:'+mime+';base64,'+base64.b64encode(path.read_bytes()).decode()

@lru_cache(maxsize=None)
def font_face(family, filename, weight, style):
    data = base64.b64encode((ASSETS / 'fonts' / filename).read_bytes()).decode()
    return f"@font-face{{font-family:'{family}';font-style:{style};font-weight:{weight};src:url(data:font/woff;base64,{data}) format('woff')}}"

def svg(w,h,title,description,body):
    fonts = ''.join(font_face(*font) for font in FONTS
                    if font[0] in body and (font[3] != 'italic' or 'font-style="italic"' in body))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">
<title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc>
<style>{fonts}.still{{display:none}} @media(prefers-reduced-motion:reduce){{.moving{{display:none}}.still{{display:inline}}}}</style>
{body}
</svg>'''

def background(w,h,p):
    return f'<rect width="{w}" height="{h}" fill="{p["canvas"]}"/>'

def card(x,y,w,h,p):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{p["card"]}"/>'

def morph(cx,cy,scale,p):
    # Matching path commands permit continuous interpolation.
    circle='M0 -50 C28 -50 50 -28 50 0 C50 28 28 50 0 50 C-28 50 -50 28 -50 0 C-50 -28 -28 -50 0 -50 Z'
    squircle='M0 -50 C40 -50 50 -40 50 0 C50 40 40 50 0 50 C-40 50 -50 40 -50 0 C-50 -40 -40 -50 0 -50 Z'
    diamond='M0 -50 C0 -50 50 0 50 0 C50 0 0 50 0 50 C0 50 -50 0 -50 0 C-50 0 0 -50 0 -50 Z'
    values=';'.join([circle,circle,squircle,squircle,diamond,diamond,circle,circle])
    times='0;.35;.42;.5;.64;.74;.84;1'
    anim=f'<animate attributeName="d" values="{values}" keyTimes="{times}" dur="16s" repeatCount="indefinite" calcMode="spline" keySplines="'+';'.join(['.42 0 .58 1']*7)+'"/>'
    avatar=image_uri(ASSETS/'avatar.jpg')
    pic=f'<image x="-50" y="-50" width="100" height="100" preserveAspectRatio="xMidYMid slice" xlink:href="{avatar}"'
    return f'''<g transform="translate({cx} {cy}) scale({scale})">
<defs><clipPath id="avatar-morph"><path d="{circle}">{anim}</path></clipPath><clipPath id="avatar-still"><circle r="50"/></clipPath></defs>
<g class="moving"><path d="{circle}" fill="{p['ink']}">{anim}</path>
{pic} clip-path="url(#avatar-morph)"><animate attributeName="opacity" values="1;1;1;0;0;0;1;1" keyTimes="{times}" dur="16s" repeatCount="indefinite"/></image>
<path d="{circle}" fill="none" stroke="{p['accent']}" stroke-width=".8" opacity=".65" transform="scale(1.09)">{anim}</path></g>
<g class="still">{pic} clip-path="url(#avatar-still)"/></g></g>'''

def identity(theme,mobile=False):
    p=PALETTES[theme];w=600 if mobile else 960;m=30 if mobile else 36
    s=label(m,32,'BACKEND / RESEARCH',p,13 if mobile else 10)
    if not mobile:s+=label(w-m,32,'DICKINSON · 2027',p,10,text_anchor='end')
    s+=morph(45 if mobile else 80,107,.52 if mobile else .72,p)
    x=90 if mobile else 144
    s+=txt(x,108,DATA['name'],42,p['ink'],SERIF,letter_spacing='-1')
    s+=txt(x+1,138,'Backend builder & researcher',18 if mobile else 16,p['muted'])
    return s


def profile_header(theme, mobile=False):
    width, height = (600, 154) if mobile else (960, 150)
    return svg(width, height, DATA['name'], 'Backend builder & researcher',
               background(width, height, PALETTES[theme]) + identity(theme, mobile))


def contacts():
    return [
        ('location', DATA['location'], DATA['location_full'], None, 112),
        ('linkedin', 'LinkedIn', DATA['linkedin'], DATA['linkedin'], 96),
        ('email', 'Email', DATA['email'], 'mailto:' + DATA['email'], 80),
        ('phone', 'Phone', DATA['phone'], 'tel:' + re.sub(r'[^+0-9]', '', DATA['phone']), 80),
    ]


def contact_art(stem, theme, mobile=False):
    p = PALETTES[theme]
    widths = {'left': 144, 'right': 448, **{item[0]: item[4] for item in contacts()}}
    width = widths[stem] * (0.625 if mobile else 1)
    height = 52 if mobile else 42
    body = background(width, height, p)
    if stem in ('left', 'right'):
        return svg(width, height, '', '', body)
    item = next(item for item in contacts() if item[0] == stem)
    icons = {
        'location': '<path d="M12 22s8-7.2 8-13a8 8 0 0 0-16 0c0 5.8 8 13 8 13Z"/><circle cx="12" cy="9" r="2.7"/>',
        'linkedin': '<rect x="3" y="9" width="4" height="12"/><circle cx="5" cy="4" r="2"/><path d="M11 21V9h4v2c1-2 6-3 6 3v7h-4v-6c0-3-2-3-2 0v6Z"/>',
        'email': '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m3 6 9 7 9-7"/>',
        'phone': '<path d="M21 16v3a2 2 0 0 1-2 2A18 18 0 0 1 3 5a2 2 0 0 1 2-2h3l2 5-3 2a14 14 0 0 0 7 7l2-3Z"/>',
    }
    size = 22 if mobile else 16
    if mobile and stem == 'location':
        body += txt(0, 19, DATA['location'].split(',')[0], 18, p['muted'])
    else:
        body += f'<g transform="translate(0 3) scale({size/24})" fill="none" stroke="{p["muted"]}" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round">{icons[stem]}</g>'
        if not mobile:
            body += txt(size + 6, 17, item[1], 13.5, p['muted'])
    return svg(width, height, item[1], item[2], body)


def contact_links():
    def piece(stem, width, title=''):
        return picture('contact/' + stem, title, width=f'{width/960*100:g}%', title=title, compact=True)
    pieces = [piece('left', 144)]
    for stem, name, title, href, width in contacts():
        tile = piece(stem, width, title)
        if href:
            tile = f'<a href="{escape(href, quote=True)}" title="{escape(title, quote=True)}" aria-label="{escape(name + ": " + title, quote=True)}">{tile}</a>'
        pieces.append(tile)
    pieces.append(piece('right', 448))
    return '<div>' + ''.join(pieces) + '</div>'

def project_content(index,theme,mobile=False,y=0):
    p,pr=PALETTES[theme],DATA['projects'][index]
    w,h=(600,264) if mobile else (960,158);m=30 if mobile else 36;x=m+24
    s=card(m,y,w-2*m,h,p)
    s+=label(x,y+29,pr['category'],p,12 if mobile else 10)
    s+=txt(x,y+(68 if mobile else 64),pr['name'],34 if mobile else 30,p['ink'],SERIF,letter_spacing='-.7')
    for j,row in enumerate(textwrap.wrap(pr['description'],width=37 if mobile else 70)):
        s+=txt(x,y+(108 if mobile else 94)+j*(31 if mobile else 24),row,23 if mobile else 18,p['ink'])
    if mobile:
        tokens=pr['stack'].split(' · ')
        for j,row in enumerate([' · '.join(tokens[:2]),' · '.join(tokens[2:])]):
            s+=txt(x,y+219+j*24,row,17,p['muted'],MONO)
    else:
        s+=txt(x,y+139,pr['stack'],12,p['muted'],MONO)
    return s


def project_art(index, theme, mobile=False):
    project = DATA['projects'][index]
    width, height = (600, 282) if mobile else (960, 176)
    description = project['description'] + ' ' + project['stack'] + '.'
    return svg(width, height, project['name'], description,
               background(width, height, PALETTES[theme]) + project_content(index, theme, mobile))


def project_links():
    cards = []
    for index, project in enumerate(DATA['projects']):
        url = escape(project['url'], quote=True)
        title = escape('Open ' + project['name'] + ' repository', quote=True)
        alt = project['name'] + '. ' + project['description'] + ' ' + project['stack'] + '.'
        artwork = picture(f'project-{index + 1}', alt, compact=True)
        cards.append(f'<div><a href="{url}" title="{title}" aria-label="{title}">{artwork}</a></div>')
    return '\n'.join(cards)


def tools_heading(theme, mobile=False):
    width, height, margin = (600, 44, 30) if mobile else (960, 42, 36)
    p = PALETTES[theme]
    return svg(width, height, 'Tools I work with', 'Linked technology icons follow.',
               background(width, height, p) + label(margin, 24, '02 - TOOLS I WORK WITH', p, 14 if mobile else 11))


def tool_links():
    """Real README links provide native tooltips and keyboard/touch navigation."""
    def piece(stem, width, title=''):
        name = escape(title, quote=True)
        return (
            '<picture>'
            f'<source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/tools/{stem}-mobile-dark.svg">'
            f'<source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="./assets/tools/{stem}-mobile-light.svg">'
            f'<source media="(prefers-color-scheme: dark)" srcset="./assets/tools/{stem}-dark.svg">'
            f'<img src="./assets/tools/{stem}-light.svg" alt="{name}" title="{name}" width="{width}" align="top">'
            '</picture>'
        )
    icons = []
    for name, stem in ICONS:
        title = escape(name, quote=True)
        url = escape(TOOL_URLS[name], quote=True)
        icons.append(f'<a href="{url}" title="{title}">' + piece(stem, TOOL_SLOT_WIDTH, name) + '</a>')
    # Adjacent percentage-width images share one painted card. No whitespace,
    # paragraph margins, tables, or custom README CSS can split the columns.
    rows = []
    for i in range(0, len(icons), TOOL_COLUMNS):
        row = icons[i:i+TOOL_COLUMNS]
        blanks = TOOL_COLUMNS - len(row)
        rows.append('<div>' + piece('left', TOOL_SLOT_WIDTH) + ''.join(row)
                    + piece('empty', TOOL_SLOT_WIDTH) * blanks
                    + piece('right', TOOL_SLOT_WIDTH) + '</div>')
    return '<div>\n<div>' + picture('tools/top', '', height=24) + '</div>\n' + '\n'.join(rows) + '\n<div>' + picture('tools/bottom', '', height=24) + '</div>\n</div>'


def tool_tile(index, theme, mobile=False):
    """Paint one clickable slice of the shared tools card, including its icon."""
    name, stem = ICONS[index]
    p = PALETTES[theme]
    width, height, size = (50, 64, 44) if mobile else (80, 72, 56)
    center = width / 2
    themed = ASSETS / 'icons' / f'{stem}-{theme.title()}.svg'
    path = themed if themed.exists() else ASSETS / 'icons' / f'{stem}.svg'
    markup = re.sub(r'<\?xml.*?\?>', '', path.read_text(encoding='utf-8')).strip()
    markup = re.sub(r'\s(?:width|height)="[^"]*"', '', markup, count=2)
    markup = markup.replace('<svg ', f'<svg x="{center-size/2:g}" y="{(height-size)/2:g}" width="{size}" height="{size}" ', 1)
    # Named badges use the same monospaced face as the profile labels.
    markup = re.sub(r'font-family="[^"]*monospace[^"]*"', f'font-family="{MONO}"', markup)
    if 'Profile Mono' in markup:
        markup = re.sub(r'font-weight="[^"]*"', 'font-weight="400"', markup)
    body = f'<rect width="{width}" height="{height}" fill="{p["card"]}"/>'
    return svg(width, height, name, name, body + markup)


def tool_padding(edge, theme, mobile=False):
    p = PALETTES[theme]
    width, height, margin = (50, 64, 30) if mobile else (80, 72, 36)
    if edge == 'empty':
        return svg(width, height, '', '', f'<rect width="{width}" height="{height}" fill="{p["card"]}"/>')
    x = margin if edge == 'left' else 0
    return svg(width, height, '', '', background(width, height, p)
               + f'<rect x="{x}" width="{width-margin}" height="{height}" fill="{p["card"]}"/>')


def tool_cap(edge, theme, mobile=False):
    p = PALETTES[theme]
    width, margin = (600, 30) if mobile else (960, 36)
    height = 18
    # Crop the opposite rounded edge so each cap joins the rectangular rows.
    y = 0 if edge == 'top' else -3
    return svg(width, height, '', '', background(width, height, p) + card(margin, y, width-2*margin, height+3, p)).replace('<svg ', '<svg preserveAspectRatio="none" ', 1)

def activity_calendar(theme, mobile, y):
    """Use the same days in both layouts; mobile wraps the year into two rows."""
    p = PALETTES[theme]
    colors = ACTIVITY_COLORS[theme]
    margin, width, height = (30, 540, 432) if mobile else (36, 888, 224)
    left, right = margin + 24, margin + width - 24
    first = date.fromisoformat(ACTIVITY['days'][0]['date'])
    first_sunday = first - timedelta(days=(first.weekday() + 1) % 7)
    week_count = ((date.fromisoformat(ACTIVITY['days'][-1]['date']) - first_sunday).days // 7) + 1
    columns = (week_count + 1) // 2 if mobile else week_count
    pitch, size = (17, 12) if mobile else (15, 11)
    grid_left = left + 32
    s = card(margin, y, width, height, p)
    s += txt(left, y + 36, f'{ACTIVITY["total"]:,} contributions', 28 if mobile else 26, p['ink'], SERIF)
    s += label(right, y + 34, 'PAST YEAR', p, 11 if mobile else 10, text_anchor='end')
    s += txt(left if mobile else right, y + (66 if mobile else 61), activity_dates(), 16 if mobile else 12, p['muted'], MONO, text_anchor='start' if mobile else 'end')

    rows = 2 if mobile else 1
    for row in range(rows):
        grid_top = y + (106 + row * 156 if mobile else 88)
        for weekday, name in [(1, 'M'), (3, 'W'), (5, 'F')]:
            s += txt(left, grid_top + weekday * pitch + size - 1, name, 12 if mobile else 10, p['muted'], MONO)
        last_label_column = -4
        last_month = None
        for column in range(columns):
            week = row * columns + column
            if week >= week_count:
                break
            # Thursday identifies the month containing most days of this week.
            month = first_sunday + timedelta(days=week * 7 + 4)
            if month.month != last_month:
                if column - last_label_column >= 3 and column <= columns - 3:
                    s += txt(grid_left + column * pitch, grid_top - 12, month.strftime('%b'), 13 if mobile else 10, p['muted'], MONO)
                    last_label_column = column
                last_month = month.month

    for day in ACTIVITY['days']:
        current = date.fromisoformat(day['date'])
        offset = (current - first_sunday).days
        week, weekday = divmod(offset, 7)
        row, column = divmod(week, columns)
        x = grid_left + column * pitch
        top = y + (106 + row * 156 if mobile else 88)
        cell_y = top + weekday * pitch
        title = f'{current.isoformat()}: {day["count"]} contribution' + ('' if day['count'] == 1 else 's')
        s += f'<rect class="activity-day" data-date="{current}" data-count="{day["count"]}" x="{x}" y="{cell_y}" width="{size}" height="{size}" rx="2" fill="{colors[day["level"]]}"><title>{title}</title></rect>'

    legend_y = y + height - 22
    legend_left = right - (130 if mobile else 113)
    s += txt(legend_left - 10, legend_y + 8, 'Less', 13 if mobile else 10, p['muted'], MONO, text_anchor='end')
    for level, color in enumerate(colors):
        s += f'<rect x="{legend_left + level * 16}" y="{legend_y - 2}" width="11" height="11" rx="2" fill="{color}"/>'
    s += txt(right, legend_y + 8, 'More', 13 if mobile else 10, p['muted'], MONO, text_anchor='end')
    return s


def profile_overview(theme,mobile=False):
    p=PALETTES[theme];w,h=(600,222) if mobile else (960,128);m=30 if mobile else 36
    s=line(m,176,w-m,176,p['rule'])
    if mobile:
        for y,row in [(216,'I build backend systems and study'),(249,'how transformers compute.')]:
            s+=txt(m,y,row,26,p['ink'])
        s+=txt(m,299,'CS + Mathematics · Dickinson College',21,p['muted'])
        s+=txt(m,329,'Music minor · Class of 2027',21,p['muted'])
        s+=label(m,376,'01 — SELECTED WORK',p,14)
    else:
        s+=txt(m,214,'I build backend systems and study how transformers compute.',20,p['ink'])
        s+=txt(m,244,'CS + Mathematics · Dickinson College · Music minor · Class of 2027',16,p['muted'])
        s+=label(m,286,'01 — SELECTED WORK',p)
    description=DATA['intro']+' Selected project repositories follow.'
    return svg(w,h,'Introduction and selected work',description,background(w,h,p)+'<g transform="translate(0 -176)">'+s+'</g>')


def activity_art(theme,mobile=False):
    p=PALETTES[theme];w,h=(600,580) if mobile else (960,372);m=30 if mobile else 36
    bottom = 486 if mobile else 278
    s=background(w,h,p)+label(m,32,'03 - GITHUB ACTIVITY',p,14 if mobile else 11)
    s+=activity_calendar(theme,mobile,54)
    s+=line(m,bottom+34,w-m,bottom+34,p['rule'])
    s+=txt(w-m,bottom+68,DATA['motto'],23 if mobile else 19,p['muted'],SERIF,font_style='italic',text_anchor='end')
    return svg(w,h,'GitHub activity',activity_summary()+' '+DATA['motto'],s)

def picture(base,alt,*,height=None,width='100%',title='',compact=False):
    height_attr = f' height="{height}"' if height is not None else ''
    title_attr = f' title="{escape(title,quote=True)}"' if title else ''
    markup = f'''<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/{base}-mobile-dark.svg">
  <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="./assets/{base}-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/{base}-dark.svg">
  <img src="./assets/{base}-light.svg" alt="{escape(alt,quote=True)}" width="{width}"{height_attr}{title_attr} align="top">
</picture>'''
    return re.sub(r'>\s+<', '><', markup) if compact else markup

def readme():
    alt=DATA['intro']+' Selected project repositories follow.'
    parts=['<!-- Generated by scripts/build.py. Edit profile.json for copy and links. -->',
           '<div>'+picture('header',DATA['name']+'. Backend builder & researcher.')+'</div>',
           contact_links(),'<div>'+picture('profile',alt)+'</div>',project_links(),
           '<div>'+picture('tools-heading','02 - Tools I work with')+'</div>',
           tool_links(),picture('activity',activity_summary()+' '+DATA['motto'])]
    return '\n\n'.join(parts)+'\n'

def preview(body):
    content=re.sub(r'\./(assets/[^"\s]+\.svg)',lambda m:image_uri(ROOT/m.group(1)),body)
    return (LOCAL/'preview-template.html').read_text(encoding='utf-8').replace('<!-- PROFILE -->',content)

def main():
    (ASSETS/'tools').mkdir(exist_ok=True)
    (ASSETS/'contact').mkdir(exist_ok=True)
    for theme in PALETTES:
        for mobile in [False,True]:
            suffix=('-mobile' if mobile else '')+'-'+theme+'.svg'
            (ASSETS/('header'+suffix)).write_text(profile_header(theme,mobile),encoding='utf-8',newline='\n')
            for stem in ['left', 'right'] + [item[0] for item in contacts()]:
                (ASSETS/'contact'/(stem+suffix)).write_text(contact_art(stem,theme,mobile),encoding='utf-8',newline='\n')
            (ASSETS/('profile'+suffix)).write_text(profile_overview(theme,mobile),encoding='utf-8',newline='\n')
            for index in range(len(DATA['projects'])):
                (ASSETS/(f'project-{index + 1}'+suffix)).write_text(project_art(index,theme,mobile),encoding='utf-8',newline='\n')
            (ASSETS/('tools-heading'+suffix)).write_text(tools_heading(theme,mobile),encoding='utf-8',newline='\n')
            (ASSETS/('activity'+suffix)).write_text(activity_art(theme,mobile),encoding='utf-8',newline='\n')
            for index, (_, stem) in enumerate(ICONS):
                (ASSETS/'tools'/(stem+suffix)).write_text(tool_tile(index,theme,mobile),encoding='utf-8',newline='\n')
            for edge in ('top', 'bottom'):
                (ASSETS/'tools'/(edge+suffix)).write_text(tool_cap(edge,theme,mobile),encoding='utf-8',newline='\n')
            padding = ('left', 'right', 'empty') if len(ICONS) % TOOL_COLUMNS else ('left', 'right')
            for edge in padding:
                (ASSETS/'tools'/(edge+suffix)).write_text(tool_padding(edge,theme,mobile),encoding='utf-8',newline='\n')
    md=readme()
    (ROOT/'README.md').write_text(md,encoding='utf-8',newline='\n')
    print('Built README and themed/responsive SVGs.')
    if (LOCAL/'preview-template.html').is_file():
        (LOCAL/'preview.html').write_text(preview(md),encoding='utf-8',newline='\n')
        print('Updated local/preview.html.')

if __name__=='__main__':main()

