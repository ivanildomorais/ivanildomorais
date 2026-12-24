# Gera os SVG do README de perfil. Uso: python gerar_assets.py <pasta assets>
import io, os, sys

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
FONT = "'Segoe UI', system-ui, -apple-system, Roboto, Helvetica, Arial, sans-serif"
NAVY, NAVY2, NAVY3 = '#0b1220', '#111b2e', '#16223a'
LINE, LINE2 = '#24324c', '#2c3d5c'
BLUE, BLUE_L, RED = '#2f5fa8', '#7fb0f5', '#e5202a'
ON_DARK, STEEL = '#c5d0dd', '#8fa3b8'


def save(name, svg):
    io.open(os.path.join(OUT, name), 'w', encoding='utf-8', newline='\n').write(svg.strip() + '\n')


def plates(cx, w, h, t, cys, animate=False):
    tops = ['#16223a', '#18263f', '#1a2a46', BLUE, '#1c2c49']
    s = ''
    for i, cy in enumerate(cys):
        blue = i == 3
        sl, sr = ('#1d3d70', '#24498a') if blue else ('#0a101c', '#0d1524')
        st = '#3a6cb8' if blue else LINE
        stt = '#5a8ad0' if blue else ('#3a4d70' if i == 4 else LINE2)
        L, R = cx - w, cx + w
        cls = f' class="pl p{i}"' if animate else ''
        s += f'<g{cls}>'
        s += f'<polygon points="{L},{cy} {cx},{cy+h} {cx},{cy+h+t} {L},{cy+t}" fill="{sl}" stroke="{st}"/>'
        s += f'<polygon points="{cx},{cy+h} {R},{cy} {R},{cy+t} {cx},{cy+h+t}" fill="{sr}" stroke="{st}"/>'
        s += f'<polygon points="{L},{cy} {cx},{cy-h} {R},{cy} {cx},{cy+h}" fill="{tops[i]}" stroke="{stt}"/>'
        if i == 4:
            s += f'<polyline class="fio" points="{L},{cy} {cx},{cy+h} {R},{cy}" fill="none" stroke="{RED}" stroke-width="3" stroke-linecap="round"/>'
        s += '</g>\n'
    return s


def defs(w, h, rx, uid='a', glow=None):
    g = ''
    if glow:
        g = (f'<radialGradient id="br{uid}" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{BLUE}" stop-opacity="0.38"/>'
             f'<stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient>')
    return (f'<defs><linearGradient id="fd{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{NAVY}"/>'
            f'<stop offset="1" stop-color="{NAVY2}"/></linearGradient>{g}'
            f'<pattern id="pt{uid}" width="28" height="28" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#ffffff" fill-opacity="0.045"/></pattern>'
            f'<clipPath id="rc{uid}"><rect width="{w}" height="{h}" rx="{rx}"/></clipPath></defs>')


# ---------------------------------------------------------------- cabecalho
W, H = 1000, 360
css = '''
<style>
  .pl{animation:flutua 7s ease-in-out infinite}
  .p0{animation-delay:0s}.p1{animation-delay:.35s}.p2{animation-delay:.7s}.p3{animation-delay:1.05s}.p4{animation-delay:1.4s}
  .fio{stroke-dasharray:260;animation:traco 2.2s ease-out both .4s}
  .brilho{animation:pulsa 7s ease-in-out infinite}
  .t1{animation:entra .9s ease-out both .1s}.t2{animation:entra .9s ease-out both .3s}.t3{animation:entra .9s ease-out both .5s}
  .barra{transform-origin:60px 78px;animation:cresce .8s ease-out both}
  @keyframes flutua{0%,100%{transform:translateY(0)}50%{transform:translateY(-5px)}}
  @keyframes traco{from{stroke-dashoffset:260}to{stroke-dashoffset:0}}
  @keyframes pulsa{0%,100%{opacity:.75}50%{opacity:1}}
  @keyframes entra{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:translateY(0)}}
  @keyframes cresce{from{transform:scaleX(0)}to{transform:scaleX(1)}}
  @media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>'''
