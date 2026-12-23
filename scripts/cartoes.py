"""Seis cartões de projeto. Em cada um a bola faz o papel que o projeto resolve."""
from base import *
from cabecalho import amassa

W, H, CHAO, R = 410, 306, 186, 11

def linha(x, y, w, h, cor, r=None): return f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" rx="{n(h / 2 if r is None else r)}" fill="{cor}"/>'

def visivel(p, faixas, conteudo, dentro=None, repouso=1, fade=.01):
    """Opacidade ligada só dentro das faixas [(a, b)]."""
    q = [(0, "opacity:1" if faixas[0][0] <= 0 else "opacity:0", None)]
    for a, b in faixas:
        if a > 0: q += [(a, "opacity:0", None), (a + fade, "opacity:1", None)]
        if b < p.T: q += [(b, "opacity:1", None), (b + fade, "opacity:0", None)]
    c = p.anima(q)
    return f'<g class="{c}" style="opacity:{repouso}">{conteudo}</g>'

def vira(p, x, y, w, h, r, t0, t1, ox, oy, dur=.34, corfim=None, tcor=None):
    """Bola que se abre num bloco em t0 e se recolhe em t1. (ox, oy) é onde ela estava."""
    a, b = 2 * R / w, 2 * R / h
    q = [(0, f"opacity:0;transform:scale({n(a,3)},{n(b,3)})", None), (t0 - .001, f"opacity:0;transform:scale({n(a,3)},{n(b,3)})", None),
         (t0, f"opacity:1;transform:scale({n(a,3)},{n(b,3)})", "cubic-bezier(.3,1.35,.5,1)"), (t0 + dur, "opacity:1;transform:scale(1,1)", None),
         (t1 - .26, "opacity:1;transform:scale(1,1)", VAIVEM), (t1, f"opacity:1;transform:scale({n(a,3)},{n(b,3)})", None), (t1 + .001, f"opacity:0;transform:scale({n(a,3)},{n(b,3)})", None)]
    c = p.anima(q); cc = ""
    if corfim:
        k = p.anima([(0, f"fill:{AMBAR}", None), (tcor, f"fill:{AMBAR}", VAIVEM), (tcor + .5, f"fill:{corfim}", None), (t1 - .5, f"fill:{corfim}", VAIVEM), (t1 - .26, f"fill:{AMBAR}", None)])
        cc = f' class="{k}"'
    # a origem fica onde a bola estava, para ela não "saltar" ao se abrir
    fx = x + (ox - x - R) / (1 - a) if a != 1 else ox; fy = y + (oy - y - R) / (1 - b) if b != 1 else oy
    return f'<g class="{c}" style="transform-origin:{n(fx)}px {n(fy)}px"><rect{cc} x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" rx="{n(r)}" fill="{corfim or AMBAR}"/></g>'

def surge(p, t0, t1, conteudo, ox, oy, dur=.36, curva=None, some=.25):
    c = p.anima([(0, "opacity:0;transform:scale(.6)", None), (t0, "opacity:0;transform:scale(.6)", curva or MOLA), (t0 + dur * .4, "opacity:1", None), (t0 + dur, "opacity:1;transform:scale(1)", None),
                 (t1 - some, "opacity:1;transform:scale(1)", ENTRA), (t1, "opacity:0;transform:scale(.85)", None)])
    # sem passo intermediário sem transform
    p.css[-1] = p.css[-1].replace("{opacity:1}", "{opacity:1;transform:scale(1.02)}")
    return f'<g class="{c}" style="transform-origin:{n(ox)}px {n(oy)}px">{conteudo}</g>'

def base_cartao(T, titulo, frase, pilha, rot, fase=0):
    """fase = instante em que o cartão começa a ser visto: sempre num quadro cheio."""
    p = Peca(W, H, T, rot, raio=14, margem=4, fase=fase)
    p.legenda = [f'<rect y="{CHAO}" width="{W}" height="2" fill="{LINHA}" fill-opacity=".6"/>',
                 texto(titulo, 24, CHAO + 41, 24, 680, 110), texto(frase, 24, CHAO + 69, 16.1, 450, 100, CLARO),
                 texto(pilha, 24, CHAO + 97, 15.2, 450, 100, SUAVE)]
    return p

