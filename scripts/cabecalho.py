"""Cabeçalho: a bola é o pingo do j. Sai, passa por web, mobile e automação, e volta."""
from base import *

def letras(x, chao, xh):
    """Palavra 'jota' no mesmo traço da marca j do portfólio. Devolve geometria e topos."""
    k = xh / 56.4; e = 12.4 * k; rj = 16 * k; ro = (xh - e) / 2
    sty = f'fill="none" stroke="{CLARO}" stroke-width="{n(e)}" stroke-linecap="round" stroke-linejoin="round"'
    L = {}
    # j
    jx = x + e / 2; cy = chao - 22.2 * k
    L["j"] = dict(d=f"M{n(jx + 2 * rj)} {n(cy - 28 * k)}V{n(cy)}a{n(rj)} {n(rj)} 0 0 1 {n(-2 * rj)} 0", cx=jx + rj,
                  bx=jx + 2 * rj, by=chao - xh - 4.3 * k - 8.4 * k)
    x1 = jx + 2 * rj + e / 2 + 8.2 * k
    # o
    ox = x1 + e / 2 + ro
    L["o"] = dict(d=f"M{n(ox - ro)} {n(chao - xh / 2)}a{n(ro)} {n(ro)} 0 1 1 {n(2 * ro)} 0a{n(ro)} {n(ro)} 0 1 1 {n(-2 * ro)} 0", cx=ox, bx=ox, topo=chao - xh)
    x2 = ox + ro + e / 2 + 6.4 * k
    # t
    tx = x2 + e / 2 + 7.2 * k; rt = 12.5 * k; ta = chao - xh - 15 * k
    L["t"] = dict(d=f"M{n(tx)} {n(ta + e / 2)}V{n(chao - e / 2 - rt)}a{n(rt)} {n(rt)} 0 0 0 {n(rt)} {n(rt)}h{n(3.6 * k)}"
                    f"M{n(tx - 7.2 * k)} {n(chao - xh + e / 2)}H{n(tx + rt + 2.6 * k)}", cx=tx + 4 * k, bx=tx, topo=ta)
    x3 = tx + rt + 3.6 * k + e / 2 + 5.6 * k
    # a
    ax = x3 + e / 2 + ro
    L["a"] = dict(d=f"M{n(ax + ro)} {n(chao - xh / 2)}a{n(ro)} {n(ro)} 0 1 0 {n(-2 * ro)} 0a{n(ro)} {n(ro)} 0 1 0 {n(2 * ro)} 0"
                    f"M{n(ax + ro)} {n(chao - xh + e / 2)}V{n(chao - e / 2)}", cx=ax, bx=ax, topo=chao - xh)
    return L, sty, 8.4 * k, ax + ro + e / 2

def amassa(p, t, chao, cx, forca=1.0):
    """Quadros de um corpo que cede ao toque e volta com mola."""
    f = forca
    o = f"transform-origin:{n(cx)}px {n(chao)}px"
    s = lambda a, b: f"transform:scale({n(a, 4)},{n(b, 4)})"
    q = [(0, s(1, 1), None), (t, s(1, 1), SAI), (t + .06, s(1 + .018 * f, 1 - .05 * f), VAIVEM), (t + .2, s(1 - .008 * f, 1 + .022 * f), VAIVEM),
         (t + .34, s(1 + .004 * f, 1 - .010 * f), VAIVEM), (t + .48, s(1, 1), None)]
    return p.anima(q), o

def nasce(p, t, volta=.32, dur=.42, modo="y", some=.22, orig=None):
    """Bloco que se recolhe um instante antes do toque e se ergue depois dele."""
    vazio = {"y": "transform:scaleY(0)", "x": "transform:scaleX(0)", "s": "transform:scale(0)", "o": "opacity:0"}[modo]
    cheio = {"y": "transform:scaleY(1)", "x": "transform:scaleX(1)", "s": "transform:scale(1)", "o": "opacity:1"}[modo]
    return p.anima([(0, cheio, None), (t - some, cheio, ENTRA), (t, vazio, None), (t + volta, vazio, SAI), (t + volta + dur, cheio, None)])