save('cabecalho.svg', f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">
<title id="t">Ivanildo Morais</title>
<desc id="d">Coordenador de Infraestrutura e TI. Nuvem, Segurança da Informação e Governança.</desc>
{defs(W, H, 20, 'a', glow=True)}{css}
<g clip-path="url(#rca)">
<rect width="{W}" height="{H}" fill="url(#fda)"/>
<rect width="{W}" height="{H}" fill="url(#pta)"/>
<ellipse class="brilho" cx="860" cy="190" rx="270" ry="220" fill="url(#bra)"/>
<g stroke-linejoin="round" stroke-width="1.5">
{plates(860, 110, 52, 10, [262, 228, 194, 160, 126], animate=True)}</g>
<g font-family="{FONT}">
<rect class="barra" x="60" y="76" width="52" height="5" rx="2.5" fill="{RED}"/>
<text class="t1" x="60" y="168" font-size="76" font-weight="800" fill="#ffffff" letter-spacing="-1.5">Ivanildo Morais</text>
<text class="t2" x="60" y="222" font-size="36" font-weight="500" fill="{ON_DARK}">Coordenador de Infraestrutura e TI</text>
<text class="t3" x="60" y="282" font-size="26" font-weight="600" fill="{STEEL}">Nuvem · Segurança da Informação · Governança</text>
</g>
<rect x="0.75" y="0.75" width="{W-1.5}" height="{H-1.5}" rx="19.25" fill="none" stroke="{LINE}" stroke-width="1.5"/>
</g></svg>''')

# ---------------------------------------------------------------- cabecalho para celular
# Desenho proprio para telas estreitas: texto empilhado e maior, especialidades em lista, placas menores.
# O README troca para este arquivo com <picture> quando a tela tem ate 600 px.
W, H = 620, 392
# No celular a imagem aparece com metade do tamanho, entao a flutuacao precisa de mais curso para ser percebida.
css_cel = (css.replace('transform-origin:60px 78px', 'transform-origin:44px 58px')
              .replace('translateY(-5px)', 'translateY(-12px)'))
assert 'translateY(-12px)' in css_cel
lista = ''.join(
    f'<circle cx="50" cy="{y-8}" r="4" fill="{BLUE_L}"/>'
    f'<text x="66" y="{y}" font-size="25" font-weight="600" fill="{STEEL}">{t}</text>'
    for y, t in [(252, 'Nuvem'), (290, 'Segurança da Informação'), (328, 'Governança')])
save('cabecalho-celular.svg', f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">
<title id="t">Ivanildo Morais</title>
<desc id="d">Coordenador de Infraestrutura e TI. Nuvem, Segurança da Informação e Governança.</desc>
{defs(W, H, 22, 'm', glow=True)}{css_cel}
<g clip-path="url(#rcm)">
<rect width="{W}" height="{H}" fill="url(#fdm)"/>
<rect width="{W}" height="{H}" fill="url(#ptm)"/>
<ellipse class="brilho" cx="500" cy="280" rx="200" ry="170" fill="url(#brm)"/>
<g stroke-linejoin="round" stroke-width="1.4">
{plates(500, 76, 36, 8, [322, 300, 278, 256, 234], animate=True)}</g>
<g font-family="{FONT}">
<rect class="barra" x="44" y="56" width="48" height="5" rx="2.5" fill="{RED}"/>
<text class="t1" x="44" y="126" font-size="56" font-weight="800" fill="#ffffff" letter-spacing="-1">Ivanildo Morais</text>
<text class="t2" x="44" y="170" font-size="28" font-weight="500" fill="{ON_DARK}">Coordenador de Infraestrutura e TI</text>
<g class="t3">{lista}</g>
</g>
<rect x="0.75" y="0.75" width="{W-1.5}" height="{H-1.5}" rx="21.25" fill="none" stroke="{LINE}" stroke-width="1.5"/>
</g></svg>""")

# ---------------------------------------------------------------- icones (ladrilho)
ICONS = {
    'nuvem': '<path d="M7 18h10a4 4 0 0 0 .6-7.95A5.5 5.5 0 0 0 7.1 9.6 4.2 4.2 0 0 0 7 18z"/><path class="r" d="M12 15.5v-4M10.3 13l1.7-1.7 1.7 1.7"/>',
    'colaboracao': '<circle cx="9" cy="9" r="3"/><path d="M3.5 19c0-3 2.5-5 5.500-5s5.500 2 5.500 5"/><circle class="r" cx="17" cy="10" r="2.300"/><path class="r" d="M16.5 14.200c2.400.200 4 1.900 4 4.300"/>',
    'seguranca': '<path d="M12 3l7 3v5.500c0 4.200-2.900 7.600-7 9-4.100-1.400-7-4.800-7-9V6l7-3z"/><path class="r" d="M9 12l2.200 2.200L15 10.500"/>',
    'governanca': '<rect x="9" y="3" width="6" height="4" rx="1"/><rect x="3" y="16" width="6" height="4" rx="1"/><rect class="r" x="15" y="16" width="6" height="4" rx="1"/><path d="M12 7v5M6 16v-4h12v4"/>',
    'privacidade': '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/><path class="r" d="M12 14.500v2.500"/>',
    'automacao': '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 10l3 2.500L7 15"/><path class="r" d="M12.500 15H17"/>',
}
for name, body in ICONS.items():
    save(f'ic-{name}.svg', f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64" role="presentation">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{NAVY3}"/><stop offset="1" stop-color="{NAVY}"/></linearGradient></defs>
<style>g{{fill:none;stroke:{BLUE_L};stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}}.r{{stroke:{RED}}}</style>
<rect x="1" y="1" width="62" height="62" rx="15" fill="url(#g)" stroke="{LINE2}" stroke-width="1.5"/>
<g transform="translate(14 14) scale(1.5)">{body}</g>
</svg>''')