# ---------------------------------------------------------------- LeadBack
def leadback():
    T = 9.0
    p = base_cartao(T, "LeadBack CRM", "Conversas que merecem uma segunda chance.", "Next.js, TypeScript, Java, PostgreSQL",
                    "LeadBack CRM: conversas que merecem uma segunda chance. Next.js, TypeScript, Java e PostgreSQL.", fase=6.3)
    x, y, w, h = 84, 24, 242, CHAO - 24
    bx, by, bw, bh = x + 96, y + 72, 132, 28          # resposta do vendedor
    ox, oy = bx + bw - 22, by + bh / 2                # onde a bola pousa
    t_cai, t_sai = None, 7.75
    b = Bola(p, R, -20, 62, t=0); b.espera(2.35)
    t_cai = b.salta(ox, oy, 44, contato=.05, afunda=2)
    b.espera(t_sai - b.t); b.salta(W + 26, 70, 46, contato=0); b.espera(T - b.t)
    tr = t_cai + .02
    ced, oc = amassa(p, t_cai, CHAO, x + w / 2, .8)
    s = [f'<g class="{ced}" style="{oc}">', f'<path d="M{x} {CHAO}V{y + 12}a12 12 0 0 1 12-12h{w - 24}a12 12 0 0 1 12 12V{CHAO}z" fill="{SUPER}"/>',
         f'<path d="M{x} {y + 30}V{y + 12}a12 12 0 0 1 12-12h{w - 24}a12 12 0 0 1 12 12v18z" fill="{SUPER2}"/>',
         f'<circle cx="{x + 20}" cy="{y + 15}" r="7.5" fill="{SUAVE}"/>', linha(x + 36, y + 11.5, 62, 7, CLARO, 2)]
    # relógio: o tempo sem resposta
    rx, ry = x + w - 20, y + 15
    g = p.anima([(0, "transform:rotate(0deg)", None), (.5, "transform:rotate(0deg)", VAIVEM), (2.6, "transform:rotate(1080deg)", None), (T, "transform:rotate(1080deg)", None)])
    s += [f'<circle cx="{rx}" cy="{ry}" r="8" fill="none" stroke="{SUAVE}" stroke-width="2.4"/>',
          f'<g class="{g}" style="transform-origin:{rx}px {ry}px"><path d="M{rx} {ry}v-5" stroke="{SUAVE}" stroke-width="2.2" stroke-linecap="round"/></g>']
    # mensagem do cliente, que esfria e depois volta
    m = p.anima([(0, "opacity:1", None), (.5, "opacity:1", VAIVEM), (2.4, "opacity:.32", None), (t_cai, "opacity:.32", SAI), (t_cai + .5, "opacity:1", None)])
    s.append(f'<g class="{m}">{linha(x + 14, y + 40, 120, 26, SUPER2, 9)}{linha(x + 25, y + 47.5, 82, 4.6, CLARO, 2)}{linha(x + 25, y + 55, 54, 4.6, SUAVE, 2)}</g>')
    # a bola vira a mensagem de retorno
    s.append(vira(p, bx, by, bw, bh, 10, tr, t_sai, ox, oy))
    tl = p.anima([(0, "opacity:0", None), (tr + .2, "opacity:0", None), (tr + .45, "opacity:1", None), (t_sai - .4, "opacity:1", None), (t_sai - .25, "opacity:0", None)])
    s.append(f'<g class="{tl}">{linha(bx + 14, by + 8, 98, 4.8, FUNDO, 2)}{linha(bx + 14, by + 16, 62, 4.8, FUNDO, 2)}</g>')
    # cliente digitando, depois responde
    t2 = tr + .95; t3 = t2 + 1.15; yy = y + 108
    dots = "".join(f'<circle class="{p.anima([(0, "transform:translateY(0px)", None)] + [z for k in range(3) for z in ((t2 + .12 * i + k * .4, "transform:translateY(0px)", SAI), (t2 + .12 * i + k * .4 + .13, "transform:translateY(-4px)", ENTRA), (t2 + .12 * i + k * .4 + .26, "transform:translateY(0px)", None))])}" cx="{x + 29 + i * 10}" cy="{yy + 14}" r="3" fill="{SUAVE}"/>' for i in range(3))
    s.append(visivel(p, [(t2, t3)], linha(x + 14, yy, 50, 26, SUPER2, 9) + dots, repouso=0, fade=.12))
    s.append(surge(p, t3, t_sai + .15, linha(x + 14, yy, 134, 28, CLARO, 10) + linha(x + 26, yy + 8, 98, 4.8, FUNDO, 2) + linha(x + 26, yy + 16, 70, 4.8, LINHA, 2), x + 20, yy + 14))
    t4 = t3 + .5; cx, cy = x + w - 34, yy + 14
    ck = p.anima([(0, "stroke-dashoffset:22", None), (t4 + .1, "stroke-dashoffset:22", SAI), (t4 + .45, "stroke-dashoffset:0", None)])
    s.append(surge(p, t4, t_sai + .15, f'<circle cx="{cx}" cy="{cy}" r="13" fill="{AMBAR}"/><path class="{ck}" d="M{cx - 5.6} {cy + .4}l4 4.2l7.6-8.6" fill="none" stroke="{FUNDO}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="22"/>', cx, cy))
    s.append("</g>")
    p.add(*s, *p.legenda, visivel(p, [(0, t_cai + .02), (t_sai, T)], b.svg(repouso=(-40, 40)), repouso=0))
    return p

