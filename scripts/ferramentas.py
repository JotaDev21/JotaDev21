"""Painel de ferramentas: a bola desce um trilho e acende cada área por onde passa."""
from base import *

COLS = [("Web", ("TypeScript", "Next.js", "React", "NestJS", "Tailwind CSS")),
        ("Mobile", ("Kotlin", "Jetpack Compose", "React Native", "Expo", "CameraX")),
        ("Automação e IA", ("n8n", "Python", "WhatsApp Cloud API", "Bots de Telegram", "OpenAI, Claude, Gemini")),
        ("Dados e servidor", ("PostgreSQL", "Supabase", "Java", "Spring Boot", "SQLite"))]
ROT = "Ferramentas. " + " ".join(f"{t}: {', '.join(i)}." for t, i in COLS)

def trilho(x0, passo, y, A, W):
    """Onda com um vale no começo de cada coluna."""
    f = lambda x: y + A * math.cos(2 * math.pi * (x - x0) / passo)
    df = lambda x: -A * 2 * math.pi / passo * math.sin(2 * math.pi * (x - x0) / passo)
    return f, df

def montar(celular, destino):
    if celular: W, M, passo, linhas = 520, 36, 236, [(0, 1), (2, 3)]
    else:       W, M, passo, linhas = 1000, 48, 232, [(0, 1, 2, 3)]
    A, R, yt, bloco = 11, 11, 58, 270
    H = bloco * len(linhas) + 22
    vmin, gx = 88.0, 640.0
    # percurso: energia conservada, corre no vale e hesita na crista
    q, chegada, t = [], {}, .35
    for li, cols in enumerate(linhas):
        f, df = trilho(M + 34, passo, yt + li * bloco, A, W); x = -24.0
        topo = yt + li * bloco - A; dx = 2.0; k = 0
        while x < W + 24:
            y, d = f(x), df(x); m = math.hypot(1, d)
            if k % 9 == 0 or x + dx >= W + 24: q.append((t, x + d / m * R, y - R / m))
            v = math.sqrt(vmin ** 2 + 2 * gx * (y - topo)); t += m * dx / v; x += dx; k += 1
            for c in range(len(cols)):
                if cols[c] not in chegada and x >= M + 34 + c * passo - 6: chegada[cols[c]] = t
        if li + 1 < len(linhas): q.append((t, W + 24, y - R)); t += .12; q.append((t - .001, W + 24, y - R)); q.append((t, -24, yt + bloco * (li + 1)))
    T = t + .5
    p = Peca(W, H, T, ROT, raio=16)
    for li, cols in enumerate(linhas):
        f, _ = trilho(M + 34, passo, yt + li * bloco, A, W)
        pts = [(x, f(x)) for x in range(-20, W + 21, 8)]
        p.add(f'<path d="M{"L".join(f"{n(a, 1)} {n(b, 1)}" for a, b in pts)}" fill="none" stroke="{LINHA}" stroke-width="2.6" stroke-linejoin="round"/>')
        for c, k in enumerate(cols):
            x = M + c * passo; y = li * bloco; tc = chegada[k]; tit, itens = COLS[k]
            p.add(texto(tit, x, y + 108, 21, 660, 108))
            for i, s in enumerate(itens):
                a = tc + .05 + i * .09
                cl = p.anima([(0, f"fill:{SUAVE}", None), (a, f"fill:{SUAVE}", None), (a + .12, f"fill:{CLARO}", None), (a + 1.5, f"fill:{CLARO}", VAIVEM), (a + 2.5, f"fill:{SUAVE}", None)] if a + 2.5 < T else
                             [(0, f"fill:{CLARO}", VAIVEM), (max(a + 2.5 - T, .3), f"fill:{SUAVE}", None), (a, f"fill:{SUAVE}", None), (a + .12, f"fill:{CLARO}", None), (T, f"fill:{CLARO}", None)])
                p.add(texto(s, x, y + 140 + i * 29, 18.4, 450, 100, SUAVE, classe=cl))
                m = p.anima([(0, "transform:scaleX(0)", None), (a, "transform:scaleX(0)", SAI), (a + .22, "transform:scaleX(1)", None), (a + .5, "transform:scaleX(1)", VAIVEM), (a + .95, "transform:scaleX(0)", None)])
                p.add(f'<rect class="{m}" style="transform-origin:{x}px 0;transform:scaleX(0)" x="{x}" y="{n(y + 145.5 + i * 29)}" width="{n(largura(s, 18.4))}" height="2.4" rx="1.2" fill="{AMBAR}"/>')
    c = p.anima([(a, f"transform:translate({n(b)}px,{n(d)}px)", None) for a, b, d in q])
    p.add(f'<g class="{c}" style="transform:translate({n(M + 34)}px,{n(yt + A - R)}px)"><circle r="{R}" fill="{AMBAR}"/></g>')
    return p.salvar(destino), T

if __name__ == "__main__":
    print(max(largura(s, 18.4) for _, i in COLS for s in i))
    print("computador", montar(False, os.path.join(SAIDA, "ferramentas.svg")))
    print("celular", montar(True, os.path.join(SAIDA, "ferramentas-celular.svg")))