# numeros 01..04
for n in range(1, 5):
    save(f'n-0{n}.svg', f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64" role="presentation">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{NAVY3}"/><stop offset="1" stop-color="{NAVY}"/></linearGradient></defs>
<rect x="1" y="1" width="62" height="62" rx="15" fill="url(#g)" stroke="{LINE2}" stroke-width="1.5"/>
<text x="32" y="40" text-anchor="middle" font-family="{FONT}" font-size="24" font-weight="800" fill="#ffffff" letter-spacing="-0.5">0{n}</text>
<rect x="22" y="47" width="20" height="3" rx="1.5" fill="{RED}"/>
</svg>''')

# ---------------------------------------------------------------- icones de titulo (sem ladrilho)
TITLES = {
    'areas': '<rect x="3" y="3" width="7.500" height="7.500" rx="1.500"/><rect x="13.500" y="3" width="7.500" height="7.500" rx="1.500"/><rect x="3" y="13.500" width="7.500" height="7.500" rx="1.500"/><rect class="r" x="13.500" y="13.500" width="7.500" height="7.500" rx="1.500"/>',
    'projetos': '<path d="M12 3l9 4.500-9 4.500-9-4.500L12 3z"/><path d="M3 12l9 4.500 9-4.500"/><path class="r" d="M3 16.500L12 21l9-4.500"/>',
    'metodo': '<path d="M4 6.500l1.800 1.800L9 5"/><path d="M12.500 6.500H20"/><path d="M4 12.500l1.800 1.800L9 11"/><path d="M12.500 12.500H20"/><path class="r" d="M4 18.500l1.800 1.800L9 17"/><path class="r" d="M12.500 18.500H20"/>',
    'frameworks': '<path d="M12 3l7 3v5.500c0 4.200-2.900 7.600-7 9-4.100-1.400-7-4.800-7-9V6l7-3z"/><path class="r" d="M9 12l2.200 2.200L15 10.500"/>',
    'formacao': '<path d="M12 4l10 5-10 5L2 9l10-5z"/><path d="M6 11.500V16c0 1.500 2.700 3 6 3s6-1.500 6-3v-4.500"/><path class="r" d="M22 9v5"/>',
    'contato': '<rect x="3" y="5" width="18" height="14" rx="2"/><path class="r" d="M3.500 7l8.500 6 8.500-6"/>',
}
for name, body in TITLES.items():
    save(f'tt-{name}.svg', f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" role="presentation">
<style>g{{fill:none;stroke:#4a7fd0;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}}.r{{stroke:{RED}}}</style>
<g>{body}</g></svg>''')

# ---------------------------------------------------------------- etiquetas de tecnologia
CHIPS = [('aws', 'AWS'), ('m365', 'Microsoft 365'), ('workspace', 'Google Workspace'), ('iso', 'ISO 27000'),
         ('cis', 'CIS Controls'), ('nist', 'NIST CSF'),
         ('itil', 'ITIL'), ('lgpd', 'LGPD'), ('devops', 'DevOps')]