def bloco(p, x, y, w, h, cor, r, t, atraso, modo="y", canto="b"):
    c = nasce(p, t, volta=atraso, modo=modo)
    o = {"b": f"{n(x)}px {n(y + h)}px", "t": f"{n(x)}px {n(y)}px", "c": f"{n(x + w / 2)}px {n(y + h / 2)}px"}[canto]
    return f'<rect class="{c}" style="transform-origin:{o}" x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" rx="{r}" fill="{cor}"/>'

def acende(p, t, de, ate=AMBAR, dura=1.5):
    return p.anima([(0, f"fill:{de}", None), (t, f"fill:{de}", None), (t + .06, f"fill:{ate}", None), (t + dura * .55, f"fill:{ate}", VAIVEM), (t + dura, f"fill:{de}", None)])

def navegador(p, x, chao, w, h, t):
    y = chao - h; u = w / 190
    c, o = amassa(p, t, chao, x + w / 2)
    s = [f'<g class="{c}" style="{o}"><rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" rx="{n(11 * u)}" fill="{SUPER}"/>',
         f'<path d="M{n(x)} {n(y + 22 * u)}v{n(-11 * u)}a{n(11 * u)} {n(11 * u)} 0 0 1 {n(11 * u)} {n(-11 * u)}h{n(w - 22 * u)}a{n(11 * u)} {n(11 * u)} 0 0 1 {n(11 * u)} {n(11 * u)}v{n(11 * u)}z" fill="{SUPER2}"/>']
    for i in range(3): s.append(f'<circle cx="{n(x + (13 + i * 10) * u)}" cy="{n(y + 11 * u)}" r="{n(2.9 * u)}" fill="{LINHA}"/>')
    s.append(f'<rect x="{n(x + 48 * u)}" y="{n(y + 6.5 * u)}" width="{n(94 * u)}" height="{n(9 * u)}" rx="{n(4.5 * u)}" fill="{SUPER}"/>')
    X = lambda v: x + v * u; Y = lambda v: y + v * u
    s.append(bloco(p, X(14), Y(35), 66 * u, 8.5 * u, CLARO, 2, t, .10, "x", "t"))
    s.append(bloco(p, X(14), Y(48), 48 * u, 8.5 * u, CLARO, 2, t, .16, "x", "t"))
    k = nasce(p, t, volta=.26, modo="x"); a = acende(p, t + .3, LINHA)
    s.append(f'<g class="{k}" style="transform-origin:{n(X(14))}px 0"><rect class="{a}" x="{n(X(14))}" y="{n(Y(64))}" width="{n(34 * u)}" height="{n(12 * u)}" rx="{n(6 * u)}" fill="{LINHA}"/></g>')
    s.append(bloco(p, X(98), Y(34), 78 * u, 43 * u, LINHA, 4, t, .20, "y", "b"))
    for i in range(3): s.append(bloco(p, X(14 + i * 56), Y(88), 50 * u, h - 100 * u, SUPER2, 4, t, .34 + i * .08, "y", "b"))
    return "".join(s) + "</g>"