# ---------------------------------------------------------------- REMNANT
def remnant():
    rep, reps = 1.75, 4; T = rep * reps + 1.4
    p = base_cartao(T, "REMNANT", "Disciplina em movimento.", "Kotlin, Jetpack Compose, Room, CameraX",
                    "REMNANT: app Android de treino que conta repetições pela câmera. Kotlin, Jetpack Compose, Room e CameraX.")
    X = 128; aY, kY, hY, sY = CHAO - 8, CHAO - 48, CHAO - 90, CHAO - 136
    pe, ba = (3, -4, 4), (31, -83, 40)
    def ang(i):
        pre = (0, pe[0], pe[1])[i]; prb = (0, ba[0], ba[1])[i]
        em, em2 = pe[i] - pre, ba[i] - prb; q = [(0, f"transform:rotate({n(em)}deg)", None)]
        for r in range(reps):
            t = .5 + r * rep
            q += [(t, f"transform:rotate({n(em)}deg)", "cubic-bezier(.45,0,.4,1)"), (t + .72, f"transform:rotate({n(em2)}deg)", "cubic-bezier(.4,0,.2,1)"), (t + 1.32, f"transform:rotate({n(em)}deg)", None)]
        return p.anima(q), f"transform:rotate({n(em)}deg)"
    (c1, r1), (c2, r2), (c3, r3) = ang(0), ang(1), ang(2)
    m = lambda e, cor=CLARO: f'stroke="{cor}" stroke-width="{e}" stroke-linecap="round" stroke-linejoin="round" fill="none"'
    fig = (f'<path d="M{X - 8} {CHAO - 5}h30" {m(10)}/>'
           f'<g class="{c1}" style="transform-origin:{X}px {aY}px;{r1}"><path d="M{X} {aY}V{kY}" {m(12)}/>'
           f'<g class="{c2}" style="transform-origin:{X}px {kY}px;{r2}"><path d="M{X} {kY}V{hY}" {m(15)}/>'
           f'<g class="{c3}" style="transform-origin:{X}px {hY}px;{r3}">'
           f'<circle cx="{X - 7}" cy="{sY + 1}" r="25" fill="{SUPER}" stroke="{LINHA}" stroke-width="5"/><circle cx="{X - 7}" cy="{sY + 1}" r="15" fill="none" stroke="{SUPER2}" stroke-width="3"/>'
           f'<path d="M{X} {hY}V{sY + 9}" {m(18)}/><circle cx="{X + 7}" cy="{sY - 17}" r="13" fill="{CLARO}"/>'
           f'<path d="M{X + 1} {sY + 10}L{X - 15} {sY + 27}L{X - 7} {sY + 1}" {m(7.5, SUAVE)}/><circle cx="{X - 7}" cy="{sY + 1}" r="5.5" fill="{LINHA}"/>'
           f'</g><circle cx="{X}" cy="{hY}" r="{R}" fill="{AMBAR}"/></g><circle cx="{X}" cy="{kY}" r="4.6" fill="{FUNDO}"/></g>')
    # visor da câmera
    vx, vy, vw, vh, q = 50, 16, 156, CHAO - 28, 16
    cant = f'M{vx} {vy + q}V{vy}h{q}M{vx + vw - q} {vy}h{q}v{q}M{vx + vw} {vy + vh - q}v{q}h{-q}M{vx + q} {vy + vh}h{-q}v{-q}'
    p.add(f'<path d="{cant}" fill="none" stroke="{LINHA}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>', fig)
    # contador
    cx = 300
    for i in range(reps + 1):
        a = 0 if i == 0 else .5 + (i - 1) * rep + 1.2
        z = T if i == reps else .5 + i * rep + 1.2
        d = texto(str(i), cx, 104, 84, 760, 118, CLARO, "m")
        if i: 
            k = p.anima([(0, "transform:scale(1)", None), (a, "transform:scale(1.22)", SAI), (a + .3, "transform:scale(1)", None)]); d = f'<g class="{k}" style="transform-origin:{cx}px 76px">{d}</g>'
        if i == reps: k = p.anima([(0, "opacity:0", None), (a, "opacity:0", None), (a + .01, "opacity:1", None), (T - .42, "opacity:1", VAIVEM), (T - .14, "opacity:0", None)])
        elif i == 0: k = p.anima([(0, "opacity:0", SAI), (.24, "opacity:1", None), (z, "opacity:1", None), (z + .01, "opacity:0", None)])
        else: k = p.anima([(0, "opacity:0", None), (a, "opacity:0", None), (a + .01, "opacity:1", None), (z, "opacity:1", None), (z + .01, "opacity:0", None)])
        p.add(f'<g class="{k}" style="opacity:{1 if i == reps else 0}">{d}</g>')
    p.add(texto("repetições", cx, 130, 15.5, 450, 100, SUAVE, "m"))
    for i in range(reps):
        a = .5 + i * rep + 1.2; w = 26; x0 = cx - (reps * w + (reps - 1) * 7) / 2 + i * (w + 7)
        k = p.anima([(0, f"fill:{SUPER2}", None), (a, f"fill:{SUPER2}", None), (a + .05, f"fill:{AMBAR}", None), (a + .5, f"fill:{AMBAR}", VAIVEM), (a + 1.1, f"fill:{CLARO}", None), (T - .35, f"fill:{CLARO}", VAIVEM), (T - .05, f"fill:{SUPER2}", None)])
        p.add(f'<rect class="{k}" x="{n(x0)}" y="146" width="{w}" height="8" rx="4" fill="{CLARO}"/>')
    p.add(*p.legenda)
    return p