for slug, label in CHIPS:
    w = int(len(label) * 8.1 + 44)
    save(f'tag-{slug}.svg', f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 34" width="{w}" height="34" role="img" aria-label="{label}">
<rect x="0.75" y="0.75" width="{w-1.5}" height="32.5" rx="16.25" fill="{NAVY3}" stroke="#3a4d70" stroke-width="1.5"/>
<circle cx="17" cy="17" r="3.5" fill="{BLUE_L}"/>
<text x="29" y="22" font-family="{FONT}" font-size="14.5" font-weight="600" fill="#e6edf5">{label}</text>
</svg>''')

# ---------------------------------------------------------------- siglas dos frameworks e situacao
for slug, sigla in [('iso', 'ISO 27000'), ('cis-controls', 'CIS Controls'), ('cis-benchmarks', 'CIS Benchmarks'),
                    ('nist', 'NIST CSF'), ('soc2', 'SOC 2'), ('lgpd', 'LGPD')]:
    w = int(len(sigla) * 13.2 + 44)
    # No celular a coluna comporta ate 152 px com a etiqueta a 40 px de altura (208 px no desenho).
    ajuste = ''
    if w > 208:
        w = 208
        ajuste = ' textLength="160" lengthAdjust="spacingAndGlyphs"'
    save(f'fw-{slug}.svg', f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 56" width="{w}" height="56" role="img" aria-label="{sigla}">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{NAVY3}"/><stop offset="1" stop-color="{NAVY}"/></linearGradient></defs>
<rect x="1" y="1" width="{w-2}" height="54" rx="13" fill="url(#g)" stroke="{LINE2}" stroke-width="1.5"/>
<rect x="18" y="16" width="4" height="24" rx="2" fill="{RED}"/>
<text x="34" y="36" font-family="{FONT}" font-size="22" font-weight="800" fill="#ffffff" letter-spacing="-0.3"{ajuste}>{sigla}</text>
</svg>''')

for slug, txt, cor in [('aplicado', 'Aplicado', '#4a7fd0'), ('consolidacao', 'Em consolidação', '#8fa3b8')]:
    w = int(len(txt) * 7.6 + 40)
    save(f'st-{slug}.svg', f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 26" width="{w}" height="26" role="img" aria-label="{txt}">
<rect x="0.75" y="0.75" width="{w-1.5}" height="24.5" rx="12.25" fill="{NAVY3}" stroke="{cor}" stroke-width="1.5"/>
<circle cx="14" cy="13" r="3.5" fill="{cor}"/>
<text x="25" y="17.5" font-family="{FONT}" font-size="13" font-weight="600" fill="#e6edf5">{txt}</text>
</svg>''')

# ---------------------------------------------------------------- capas de projeto
def capa(slug, nome, linha, motivo):
    W, H = 1000, 200
    save(f'capa-{slug}.svg', f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{nome}">
{defs(W, H, 18, slug, glow=True)}
<g clip-path="url(#rc{slug})">
<rect width="{W}" height="{H}" fill="url(#fd{slug})"/><rect width="{W}" height="{H}" fill="url(#pt{slug})"/>
<ellipse cx="840" cy="100" rx="240" ry="140" fill="url(#br{slug})"/>
{motivo}
<g font-family="{FONT}">
<rect x="48" y="40" width="44" height="5" rx="2.5" fill="{RED}"/>
<text x="48" y="114" font-size="66" font-weight="800" fill="#ffffff" letter-spacing="-1.2">{nome}</text>
<text x="48" y="160" font-size="28" font-weight="500" fill="{ON_DARK}">{linha}</text>
</g>
<rect x="0.75" y="0.75" width="{W-1.5}" height="{H-1.5}" rx="17.25" fill="none" stroke="{LINE}" stroke-width="1.5"/>
</g></svg>''')


pulso = (f'<path d="M690 140h70l18-36 24 66 26-100 22 70h100" fill="none" stroke="{BLUE_L}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" opacity="0.9"/>'
         f'<circle cx="828" cy="70" r="6.5" fill="{RED}"/>')
barras = ''.join(f'<rect x="{760+i*38}" y="{158-h}" width="24" height="{h}" rx="5" fill="{RED if i==4 else BLUE}" opacity="{1 if i==4 else 0.85}"/>'
                 for i, h in enumerate([34, 58, 46, 78, 104]))
barras += f'<path d="M750 158h200" stroke="{LINE2}" stroke-width="2" stroke-linecap="round"/>'
capa('evolua', 'Evolua', 'Treino, alimentação e saúde', pulso)
capa('grana', 'Grana', 'Finanças por WhatsApp', barras)