def telefone(p, x, chao, w, h, t):
    y = chao - h; u = w / 80
    c, o = amassa(p, t, chao, x + w / 2)
    X = lambda v: x + v * u; Y = lambda v: y + v * u
    s = [f'<g class="{c}" style="{o}"><rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" rx="{n(14 * u)}" fill="{SUPER2}"/>',
         f'<rect x="{n(X(4.5))}" y="{n(Y(4.5))}" width="{n(71 * u)}" height="{n(h - 9 * u)}" rx="{n(10 * u)}" fill="{SUPER}"/>',
         f'<rect x="{n(X(29))}" y="{n(Y(10))}" width="{n(22 * u)}" height="{n(5 * u)}" rx="{n(2.5 * u)}" fill="{SUPER2}"/>']
    r = 17 * u; C = 2 * math.pi * r
    s.append(f'<circle cx="{n(X(40))}" cy="{n(Y(47))}" r="{n(r)}" fill="none" stroke="{SUPER2}" stroke-width="{n(6.5 * u)}"/>')
    anel = p.anima([(0, f"stroke-dashoffset:{n(C * .22)};stroke:{CLARO}", None), (t - .2, f"stroke-dashoffset:{n(C * .22)};stroke:{CLARO}", ENTRA),
                    (t, f"stroke-dashoffset:{n(C + 5 * u)};stroke:{AMBAR}", None), (t + .12, f"stroke-dashoffset:{n(C + 5 * u)};stroke:{AMBAR}", SAI),
                    (t + 1.05, f"stroke-dashoffset:{n(C * .22)};stroke:{AMBAR}", VAIVEM), (t + 1.9, f"stroke-dashoffset:{n(C * .22)};stroke:{CLARO}", None)])
    s.append(f'<circle class="{anel}" cx="{n(X(40))}" cy="{n(Y(47))}" r="{n(r)}" fill="none" stroke="{CLARO}" stroke-width="{n(6.5 * u)}" stroke-linecap="round" '
             f'stroke-dasharray="{n(C)} {n(C * 1.5)}" stroke-dashoffset="{n(C * .22)}" transform="rotate(-90 {n(X(40))} {n(Y(47))})"/>')
    for i, l in enumerate((38, 30, 34)):
        yy = 79 + i * 18
        k = nasce(p, t, volta=.22 + i * .1, modo="x")
        s.append(f'<g class="{k}" style="transform-origin:{n(X(12))}px 0"><circle cx="{n(X(17))}" cy="{n(Y(yy))}" r="{n(4.6 * u)}" fill="{LINHA}"/>'
                 f'<rect x="{n(X(27))}" y="{n(Y(yy - 3.2))}" width="{n(l * u)}" height="{n(6.4 * u)}" rx="2" fill="{CLARO if i == 0 else SUAVE}"/></g>')
    s.append(f'<rect x="{n(X(27))}" y="{n(y + h - 13.5 * u)}" width="{n(26 * u)}" height="{n(3.4 * u)}" rx="{n(1.7 * u)}" fill="{LINHA}"/>')
    return "".join(s) + "</g>"

