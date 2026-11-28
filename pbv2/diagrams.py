"""Inline SVG: sequence-діаграми і блок-схеми. Діаграма і таблиця кроків будуються з однієї структури."""
import html
import re

from lib import esc, inl, table

MONO_W = 6.65   # px на символ для 11px mono
SANS_W = 5.7    # px на символ для 10.5px sans


def tw(s, mono=True, size=11):
    return len(s) * (MONO_W if mono else SANS_W) * size / (11 if mono else 10.5)


def _t(x, y, s, cls="", anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" text-anchor="{anchor}">{esc(s)}</text>'


def _badge(x, y, n, cls=""):
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" class="bdg {cls}"/>'
            f'<text x="{x:.1f}" y="{y + 3.6:.1f}" class="bdg-t" text-anchor="middle">{n}</text>')


def seq(spec, table=True):
    """spec: id, title, lanes[(key,label,sub,kind)], steps[dict], frames[dict]
    step: frm, to (to відсутній або == frm: дія на своїй лінії), msg, note, style(''|'ret'|'err'),
          gate('human'|'auto'|''), who, what, inp, out, gate_txt
    frame: a, b (індекси кроків, включно), kind, label, lanes(i,j), else_at, else_label
    """
    lanes = spec["lanes"]
    steps = spec["steps"]
    frames = spec.get("frames", [])
    LW = spec.get("lw", 178)
    ML = 58
    W = ML + 16 + LW * len(lanes)
    X = {k: ML + LW / 2 + i * LW for i, (k, *_r) in enumerate(lanes)}
    idx = {k: i for i, (k, *_r) in enumerate(lanes)}
    HEAD_H = 46
    y = 12 + HEAD_H + 30
    ys = []
    pre = {f["a"]: f for f in frames}
    for i, s in enumerate(steps):
        if i in pre:
            y += 24
        for f in frames:
            if f.get("else_at") == i:
                y += 22
        ys.append(y)
        y += 50 if s.get("note") else 42
        for f in frames:
            if f["b"] == i:
                y += 12
    H = y + 6
    o = []
    aid = spec.get("fig_id", spec["id"])
    o.append(f'<svg class="dg seq" id="{aid}-svg" viewBox="0 0 {W} {H:.0f}" width="{W}" height="{H:.0f}" role="img" aria-labelledby="{aid}-ttl" xmlns="http://www.w3.org/2000/svg">')
    o.append(f'<title id="{aid}-ttl">{esc(spec["title"])}</title>')
    o.append('<defs><marker id="{0}-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="ah"/></marker>'
             '<marker id="{0}-ahe" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="ah err"/></marker></defs>'.format(aid))
    # frames (під усім)
    for f in frames:
        i0, i1 = f.get("lanes", (0, len(lanes) - 1))
        x0 = ML + i0 * LW + 6 if i0 else 8
        x1 = ML + (i1 + 1) * LW - 6
        y0 = ys[f["a"]] - 40
        last = steps[f["b"]]
        y1 = ys[f["b"]] + (30 if last.get("note") else 22)
        lab = f'{f["kind"]}'
        labw = tw(lab) + 14
        o.append(f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{x1 - x0:.1f}" height="{y1 - y0:.1f}" class="fr"/>')
        o.append(f'<path d="M{x0:.1f} {y0:.1f}h{labw:.1f}v10l-6 6H{x0:.1f}z" class="fr-tab"/>')
        o.append(_t(x0 + 6, y0 + 11.5, lab, "fr-k", "start"))
        o.append(_t(x0 + labw + 8, y0 + 11.5, f'[{f["label"]}]', "fr-l", "start"))
        if "else_at" in f:
            ye = ys[f["else_at"]] - 36
            o.append(f'<line x1="{x0:.1f}" y1="{ye:.1f}" x2="{x1:.1f}" y2="{ye:.1f}" class="fr-else"/>')
            o.append(_t(x0 + 8, ye + 12, f'[{f["else_label"]}]', "fr-l", "start"))
    # lifelines + headers
    for k, label, sub, kind in lanes:
        x = X[k]
        o.append(f'<line x1="{x:.1f}" y1="{12 + HEAD_H}" x2="{x:.1f}" y2="{H - 4:.0f}" class="life"/>')
        o.append(f'<rect x="{x - LW / 2 + 8:.1f}" y="12" width="{LW - 16}" height="{HEAD_H}" class="ln ln-{kind}"/>')
        o.append(f'<rect x="{x - LW / 2 + 8:.1f}" y="12" width="{LW - 16}" height="3" class="lnb lnb-{kind}"/>')
        o.append(_t(x, 33, label, "ln-t"))
        o.append(_t(x, 48, sub, "ln-s"))
    # steps
    for n, (s, y) in enumerate(zip(steps, ys), 1):
        frm = s["frm"]
        to = s.get("to", frm)
        st = s.get("style", "")
        gate = s.get("gate", "")
        xa, xb = X[frm], X[to]
        msg = s.get("msg", "")
        note = s.get("note", "")
        if gate:
            lab = ("ЛЮДИНА  " if gate == "human" else "AUTO  ") + msg
            w = tw(lab) + 22
            xg = xa
            xg = max(w / 2 + 26, min(W - w / 2 - 6, xg))
            o.append(f'<rect x="{xg - w / 2:.1f}" y="{y - 13:.1f}" width="{w:.1f}" height="26" class="gate gate-{gate}"/>')
            o.append(_t(xg, y + 4, lab, f"gate-t gate-t-{gate}"))
            o.append(_badge(xg - w / 2 - 13, y, n, "bdg-g" if gate == "human" else ""))
            if note:
                nw = tw(note, False) + 8
                o.append(f'<rect x="{xg - nw / 2:.1f}" y="{y + 16:.1f}" width="{nw:.1f}" height="14" class="bg"/>')
                o.append(_t(xg, y + 27, note, "nt"))
        elif frm == to:
            right = idx[frm] < len(lanes) - 1 or True
            w = tw(msg) + 8
            tx = xa + 13
            if tx + w > W - 4:
                tx = xa - 13 - w
                o.append(_badge(xa + 20, y, n))
            else:
                o.append(_badge(xa - 20, y, n))
            o.append(f'<rect x="{xa - 5:.1f}" y="{y - 12:.1f}" width="10" height="24" class="act"/>')
            o.append(f'<rect x="{tx - 3:.1f}" y="{y - 11:.1f}" width="{w + 2:.1f}" height="15" class="bg"/>')
            o.append(_t(tx + 1, y, msg, "mg" + (" err" if st == "err" else ""), "start"))
            if note:
                nw = tw(note, False) + 6
                o.append(f'<rect x="{tx - 3:.1f}" y="{y + 4:.1f}" width="{nw:.1f}" height="14" class="bg"/>')
                o.append(_t(tx + 1, y + 15, note, "nt", "start"))
        else:
            d = 1 if xb > xa else -1
            cls = "ar" + (" ret" if st == "ret" else "") + (" err" if st == "err" else "")
            mk = f"{aid}-ahe" if st == "err" else f"{aid}-ah"
            o.append(f'<line x1="{xa + d * 20:.1f}" y1="{y:.1f}" x2="{xb - d * 2:.1f}" y2="{y:.1f}" class="{cls}" marker-end="url(#{mk})"/>')
            o.append(_badge(xa + d * 10, y, n))
            cx = (xa + d * 20 + xb) / 2
            w = tw(msg) + 8
            if d > 0:
                cx = max(cx, xa + 23 + w / 2)
            else:
                cx = min(cx, xa - 23 - w / 2)
            cx = max(w / 2 + 4, min(W - w / 2 - 4, cx))
            o.append(f'<rect x="{cx - w / 2:.1f}" y="{y - 19:.1f}" width="{w:.1f}" height="15" class="bg"/>')
            o.append(_t(cx, y - 7.5, msg, "mg" + (" err" if st == "err" else "")))
            if note:
                nw = tw(note, False) + 6
                o.append(f'<rect x="{cx - nw / 2:.1f}" y="{y + 4:.1f}" width="{nw:.1f}" height="14" class="bg"/>')
                o.append(_t(cx, y + 15, note, "nt"))
    o.append("</svg>")
    svg = "\n".join(o)
    legend = ('<div class="dg-key"><span><i class="k-h"></i>гейт людини</span><span><i class="k-a"></i>автоматичний гейт</span>'
              '<span><i class="k-r"></i>відповідь / результат</span><span><i class="k-e"></i>збій або відкат</span></div>')
    fid = spec.get("fig_id", aid)
    fig = (f'<figure class="dgf" id="{fid}"><figcaption><b>{esc(spec["title"])}</b>{legend}</figcaption>'
           f'<div class="dg-scroll" tabindex="0">{svg}</div></figure>')
    return fig + (steps_table(spec) if table else "")


def steps_table(spec):
    """Таблиця тих самих кроків, що на діаграмі: номер = позиція в spec["steps"]."""
    lab = {k: l for k, l, *_r in spec["lanes"]}
    rows = []
    for n, s in enumerate(spec["steps"], 1):
        g = s.get("gate", "")
        gt = s.get("gate_txt", "")
        if g == "human":
            gcell = f'<span class="g g-h">людина</span> {inl(gt)}'
        elif g == "auto":
            gcell = f'<span class="g g-a">auto</span> {inl(gt)}'
        else:
            gcell = inl(gt) if gt else ""
        rows.append(f'<tr><td class="n">{n}</td><td>{esc(s.get("who", lab[s["frm"]]))}</td><td>{inl(s["what"])}</td>'
                    f'<td>{inl(s.get("inp", ""))}</td><td>{inl(s.get("out", ""))}</td><td>{gcell}</td></tr>')
    return ('<div class="tw"><table class="steps"><thead><tr><th>#</th><th>Хто</th><th>Що робить</th><th>Вхід</th><th>Вихід</th><th>Гейт</th></tr></thead>'
            f'<tbody>{"".join(rows)}</tbody></table></div>')


PL_TOKEN_MAX = 19   # найдовший нерозривний шматок, який влазить у картку етапу на 1440
KIND_LABEL = {"human": "людина", "agent": "агент", "sys": "система"}


def pipeline(spec):
    """Горизонтальний pipeline з тих самих spec["steps"]: stages[t, kind, steps[idx], out[], loop, cond], backs[frm, to, label, style].
    Гейт, який стоїть останнім кроком етапу, стає «виходом» етапу; інші гейти лишаються рядком у картці."""
    steps = spec["steps"]
    stages = spec["stages"]
    aid = spec["id"]
    seen = [i for st in stages for i in st["steps"]]
    assert seen == list(range(len(steps))), (aid, "кожен крок має входити рівно в один етап, по порядку", seen)

    def chk(text, where):
        for tok in text.split():
            for piece in re.split(r"[/:]", tok):
                if len(piece) > PL_TOKEN_MAX:
                    print("OVERFLOW", aid, where, repr(piece), len(piece), PL_TOKEN_MAX)

    def toks(text):
        """Слова не рвемо посередині: коротке слово nowrap, довге може перенестись після / або :"""
        out = []
        for tok in text.split():
            if len(tok) <= PL_TOKEN_MAX:
                out.append(f'<span class="nw">{esc(tok)}</span>')
            else:
                out.append(re.sub(r"([/:])", r"\1<wbr>", esc(tok)))
        return " ".join(out)

    def gate_html(i, cls):
        s = steps[i]
        g = s["gate"]
        chk(s["msg"], f"gate {i + 1}")
        note = f'<small>{esc(s["note"])}</small>' if s.get("note") else ""
        return (f'<div class="{cls} gt-{g}"><i class="num">{i + 1}</i>'
                f'<span class="gm"><span class="gk">{"людина" if g == "human" else "auto"}</span> {toks(s["msg"])}{note}</span></div>')

    o = [f'<div class="pl" style="--n:{len(stages)}">']
    for k, st in enumerate(stages):
        idx = list(st["steps"])
        exit_gate = idx[-1] if steps[idx[-1]].get("gate") and k < len(stages) - 1 else None
        chk(st["t"], f"stage {k + 1}")
        o.append(f'<section class="st st-{st["kind"]}" style="grid-column:{2 * k + 1}">')
        o.append(f'<header><span class="st-n">{k + 1:02d}</span><b>{esc(st["t"])}</b><span class="st-k">{KIND_LABEL[st["kind"]]}</span></header>')
        if st.get("cond"):
            o.append(f'<div class="st-cond">{esc(st["cond"])}</div>')
        o.append("<ol>")
        for i in idx:
            if i == exit_gate:
                continue
            s = steps[i]
            if s.get("gate"):
                o.append("<li>" + gate_html(i, "gt") + "</li>")
                continue
            chk(s["msg"], f"step {i + 1}")
            note = f'<small>{esc(s["note"])}</small>' if s.get("note") else ""
            cls = ' class="err"' if s.get("style") == "err" else ""
            o.append(f'<li{cls}><i class="num">{i + 1}</i><span><code>{toks(s["msg"])}</code>{note}</span></li>')
        o.append("</ol>")
        if st.get("loop"):
            o.append(f'<div class="st-loop">{esc(st["loop"])}</div>')
        if st.get("out"):
            for f_ in st["out"]:
                chk(f_, f"out {k + 1}")
            o.append('<footer><span class="lbl">вихід</span>' + "".join(f"<code>{toks(f_)}</code>" for f_ in st["out"]) + "</footer>")
        if exit_gate is not None:
            o.append(gate_html(exit_gate, "st-exit"))
        o.append("</section>")
        if k < len(stages) - 1:
            o.append(f'<div class="cn" style="grid-column:{2 * k + 2}" aria-hidden="true"></div>')
    for r, bk in enumerate(spec.get("backs", [])):
        a, b_ = bk["to"], bk["frm"]
        cls = "bk" + (" bk-err" if bk.get("style") == "err" else "")
        o.append(f'<div class="{cls}" style="grid-column:{2 * a + 1} / {2 * b_ + 2};grid-row:{r + 2}">'
                 f'<span>{esc(bk["label"])}</span></div>')
    o.append("</div>")
    legend = ('<div class="dg-key"><span><i class="k-ag"></i>агент</span><span><i class="k-hu"></i>людина</span>'
              '<span><i class="k-h"></i>гейт людини</span><span><i class="k-a"></i>автоматичний гейт</span>'
              '<span><i class="k-e"></i>назад при збої</span></div>')
    return (f'<figure class="dgf plf" id="{aid}"><figcaption><b>{esc(spec["title"])}</b>{legend}</figcaption>'
            f'<div class="pl-scroll" tabindex="0">{"".join(o)}</div></figure>')


def block(spec):
    """Блок-схема: nodes[id,x,y,w,h,title,lines,kind], groups[x,y,w,h,label], edges[a,b,label,style,pa,pb,n,lx,ly]"""
    W, H = spec["w"], spec["h"]
    aid = spec["id"]
    o = [f'<svg class="dg blk" id="{aid}-svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="{aid}-ttl" xmlns="http://www.w3.org/2000/svg">',
         f'<title id="{aid}-ttl">{esc(spec["title"])}</title>',
         '<defs><marker id="{0}-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="ah"/></marker>'
         '<marker id="{0}-ahe" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="ah err"/></marker></defs>'.format(aid)]
    for g in spec.get("groups", []):
        o.append(f'<rect x="{g["x"]}" y="{g["y"]}" width="{g["w"]}" height="{g["h"]}" class="grp-b"/>')
        lw = tw(g["label"]) + 12
        o.append(f'<rect x="{g["x"] + 10}" y="{g["y"] - 8}" width="{lw:.0f}" height="16" class="bg"/>')
        o.append(_t(g["x"] + 16, g["y"] + 4, g["label"], "grp-t", "start"))
    N = {}
    for nd in spec["nodes"]:
        N[nd["id"]] = nd
    def port(nd, side):
        x, y, w, h = nd["x"], nd["y"], nd["w"], nd["h"]
        return {"l": (x, y + h / 2), "r": (x + w, y + h / 2), "t": (x + w / 2, y), "b": (x + w / 2, y + h)}[side]
    for e in spec["edges"]:
        a, b = N[e["a"]], N[e["b"]]
        pa, pb = e.get("pa", "r"), e.get("pb", "l")
        x0, y0 = port(a, pa)
        x1, y1 = port(b, pb)
        y0 += e.get("dya", 0); y1 += e.get("dyb", 0)
        x0 += e.get("dxa", 0); x1 += e.get("dxb", 0)
        st = e.get("style", "")
        cls = "ar" + (" ret" if st == "ret" else "") + (" err" if st == "err" else "")
        mk = f"{aid}-ahe" if st == "err" else f"{aid}-ah"
        if "via" in e:
            pts = [(x0, y0)] + e["via"] + [(x1, y1)]
        elif pa in "lr" and pb in "lr" and abs(y0 - y1) > 1:
            mx = (x0 + x1) / 2
            pts = [(x0, y0), (mx, y0), (mx, y1), (x1, y1)]
        elif pa in "tb" and pb in "tb" and abs(x0 - x1) > 1:
            my = (y0 + y1) / 2
            pts = [(x0, y0), (x0, my), (x1, my), (x1, y1)]
        elif pa in "tb" and pb in "lr":
            pts = [(x0, y0), (x0, y1), (x1, y1)]
        elif pa in "lr" and pb in "tb":
            pts = [(x0, y0), (x1, y0), (x1, y1)]
        else:
            pts = [(x0, y0), (x1, y1)]
        d = "M" + "L".join(f"{px:.1f} {py:.1f}" for px, py in pts)
        o.append(f'<path d="{d}" class="{cls}" fill="none" marker-end="url(#{mk})"/>')
        if e.get("label") or e.get("n"):
            lx = e.get("lx", (pts[0][0] + pts[1][0]) / 2)
            ly = e.get("ly", (pts[0][1] + pts[1][1]) / 2 - 7)
            lab = e.get("label", "")
            if lab:
                w = tw(lab) + 8
                o.append(f'<rect x="{lx - w / 2:.1f}" y="{ly - 11:.1f}" width="{w:.1f}" height="15" class="bg"/>')
                o.append(_t(lx, ly, lab, "mg" + (" err" if st == "err" else "")))
            if e.get("n"):
                bx = e.get("bx", pts[0][0] + (12 if pts[1][0] >= pts[0][0] and pa in "lr" else 0))
                by = e.get("by", pts[0][1] + (12 if pa in "tb" else 0))
                if pa == "l":
                    bx = e.get("bx", pts[0][0] - 12)
                if pa == "t":
                    by = e.get("by", pts[0][1] - 12)
                o.append(_badge(bx, by, e["n"]))
    for nd in spec["nodes"]:
        k = nd.get("kind", "sys")
        o.append(f'<rect x="{nd["x"]}" y="{nd["y"]}" width="{nd["w"]}" height="{nd["h"]}" class="nd nd-{k}"/>')
        if k in ("human", "agent", "gate-h", "gate-a"):
            o.append(f'<rect x="{nd["x"]}" y="{nd["y"]}" width="3" height="{nd["h"]}" class="lnb lnb-{k}"/>')
        ty = nd["y"] + 18
        for _ln in [nd["title"]] + nd.get("lines", []):
            if tw(_ln) + 22 > nd["w"]:
                print("OVERFLOW", aid, nd["id"], repr(_ln), round(tw(_ln) + 22), nd["w"])
        o.append(_t(nd["x"] + 12, ty, nd["title"], "nd-t" + (" inv" if k == "gate-h" else ""), "start"))
        for j, ln in enumerate(nd.get("lines", [])):
            o.append(_t(nd["x"] + 12, ty + 15 + j * 14, ln, "nd-l" + (" inv" if k == "gate-h" else ""), "start"))
    o.append("</svg>")
    legend = spec.get("legend", "")
    tbl = ""
    if spec.get("steps"):
        nums = sorted(e["n"] for e in spec["edges"] if e.get("n"))
        assert nums == [st["n"] for st in spec["steps"]], (nums, [st["n"] for st in spec["steps"]])
        rows = []
        for st in spec["steps"]:
            g = st.get("gate", "")
            gt = st.get("gate_txt", "")
            gcell = (f'<span class="g g-h">людина</span> {inl(gt)}' if g == "human" else
                     f'<span class="g g-a">auto</span> {inl(gt)}' if g == "auto" else inl(gt))
            rows.append(f'<tr><td class="n">{st["n"]}</td><td>{esc(st["who"])}</td><td>{inl(st["what"])}</td>'
                        f'<td>{inl(st.get("inp", ""))}</td><td>{inl(st.get("out", ""))}</td><td>{gcell}</td></tr>')
        tbl = ('<div class="tw"><table class="steps"><thead><tr><th>#</th><th>Хто</th><th>Що робить</th><th>Вхід</th><th>Вихід</th><th>Гейт</th></tr></thead>'
               f'<tbody>{"".join(rows)}</tbody></table></div>')
    return (f'<figure class="dgf" id="{aid}"><figcaption><b>{esc(spec["title"])}</b>{legend}</figcaption>'
            f'<div class="dg-scroll" tabindex="0">{"".join(o)}</div></figure>{tbl}')