# ---------------------------------------------------------------- Luma Studio
def luma():
    T = 8.0
    p = base_cartao(T, "Luma Studio", "Um espaço para experimentar a imagem.", "Kotlin, Jetpack Compose, OpenGL ES",
                    "Luma Studio: editor de fotos para Android. Kotlin, Jetpack Compose e OpenGL ES.")
    x, y, w, h = 62, 22, 286, CHAO - 22
    p.defs.append(f'<clipPath id="f"><path d="M{x} {CHAO}V{y + 12}a12 12 0 0 1 12-12h{w - 24}a12 12 0 0 1 12 12V{CHAO}z"/></clipPath>'
                  f'<clipPath id="m"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath>'
                  f'<linearGradient id="ceu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5FB0BA"/><stop offset=".62" stop-color="#F6E3B4"/></linearGradient>')
    def cena(viva):
        ceu, sol, m1, m2, m3, ag, br = (("url(#ceu)", AMBAR, "#4E98A4", "#23687A", "#0F4350", "#2C7C8B", "#FFE3A0") if viva
                                        else ("#3A6470", "#5C828C", "#315864", "#294D59", "#20424D", "#2C525E", "#4A727D"))
        s = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{ceu}"/>', f'<circle cx="{x + 178}" cy="{y + 74}" r="27" fill="{sol}"/>',
             f'<path d="M{x} {y + 104}L{x + 46} {y + 62}L{x + 84} {y + 92}L{x + 138} {y + 48}L{x + 196} {y + 98}L{x + 236} {y + 70}L{x + w} {y + 102}V{CHAO}H{x}z" fill="{m1}"/>',
             f'<path d="M{x} {y + 122}L{x + 62} {y + 88}L{x + 116} {y + 118}L{x + 168} {y + 96}L{x + 222} {y + 122}L{x + w} {y + 94}V{CHAO}H{x}z" fill="{m2}"/>',
             f'<rect x="{x}" y="{y + 122}" width="{w}" height="{h - 122}" fill="{ag}"/>',
             "".join(f'<rect x="{n(x + 178 - l / 2)}" y="{y + 126 + i * 8}" width="{l}" height="3.4" rx="1.7" fill="{br}"/>' for i, l in enumerate((58, 42, 50, 26))),
             f'<path d="M{x} {CHAO}V{y + 128}C{x + 40} {y + 122} {x + 66} {y + 136} {x + 96} {CHAO}z" fill="{m3}"/>'
             + "".join(f'<path d="M{x + a} {y + b}l-9 24h18z" fill="{m3}"/>' for a, b in ((16, 104), (34, 108), (54, 114)))]
        return "".join(s)
    K = [(0, .2), (.5, .2), (2.9, .86), (3.7, .86), (5.0, .44), (5.7, .44), (7.4, .2)]
    c1 = p.anima([(t, f"transform:translateX({n((v - 1) * w)}px)", VAIVEM) for t, v in K]); c2 = p.anima([(t, f"transform:translateX({n((1 - v) * w)}px)", VAIVEM) for t, v in K])
    c3 = p.anima([(t, f"transform:translateX({n(v * w)}px)", VAIVEM) for t, v in K]); r0 = .62
    p.add(f'<g clip-path="url(#f)">{cena(False)}<g class="{c1}" style="transform:translateX({n((r0 - 1) * w)}px)"><g clip-path="url(#m)"><g class="{c2}" style="transform:translateX({n((1 - r0) * w)}px)">{cena(True)}</g></g></g></g>')
    yy = y + h * .5
    p.add(f'<g class="{c3}" style="transform:translateX({n(r0 * w)}px)"><path d="M{x} {y}V{CHAO}" stroke="{CLARO}" stroke-width="3"/><circle cx="{x}" cy="{n(yy)}" r="15" fill="{AMBAR}"/>'
          f'<path d="M{x - 3.6} {n(yy - 5)}l-5 5l5 5M{x + 3.6} {n(yy - 5)}l5 5l-5 5" fill="none" stroke="{FUNDO}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></g>')
    p.add(*p.legenda)
    return p

