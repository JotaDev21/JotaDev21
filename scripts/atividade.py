"""Desenha as contribuições do último ano: cada bloco é um dia, e a bola quica de semana em semana.

Roda todo dia pelo GitHub Actions. Só usa a biblioteca padrão do Python.
  GITHUB_TOKEN=... LOGIN=JotaDev21 python3 scripts/atividade.py
  python3 scripts/atividade.py --dados arquivo.json      # {"total": n, "dias": [["2026-12-23", 3], ...]}
"""
import datetime, json, sys, urllib.request
from movimento import *

GL = json.load(open(os.path.join(AQUI, "glifos.json"), encoding="utf-8"))
TONS = [(1, "#2F7080"), (4, "#5A9AA7"), (10, "#A3C9CF"), (25, "#F2F7F6")]   # um só matiz: mais claro = mais contribuições

def tom(c): return [cor for minimo, cor in TONS if c >= minimo][-1]

def buscar(login, token):
    q = "query($l:String!){user(login:$l){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}"
    r = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": q, "variables": {"l": login}}).encode(),
                               {"Authorization": f"bearer {token}", "Content-Type": "application/json", "User-Agent": login})
    with urllib.request.urlopen(r, timeout=30) as resp: j = json.load(resp)
    if j.get("errors") or not (j.get("data") or {}).get("user"): raise SystemExit(f"A API não devolveu o calendário: {j.get('errors')}")
    c = j["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    return {"total": c["totalContributions"], "dias": [[d["date"], d["contributionCount"]] for s in c["weeks"] for d in s["contributionDays"]]}

def semanas(dias):
    S = {}
    for d, c in dias:
        d = datetime.date.fromisoformat(d); ini = d - datetime.timedelta(days=(d.weekday() + 1) % 7)
        S.setdefault(ini, []).append((d, c))
    return [(k, sorted(S[k])) for k in sorted(S)][-53:]

def escreve(gl, x, y, cor, esc=1): return f'<path transform="translate({n(x)} {n(y)}){f" scale({n(esc, 3)})" if esc != 1 else ""}" fill="{cor}" d="{gl["d"]}"/>'
def numeros(conj, s, x, y, cor, esc=1):
    out = []
    for ch in s: out.append(escreve(conj[ch], x, y, cor, esc)); x += conj[ch]["w"] * esc
    return "".join(out), x

def montar(D, celular, destino, hoje):
    S = semanas(D["dias"]); N = len(S); total = f"{D['total']:,}".replace(",", ".")
    if celular: W, H, M, chao, bw, bh, vao, R, folga = 460, 352, 28, 250, 5.6, 9, 1.9, 6, 15
    else:       W, H, M, chao, bw, bh, vao, R, folga = 1000, 322, 48, 258, 13, 13.4, 2.6, 8.5, 17
    passo = (W - 2 * M) / N; X = lambda i: M + passo * (i + .5)
    pilha = [[c for _, c in dias if c > 0] for _, dias in S]
    topo = [chao - len(p) * (bh + vao) for p in pilha]
    rot = f"{total} contribuições nos últimos 12 meses no GitHub, em {sum(map(len, pilha))} dias diferentes."
    # a bola é medida uma vez para saber a duração, depois desenhada
    def corre(p):
        b = Bola(p, R, -24, chao - R - 10); b.toques = []
        for i in range(N): b.salta(X(i), topo[i] - R, folga, contato=.036, afunda=1.6)
        b.salta(W + 24, chao - R - 10, folga, contato=0); b.espera(.7)
        # sem esticar a bola em saltos curtos: menos quadros, mesmo efeito
        ke = {0: (1, 1)}
        for t in b.toques: ke.update({t - .012: (1, 1), t + .018: (1.12, .84), t + .05: (1, 1)})
        b.ke = [(t, *v) for t, v in sorted(ke.items())]
        return b
    b = corre(Peca(W, H, 1, "")); T = b.t; p = Peca(W, H, T, rot, raio=16); b = corre(p)
    p.css.append(f"@keyframes luz{{0%{{fill:{AMBAR}}}{n(35 / T, 2)}%{{fill:{AMBAR}}}{n(110 / T, 2)}%,100%{{fill:var(--c)}}}}.l{{animation:luz {n(T, 3)}s linear infinite}}")
    p.css.append(f"@keyframes cede{{0%{{transform:none}}{n(4 / T, 3)}%{{transform:translateY(2.4px)}}{n(13 / T, 3)}%{{transform:translateY(-1px)}}{n(22 / T, 3)}%,100%{{transform:none}}}}.k{{animation:cede {n(T, 3)}s linear infinite}}")
    p.add(f'<rect y="{chao}" width="{W}" height="2" fill="{LINHA}" fill-opacity=".6"/>')
    fim = -99.0; e = 1.1 if celular else 1
    for i, (ini, dias) in enumerate(S):
        atraso = f"animation-delay:{n(b.toques[i] - T, 3)}s"; x = X(i) - bw / 2; blocos = []
        for k, c in enumerate(sorted(pilha[i], reverse=True)):            # dias mais cheios embaixo
            y = chao - (k + 1) * (bh + vao) + vao / 2; cor = tom(c)
            luz = f' class="l" style="--c:{cor};{atraso}"' if k == len(pilha[i]) - 1 else ""
            blocos.append(f'<rect{luz} x="{n(x)}" y="{n(y)}" width="{bw}" height="{bh}" rx="2" fill="{cor}"/>')
        if blocos: p.add(f'<g class="k" style="{atraso}">{"".join(blocos)}</g>')
        else: p.add(f'<rect class="l" style="--c:{SUPER2};{atraso}" x="{n(x)}" y="{chao}" width="{bw}" height="2" fill="{SUPER2}"/>')
        m = next((d.month for d, _ in dias if d.day <= 7), None)
        if m and any(d.day == 1 for d, _ in dias) and not (celular and m % 2 == 0):
            w = GL["mes"][str(m)]["w"] * e
            if x > fim + 8 and x + w < W - M + 8: p.add(escreve(GL["mes"][str(m)], x, chao + 26, SUAVE, e)); fim = x + w
    data = hoje.strftime("%d/%m/%Y"); T_ = GL["txt"]
    if celular:
        s, x = numeros(GL["num"], total, M - 2, 82, CLARO, .92); p.add(s); x += 14
        p.add(escreve(T_["contrib_a"], x, 49, CLARO), escreve(T_["contrib_b"], x, 74, CLARO))
        p.add(escreve(T_["atual"], M, 116, SUAVE)); s, _ = numeros(GL["dig"], data, M + T_["atual"]["w"] + 5, 116, SUAVE); p.add(s)
        p.add(escreve(T_["cap1"], M, chao + 56, SUAVE), escreve(T_["cap2"], M, chao + 78, SUAVE))
    else:
        s, x = numeros(GL["num"], total, M - 3, 92, CLARO); p.add(s); x += 18
        p.add(escreve(T_["contrib"], x, 63, CLARO), escreve(T_["atual"], x, 90, SUAVE)); s, _ = numeros(GL["dig"], data, x + T_["atual"]["w"] + 5, 90, SUAVE); p.add(s)
        p.add(escreve(T_["cap1"], W - M - T_["cap1"]["w"], 63, SUAVE), escreve(T_["cap2"], W - M - T_["cap2"]["w"], 90, SUAVE))
    p.add(b.svg(repouso=(X(N - 1), topo[-1] - R)))
    return p.salvar(destino), round(T, 2)

if __name__ == "__main__":
    hoje = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=3)).date()
    if "--dados" in sys.argv: D = json.load(open(sys.argv[sys.argv.index("--dados") + 1]))
    else: D = buscar(os.environ["LOGIN"], os.environ["GITHUB_TOKEN"])
    if not D["dias"]: raise SystemExit("Calendário vazio; mantive o gráfico anterior.")
    print("computador", montar(D, False, os.path.join(SAIDA, "atividade.svg"), hoje))
    print("celular", montar(D, True, os.path.join(SAIDA, "atividade-celular.svg"), hoje))