def fluxo(p, x, chao, w, h, t):
    y = chao - h; u = w / 190
    c, o = amassa(p, t, chao, x + w / 2)
    X = lambda v: x + v * u; Y = lambda v: y + v * u
    s = [f'<g class="{c}" style="{o}"><rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" rx="{n(11 * u)}" fill="{SUPER}"/>']
    pts = "".join(f"M{n(X(14 + i * 18))} {n(Y(14 + j * 18))}h0" for i in range(10) for j in range(7) if 14 + j * 18 < h / u - 6)
    s.append(f'<path d="{pts}" stroke="{SUPER2}" stroke-width="{n(2.6 * u)}" stroke-linecap="round"/>')
    N = [(34, 68), (92, 38), (92, 98), (154, 68)]; q = 15
    W = [(0, 1), (0, 2), (1, 3), (2, 3)]
    def curva(a, b, m=12):
        (x0, y0), (x1, y1) = N[a], N[b]; x0 += q; x1 -= q; mx = (x0 + x1) / 2; out = []
        for i in range(m + 1):
            z = i / m; g = 1 - z
            out.append((g ** 3 * x0 + 3 * g * g * z * mx + 3 * g * z * z * mx + z ** 3 * x1, g ** 3 * y0 + 3 * g * g * z * y0 + 3 * g * z * z * y1 + z ** 3 * y1))
        return (x0, y0, mx, x1, y1), out
    for a, b in W:
        (x0, y0, mx, x1, y1), _ = curva(a, b)
        s.append(f'<path d="M{n(X(x0))} {n(Y(y0))}C{n(X(mx))} {n(Y(y0))} {n(X(mx))} {n(Y(y1))} {n(X(x1))} {n(Y(y1))}" fill="none" stroke="{LINHA}" stroke-width="{n(2.6 * u)}"/>')
    d1, dv = .12, .5
    tempos = {0: t + .02, 1: t + d1 + dv, 2: t + d1 + dv + .1, 3: t + 2 * d1 + 2 * dv + .05}
    for (a, b), t0 in zip(W, (t + d1, t + d1 + .1, tempos[1] + d1, tempos[2] + d1 - .02)):
        _, pp = curva(a, b); m = len(pp) - 1
        T0 = lambda px, py, op: f"transform:translate({n(X(px))}px,{n(Y(py))}px);opacity:{op}"
        ks = [(0, T0(*pp[0], 0), None), (t0, T0(*pp[0], 0), None), (t0 + .01, T0(*pp[0], 1), None)]
        ks += [(t0 + .01 + dv * i / m, T0(*pp[i], 1), None) for i in range(1, m + 1)]
        ks += [(t0 + dv + .03, T0(*pp[-1], 0), None)]
        k = p.anima(ks)
        s.append(f'<circle class="{k}" style="opacity:0" r="{n(4.4 * u)}" fill="{AMBAR}"/>')
    ic = {0: "M-3.6-5.6L5.4 0L-3.6 5.6Z", 1: "M-6.4-5h12.8v3.4h-12.8zM-6.4 1.6h8.4v3.4h-8.4z", 2: "M-6.5-5.4h13v8.6h-7l-3.4 3v-3h-2.6z", 3: None}
    for i, (nx, ny) in enumerate(N):
        a = acende(p, tempos[i], SUPER2, dura=1.2 if i < 3 else 1.5)
        icn = acende(p, tempos[i], CLARO, FUNDO, dura=1.2 if i < 3 else 1.5)
        s.append(f'<rect class="{a}" x="{n(X(nx - q))}" y="{n(Y(ny - q))}" width="{n(2 * q * u)}" height="{n(2 * q * u)}" rx="{n(7.5 * u)}" fill="{SUPER2}"/>')
        g = f'<g transform="translate({n(X(nx))} {n(Y(ny))}) scale({n(u, 3)})">'
        if ic[i]: s.append(g + f'<path class="{icn}" d="{ic[i]}" fill="{CLARO}"/></g>')
        else:
            st = p.anima([(0, f"stroke:{CLARO}", None), (tempos[3], f"stroke:{CLARO}", None), (tempos[3] + .06, f"stroke:{FUNDO}", None), (tempos[3] + .82, f"stroke:{FUNDO}", VAIVEM), (tempos[3] + 1.5, f"stroke:{CLARO}", None)])
            s.append(g + f'<path class="{st}" d="M-5.6 .4L-1.6 4.6L6-4.4" fill="none" stroke="{CLARO}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g>')
    return "".join(s) + "</g>"

def pontilhado(b, W, borda=30):
    """Trajetória da bola, desenhada como pontos."""
    d = []
    for (x0, y0, x1, y1, ya, ts, td) in b.arcos:
        tt = ts + td; vx = (x1 - x0) / tt
        xa = x0 + vx * ts
        # duas quadráticas exatas
        d.append(f"M{n(x0)} {n(y0)}Q{n((x0 + xa) / 2 + (xa - x0) * 0)} {n(ya)} {n(xa)} {n(ya)}Q{n((xa + x1) / 2)} {n(ya)} {n(x1)} {n(y1)}")
    return f'<path d="{"".join(d)}" fill="none" stroke="{LINHA}" stroke-opacity=".55" stroke-width="2.6" stroke-linecap="round" stroke-dasharray="0 10"/>'

ROT = "Jota, Johnatan Andrey. Desenvolvedor com IA aplicada, de Colombo, PR. Web com Next.js e React, mobile com Kotlin e React Native, automação com n8n e Python."