def capa_celular(slug, nome, linha, motivo):
    W, H = 620, 210
    u = slug + 'm'
    save(f'capa-{slug}-celular.svg', f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{nome}">
{defs(W, H, 20, u, glow=True)}
<g clip-path="url(#rc{u})">
<rect width="{W}" height="{H}" fill="url(#fd{u})"/><rect width="{W}" height="{H}" fill="url(#pt{u})"/>
<ellipse cx="510" cy="90" rx="170" ry="120" fill="url(#br{u})"/>
<g transform="translate(2 22) scale(0.62)">{motivo}</g>
<g font-family="{FONT}">
<rect x="40" y="42" width="44" height="5" rx="2.5" fill="{RED}"/>
<text x="40" y="118" font-size="62" font-weight="800" fill="#ffffff" letter-spacing="-1">{nome}</text>
<text x="40" y="168" font-size="28" font-weight="500" fill="{ON_DARK}">{linha}</text>
</g>
<rect x="0.75" y="0.75" width="{W-1.5}" height="{H-1.5}" rx="19.25" fill="none" stroke="{LINE}" stroke-width="1.5"/>
</g></svg>""")


capa_celular('evolua', 'Evolua', 'Treino, alimentação e saúde', pulso)
capa_celular('grana', 'Grana', 'Finanças por WhatsApp', barras)

# ---------------------------------------------------------------- botoes de contato
def botao(slug, label, fill, stroke):
    w = int(len(label) * 10.6 + 64)
    save(f'btn-{slug}.svg', f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 46" width="{w}" height="46" role="img" aria-label="{label}">
<rect x="0.75" y="0.75" width="{w-1.5}" height="44.5" rx="11" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>
<text x="{w/2-9}" y="29" text-anchor="middle" font-family="{FONT}" font-size="17" font-weight="700" fill="#ffffff">{label}</text>
<path d="M{w-34} 23h12M{w-27} 18l5 5-5 5" fill="none" stroke="#ffffff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
</svg>''')


botao('linkedin', 'LinkedIn', BLUE, '#5a8ad0')
botao('site', 'MM Soluções em Tecnologia', NAVY3, '#3a4d70')

# ---------------------------------------------------------------- divisor e rodape
save('divisor.svg', f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 6" width="1000" height="6" role="presentation">
<rect y="2" width="1000" height="2" rx="1" fill="{STEEL}" fill-opacity="0.35"/><rect width="64" height="6" rx="3" fill="{RED}"/></svg>''')

W, H = 1000, 110
save('rodape.svg', f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Ivanildo Morais, São Paulo">
{defs(W, H, 18, 'r', glow=True)}
<g clip-path="url(#rcr)">
<rect width="{W}" height="{H}" fill="url(#fdr)"/><rect width="{W}" height="{H}" fill="url(#ptr)"/>
<ellipse cx="900" cy="55" rx="200" ry="110" fill="url(#brr)"/>
<g stroke-linejoin="round" stroke-width="1.2">{plates(908, 44, 20, 4, [74, 62, 50, 38, 26])}</g>
<g font-family="{FONT}">
<rect x="44" y="34" width="36" height="4" rx="2" fill="{RED}"/>
<text x="44" y="76" font-size="30" font-weight="700" fill="#ffffff">Ivanildo Morais <tspan fill="{STEEL}" font-weight="500">· São Paulo</tspan></text>
</g>
<rect x="0.75" y="0.75" width="{W-1.5}" height="{H-1.5}" rx="17.25" fill="none" stroke="{LINE}" stroke-width="1.5"/>
</g></svg>''')

W, H = 620, 130
save('rodape-celular.svg', f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Ivanildo Morais, São Paulo">
{defs(W, H, 20, 'rm', glow=True)}
<g clip-path="url(#rcrm)">
<rect width="{W}" height="{H}" fill="url(#fdrm)"/><rect width="{W}" height="{H}" fill="url(#ptrm)"/>
<ellipse cx="552" cy="65" rx="150" ry="110" fill="url(#brrm)"/>
<g stroke-linejoin="round" stroke-width="1.2">{plates(556, 36, 16, 4, [88, 77, 66, 55, 44])}</g>
<g font-family="{FONT}">
<rect x="40" y="40" width="40" height="4" rx="2" fill="{RED}"/>
<text x="40" y="88" font-size="32" font-weight="700" fill="#ffffff">Ivanildo Morais <tspan fill="{STEEL}" font-weight="500">· São Paulo</tspan></text>
</g>
<rect x="0.75" y="0.75" width="{W-1.5}" height="{H-1.5}" rx="19.25" fill="none" stroke="{LINE}" stroke-width="1.5"/>
</g></svg>""")

import xml.dom.minidom
n = 0
for f in os.listdir(OUT):
    if f.endswith('.svg'):
        xml.dom.minidom.parse(os.path.join(OUT, f)); n += 1
print('svg validos:', n)