# ---------------------------------------------------------------- Barbearia
def barbearia():
    T = 8.4
    p = base_cartao(T, "Agenda Barbearia", "O atendimento que agenda sozinho.", "n8n, JavaScript, Node.js",
                    "Agenda Barbearia: bot que agenda sem sobrepor horários. n8n, JavaScript e Node.js.")
    x, y, w = 48, 20, 314; h = CHAO - y; cw, ch, g = 50, 34, 8; x0 = x + 16; y0 = y + 36
    cel = lambda c, l: (x0 + c * (cw + g), y0 + l * (ch + g))
    p.add(f'<path d="M{x} {CHAO}V{y + 12}a12 12 0 0 1 12-12h{w - 24}a12 12 0 0 1 12 12V{CHAO}z" fill="{SUPER}"/>')
    for i, d in enumerate(("seg", "ter", "qua", "qui", "sex")): p.add(texto(d, cel(i, 0)[0] + cw / 2, y + 25, 15, 520, 100, SUAVE, "m"))
    ocup = {(0, 0), (1, 0), (1, 1), (2, 1), (4, 0), (0, 2), (4, 2)}; alvo = (3, 1)
    b = Bola(p, R, -20, 70); b.espera(.35)
    t1 = b.salta(cel(1, 0)[0] + cw / 2, cel(1, 0)[1] + ch / 2, 46, contato=.1, afunda=3)
    t2 = b.salta(cel(2, 1)[0] + cw / 2, cel(2, 1)[1] + ch / 2, 40, contato=.1, afunda=3)
    ax, ay = cel(*alvo); t3 = b.salta(ax + cw / 2, ay + ch / 2, 46, contato=.05, afunda=2)
    ts = 7.0; b.espera(ts - b.t); b.salta(W + 26, 60, 40, contato=0); b.espera(T - b.t)
    neg = {(1, 0): t1, (2, 1): t2}
    for c in range(5):
        for l in range(3):
            cx, cy = cel(c, l)
            if (c, l) in ocup:
                corpo = linha(cx, cy, cw, ch, SUPER2, 7) + linha(cx + 9, cy + 10, 32, 5, SUAVE, 2) + linha(cx + 9, cy + 19, 20, 5, LINHA, 2)
                if (c, l) in neg:
                    t = neg[(c, l)]; z = lambda v: f"transform:translateX({v}px)"
                    k = p.anima([(0, z(0), None), (t, z(0), SAI), (t + .05, z(-5), VAIVEM), (t + .13, z(4.5), VAIVEM), (t + .21, z(-3), VAIVEM), (t + .29, z(1.6), VAIVEM), (t + .37, z(0), None)])
                    k2 = p.anima([(0, "opacity:0", None), (t, "opacity:0", None), (t + .04, "opacity:1", None), (t + .3, "opacity:1", VAIVEM), (t + .7, "opacity:0", None)])
                    corpo = f'<g class="{k}">{corpo}<rect class="{k2}" style="opacity:0" x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="7" fill="none" stroke="{AMBAR}" stroke-width="2.6"/></g>'
                p.add(corpo)
            else: p.add(f'<rect x="{cx + 1}" y="{cy + 1}" width="{cw - 2}" height="{ch - 2}" rx="6" fill="none" stroke="{LINHA}" stroke-opacity=".55" stroke-width="1.8"/>')
    p.add(vira(p, ax, ay, cw, ch, 7, t3 + .02, ts, ax + cw / 2, ay + ch / 2, corfim=CLARO, tcor=t3 + 1.7))
    ck = p.anima([(0, "stroke-dashoffset:30;opacity:0", None), (t3 + .38, "stroke-dashoffset:30;opacity:1", SAI), (t3 + .75, "stroke-dashoffset:0;opacity:1", None), (t3 + 1.7, "stroke-dashoffset:0;opacity:1", None), (t3 + 1.95, "stroke-dashoffset:0;opacity:0", None)])
    p.add(f'<path class="{ck}" style="opacity:0" d="M{ax + 17} {ay + 17.5}l6 6l11-12" fill="none" stroke="{FUNDO}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="30"/>')
    tl = p.anima([(0, "opacity:0", None), (t3 + 1.95, "opacity:0", None), (t3 + 2.3, "opacity:1", None), (ts - .55, "opacity:1", None), (ts - .4, "opacity:0", None)])
    p.add(f'<g class="{tl}">{linha(ax + 9, ay + 10, 32, 5, FUNDO, 2)}{linha(ax + 9, ay + 19, 22, 5, LINHA, 2)}</g>')
    p.add(*p.legenda, visivel(p, [(0, t3 + .02), (ts, T)], b.svg(repouso=(-40, 40)), repouso=0))
    return p