def montar(celular, destino):
    if celular: W, H, M, chao1, chao2, xh = 520, 694, 36, 236, 570, 118
    else:       W, H, M, chao1, chao2, xh = 1200, 428, 60, 288, 288, 124
    # 1ª passada só para medir o tempo
    def roteiro(p):
        L, sty, R, fim = letras(M, chao1, xh)
        if celular: ow, ohb, tw, th, gap, gap2 = 150, 118, 72, 140, 24, 52
        else:       ow, ohb, tw, th, gap, gap2 = 190, 136, 80, 156, 44, 52
        xb = M if celular else W - M - (2 * ow + tw + gap + gap2)
        xt = xb + ow + gap; xf = xt + tw + gap2
        b = Bola(p, R, L["j"]["bx"], L["j"]["by"])
        b.espera(1.5)
        # toma impulso: desce até encostar na haste
        t = b.t; enc = 4.3 * xh / 56.4
        b.ky[-1] = (t, b.y, VAIVEM); b.ky.append((t + .16, b.y + enc + 3, VAIVEM)); b.ke += [(t + .16, 1.1, .86)]
        b.kx.append((t + .2, b.x)); b.ky.append((t + .2, b.y + enc, None)); b.ke.append((t + .2, 1, 1)); b.t = t + .2; yj = b.y; b.y += enc
        b.saida = b.t
        T = {}
        T["o"] = b.salta(L["o"]["bx"], L["o"]["topo"] - R, 62)
        T["t"] = b.salta(L["t"]["bx"], L["t"]["topo"] - R, 44)
        T["a"] = b.salta(L["a"]["bx"], L["a"]["topo"] - R, 52)
        if celular:
            # sai pela direita na linha de cima e entra pela esquerda na de baixo
            b.salta(W + 40, L["a"]["topo"] - R - 6, 62, contato=0)
            b.pula_borda(-40, chao2 - ohb - R - 78)
            T["b"] = b.salta(xb + ow * .5, chao2 - ohb - R, 6)
        else:
            T["b"] = b.salta(xb + ow * .5, chao2 - ohb - R, 84)
        T["p"] = b.salta(xt + tw / 2, chao2 - th - R, 66)
        T["f"] = b.salta(xf + 34 * ow / 190, chao2 - ohb - R, 60)
        if celular:
            b.salta(W + 40, chao2 - ohb - R + 10, 84, contato=0)
            b.pula_borda(-40, yj - 40)
            T["j"] = b.salta(L["j"]["bx"], yj + enc, 40, contato=0)
        else:
            # um único salto longo, cortado pela borda do painel
            total = (W + 40 - b.x) + (L["j"]["bx"] + 40)
            y0, y1 = b.y, yj + enc; ya = min(y0, y1) - 104
            ts, td = math.sqrt(2 * (y0 - ya) / b.g), math.sqrt(2 * (y1 - ya) / b.g)
            v = total / (ts + td); tb = (W + 40 - b.x) / v; t0, x0 = b.t, b.x
            b.ky[-1] = (t0, y0, SOBE); b.ky += [(t0 + ts, ya, DESCE), (t0 + ts + td, y1, None)]
            b.kx += [(t0 + tb, W + 40), (t0 + tb + .001, -40), (t0 + ts + td, L["j"]["bx"])]
            b.ke += [(t0 + .04, .975, 1.05), (t0 + .16, 1, 1), (t0 + ts + td - .16, 1, 1), (t0 + ts + td - .02, .97, 1.055), (t0 + ts + td, 1, 1)]
            b.arcos.append((x0, y0, x0 + total, y1, ya, ts, td)); b.arcos.append((x0 - W - 80, y0, x0 + total - W - 80, y1, ya, ts, td))
            b.t = t0 + ts + td; b.x, b.y = L["j"]["bx"], y1; T["j"] = b.t
        # assenta: encosta, sobe além e para no lugar do pingo
        t = b.t; b.ky[-1] = (t, b.y, SAI)
        b.ky += [(t + .05, b.y + 4, VAIVEM), (t + .24, yj - 7, VAIVEM), (t + .42, yj + 2.2, VAIVEM), (t + .58, yj, None)]
        b.ke += [(t + .05, 1.13, .82), (t + .2, 1, 1), (t + .58, 1, 1)]; b.kx.append((t + .58, b.x)); b.t = t + .58; b.y = yj
        b.espera(1.5)
        return L, sty, R, fim, b, T, (xb, xt, xf, ow, ohb, tw, th), yj
    p = Peca(W, H, 10, ROT, raio=18)
    _, _, _, _, b, _, _, _ = roteiro(p); dur = b.t
    p = Peca(W, H, dur, ROT, raio=18)
    L, sty, R, fim, b, T, (xb, xt, xf, ow, ohb, tw, th), yj = roteiro(p)
    # chão
    linhas = [(chao1, 0, W)] if not celular else [(chao1, 0, W), (chao2, 0, W)]
    p.add(pontilhado(b, W))
    # letras
    for q in "jota":
        g = L[q]
        if q == "j":
            o = f"transform-origin:{n(g['cx'])}px {n(chao1)}px"; s = lambda a, c: f"transform:scale({n(a, 4)},{n(c, 4)})"
            ts = b.saida; tj = T["j"]
            c = p.anima([(0, s(1, 1), None), (ts - .1, s(1, 1), SAI), (ts - .02, s(1.02, .95), VAIVEM), (ts + .12, s(.992, 1.022), VAIVEM), (ts + .3, s(1, 1), None),
                         (tj, s(1, 1), SAI), (tj + .06, s(1.02, .945), VAIVEM), (tj + .2, s(.992, 1.022), VAIVEM), (tj + .34, s(1.004, .99), VAIVEM), (tj + .48, s(1, 1), None)])
        else: c, o = amassa(p, T[q], chao1, g["cx"])
        p.add(f'<g class="{c}" style="{o}"><path d="{g["d"]}" {sty}/></g>')
    for yy, x0, x1 in linhas: p.add(f'<rect x="{x0}" y="{n(yy)}" width="{x1 - x0}" height="2" fill="{LINHA}" fill-opacity=".6"/>')
    p.add(navegador(p, xb, chao2, ow, ohb, T["b"]), telefone(p, xt, chao2, tw, th, T["p"]), fluxo(p, xf, chao2, ow, ohb, T["f"]))
    p.add(b.svg(repouso=(L["j"]["bx"], yj)))
    # legendas
    if celular:
        p.add(texto("Johnatan Andrey", M, chao1 + 48, 31, 680, 112), texto("Desenvolvedor com IA aplicada, de Colombo, PR", M, chao1 + 79, 19.4, 450, 100, SUAVE))
        t1, t2, d = 21, 18.5, (35, 61, 85)
    else:
        p.add(texto("Johnatan Andrey", M, chao1 + 54, 34, 680, 112), texto("Desenvolvedor com IA aplicada, de Colombo, PR", M, chao1 + 88, 20, 450, 100, SUAVE))
        t1, t2, d = 21, 18.5, (44, 71, 96)
    for xx, a in ((xb, ("Web", "Next.js", "React")), (xt, ("Mobile", "Kotlin", "React Native")), (xf, ("Automação", "n8n", "Python"))):
        for i, s in enumerate(a):
            p.add(texto(s, xx, chao2 + d[i], t1 if i == 0 else t2, 620 if i == 0 else 450, 104 if i == 0 else 100, CLARO if i == 0 else SUAVE))
    return p.salvar(destino), dur

if __name__ == "__main__":
    import sys
    out = os.path.join(AQUI, "..", "assets")
    print("computador", montar(False, os.path.join(out, "cabecalho.svg")))
    print("celular", montar(True, os.path.join(out, "cabecalho-celular.svg")))