# ---------------------------------------------------------------- Cotações
def cotacoes():
    T = 8.0
    p = base_cartao(T, "Monitor de Cotações", "O mercado mexe, o aviso chega.", "n8n, JavaScript, Telegram Bot API",
                    "Monitor de Cotações: acompanha preços e avisa no Telegram. n8n, JavaScript e Telegram Bot API.", fase=5.4)
    ys = [150, 138, 146, 122, 131, 108, 119, 96, 105, 78, 52, 60, 44]; x0, x1 = 34, 372; m = len(ys)
    P = [(x0 + (x1 - x0) * i / (m - 1), v) for i, v in enumerate(ys)]; alvo = 70
    for yy in (40, 100, 130, 160): p.add(f'<path d="M24 {yy}H{W - 24}" stroke="{SUPER2}" stroke-width="1.6"/>')
    t0, t1 = .8, 5.0; tt = [t0 + (t1 - t0) * i / (m - 1) for i in range(m)]
    ac = [0]
    for a, b in zip(P, P[1:]): ac.append(ac[-1] + math.dist(a, b))
    L = ac[-1]; i = next(k for k in range(1, m) if P[k][1] < alvo); f = (P[i - 1][1] - alvo) / (P[i - 1][1] - P[i][1]); tc = tt[i - 1] + f * (tt[i] - tt[i - 1])
    al = p.anima([(0, f"stroke:{LINHA}", None), (tc, f"stroke:{LINHA}", None), (tc + .06, f"stroke:{AMBAR}", None), (6.7, f"stroke:{AMBAR}", VAIVEM), (7.2, f"stroke:{LINHA}", None)])
    p.add(f'<path class="{al}" d="M24 {alvo}H{W - 24}" stroke="{LINHA}" stroke-width="2.4" stroke-dasharray="7 7"/>')
    d = "M" + "L".join(f"{n(a)} {n(b)}" for a, b in P)
    k = p.anima([(0, f"stroke-dashoffset:{n(L)};opacity:0", None), (t0 - .01, f"stroke-dashoffset:{n(L)};opacity:0", None)] + [(t, f"stroke-dashoffset:{n(L - a)};opacity:1", None) for t, a in zip(tt, ac)] + [(6.75, "stroke-dashoffset:0;opacity:1", VAIVEM), (7.25, "stroke-dashoffset:0;opacity:0", None), (T - .02, "stroke-dashoffset:0;opacity:0", None), (T - .01, f"stroke-dashoffset:{n(L)};opacity:0", None)])
    p.add(f'<path class="{k}" d="{d}" fill="none" stroke="{CLARO}" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="{n(L)}"/>')
    # bola: entra num salto, percorre a linha, sai num salto
    b = Bola(p, R, -24, 118); ts, ya = None, None
    dt = 1.0; b.kx = [(0, -24)]; b.ky = [(0, 110, None)]; b.ke = [(0, 1, 1)]; b.t = .12; b.kx.append((.12, -24)); b.ky.append((.12, 110, None)); b.y = 110
    b.g = 2 * (150 - 88) / .5 ** 2 * 1.0
    b.salta(P[0][0], P[0][1], 22, contato=0)
    b.kx[-1] = (t0, P[0][0]); b.ky[-1] = (t0, P[0][1], None); b.ke = [(0, 1, 1)]
    b.t = t0
    for t, (a, c) in list(zip(tt, P))[1:]: b.kx.append((t, a)); b.ky.append((t, c, None))
    b.t, b.x, b.y = t1, *P[-1]; b.espera(6.6 - t1); b.g = G; b.salta(W + 26, 60, 26, contato=0); b.espera(T - b.t)
    # ondas do aviso
    ax, ay = P[i - 1][0] + f * (P[i][0] - P[i - 1][0]), alvo
    for q in range(2):
        k = p.anima([(0, "transform:scale(.3);opacity:0", None), (tc + q * .22, "transform:scale(.3);opacity:0", None), (tc + q * .22 + .02, "transform:scale(.3);opacity:.9", SAI), (tc + q * .22 + .9, "transform:scale(1);opacity:0", None)])
        p.add(f'<circle class="{k}" style="transform-origin:{n(ax)}px {ay}px;opacity:0" cx="{n(ax)}" cy="{ay}" r="40" fill="none" stroke="{AMBAR}" stroke-width="3"/>')
    # aviso
    bx, by = 104, 20
    sino = f'<g transform="translate({bx + 23} {by + 22})"><path d="M-8 5.4c2-2 2.2-4 2.2-7.4a5.8 5.8 0 0 1 11.6 0c0 3.400 .2 5.400 2.200 7.400z" fill="{FUNDO}"/><path d="M-2.700 7.600a2.900 2.900 0 0 0 5.400 0z" fill="{FUNDO}"/></g>'
    p.add(surge(p, tc + .12, 7.1, f'<path d="M{bx + 12} {by}h{118}a12 12 0 0 1 12 12v20a12 12 0 0 1-12 12h-10l-9 9v-9h-99a12 12 0 0 1-12-12v-20a12 12 0 0 1 12-12z" fill="{CLARO}"/><circle cx="{bx + 23}" cy="{by + 22}" r="14" fill="{AMBAR}"/>'
                + sino + linha(bx + 46, by + 13, 78, 6, FUNDO, 2) + linha(bx + 46, by + 25, 52, 6, LINHA, 2), bx + 116, by + 50))
    p.add(*p.legenda, b.svg(repouso=P[-1]))
    return p

# ---------------------------------------------------------------- InvestLab
def investlab():
    T = 9.4
    p = base_cartao(T, "InvestLab", "Aprender experimentando cenários.", "React, TypeScript",
                    "InvestLab: simulador educacional de investimentos com dinheiro fictício. React e TypeScript.", fase=7.1)
    N = 11; bw, g = 20, 9; x0 = (W - (N * bw + (N - 1) * g)) / 2
    ap = [10 + i * 5 for i in range(N)]; A = [a + (1.16 ** i - 1) * 9.5 for i, a in enumerate(ap)]; B = [a + (1.265 ** i - 1) * 9.6 for i, a in enumerate(ap)]
    passe = 2.5; ta, tb = .35, .35 + passe + .75; vx = (W + 50) / passe; queda = 8.35
    quando = lambda t0, i: t0 + (x0 + i * (bw + g) + bw / 2 + 25) / vx
    for i in range(N):
        x = x0 + i * (bw + g); a, b = quando(ta, i), quando(tb, i); hb = B[i]; f = A[i] / hb; fd = queda + i * .03
        k = p.anima([(0, "transform:scaleY(0)", None), (a, "transform:scaleY(0)", "cubic-bezier(.3,1.5,.5,1)"), (a + .42, f"transform:scaleY({n(f, 4)})", None),
                     (b, f"transform:scaleY({n(f, 4)})", "cubic-bezier(.3,1.35,.5,1)"), (b + .5, "transform:scaleY(1)", None), (fd, "transform:scaleY(1)", ENTRA), (fd + .32, "transform:scaleY(0)", None)])
        p.add(f'<rect class="{k}" style="transform-origin:0 {CHAO}px" x="{n(x)}" y="{n(CHAO - hb)}" width="{bw}" height="{n(hb)}" fill="{CLARO}"/>')
        k = p.anima([(0, "transform:scaleY(0)", None), (a, "transform:scaleY(0)", "cubic-bezier(.3,1.5,.5,1)"), (a + .42, "transform:scaleY(1)", None), (fd, "transform:scaleY(1)", ENTRA), (fd + .32, "transform:scaleY(0)", None)])
        p.add(f'<rect class="{k}" style="transform-origin:0 {CHAO}px" x="{n(x)}" y="{n(CHAO - ap[i])}" width="{bw}" height="{n(ap[i])}" fill="{LINHA}"/>')
    # curva do primeiro cenário: fica como memória enquanto o segundo cresce
    P = [(x0 + i * (bw + g) + bw / 2, CHAO - A[i]) for i in range(N)]; P = [(P[0][0] - bw, P[0][1] + 4)] + P + [(P[-1][0] + bw, P[-1][1] - 9)]
    d = f"M{n(P[0][0])} {n(P[0][1])}"; ac = [0]
    for k in range(len(P) - 1):
        a, b, c0, e = P[max(k - 1, 0)], P[k], P[k + 1], P[min(k + 2, len(P) - 1)]
        d += f"C{n(b[0] + (c0[0] - a[0]) / 6)} {n(b[1] + (c0[1] - a[1]) / 6)} {n(c0[0] - (e[0] - b[0]) / 6)} {n(c0[1] - (e[1] - b[1]) / 6)} {n(c0[0])} {n(c0[1])}"; ac.append(ac[-1] + math.dist(b, c0) * 1.002)
    L = ac[-1] + 2; tq = [tb + (pt[0] + 25) / vx for pt in P]
    k = p.anima([(0, f"stroke-dashoffset:{n(L)};opacity:0", None), (tq[0] - .01, f"stroke-dashoffset:{n(L)};opacity:0", None)] + [(t, f"stroke-dashoffset:{n(L - a)};opacity:1", None) for t, a in zip(tq, ac)]
                + [(queda - .1, "stroke-dashoffset:0;opacity:1", VAIVEM), (queda + .2, "stroke-dashoffset:0;opacity:0", None)])
    p.add(f'<path class="{k}" d="{d}" fill="none" stroke="{AMBAR}" stroke-width="3.4" stroke-linecap="round" stroke-dasharray="{n(L)}"/>')
    q = [(0, -25), (ta, -25), (ta + passe, W + 25), (ta + passe + .001, -25), (tb, -25), (tb + passe, W + 25), (tb + passe + .001, -25)]
    c = p.anima([(t, f"transform:translateX({n(v)}px)", None) for t, v in q])
    p.add(f'<g class="{c}" style="transform:translateX(-40px)"><circle cy="{CHAO - R}" r="{R}" fill="{AMBAR}" stroke="{FUNDO}" stroke-width="3" paint-order="stroke"/></g>')
    p.add(*p.legenda)
    return p

TODOS = dict(leadback=leadback, remnant=remnant, luma=luma, barbearia=barbearia, cotacoes=cotacoes, investlab=investlab)
if __name__ == "__main__":
    out = os.path.join(AQUI, "..", "assets")
    for nome, f in TODOS.items():
        p = f(); print(nome, p.salvar(os.path.join(out, f"projeto-{nome}.svg")), n(p.T))
