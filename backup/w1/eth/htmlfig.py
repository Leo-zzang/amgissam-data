"""글자 위주 그림(제시문 상자·자료표·비교표·신문·노트·답안지)을 SVG 대신 HTML로 만든다.
SVG는 폰에서 그림째 줄어 글씨가 8px까지 작아짐 → HTML은 글씨 16px 그대로, 줄바꿈만 바뀜.
ethfig·socfig 끝에서 불러 같은 이름 함수를 덮어쓴다(모든 과목·새 문제에 공통 적용)."""
import html

NAVY = '#1f3b73'; INK = '#222'
FS = 'font-size:16px;line-height:1.55;'
MJ = "'Nanum Myeongjo','HY신명조','바탕',Batang,serif"  # 시험지 글씨체(명조)
HEADC = ['#eef2fa', '#2f6fd6', '#d64545', '#2f9e6a', '#8a5cc8']


def _e(s):
    return html.escape(str(s), quote=False).replace('\n', '<br>')


def _wrap(inner, mw=560):
    return f'<div class="hfig" style="max-width:{mw}px;margin:0 auto;text-align:left;{FS}color:{INK};font-family:{MJ}">{inner}</div>'


TD = 'border:1px solid #b8c2d6;padding:6px 8px;text-align:center;vertical-align:middle;'


def dtable(cols, rows, unit=None, title=None, note=None, W=520, fs=None, hl=None):
    h = ''
    if title: h += f'<div style="text-align:center;font-weight:800;color:{NAVY};font-size:17px;margin-bottom:4px">{_e(title)}</div>'
    if unit: h += f'<div style="text-align:right;font-size:14px;color:#5a6b85">{_e(unit)}</div>'
    h += f'<table style="border-collapse:collapse;width:100%;background:#fff;{FS}border:1.5px solid #8a97b0">'
    h += '<tr>' + ''.join(f'<th style="{TD}background:#eef2fa;color:{NAVY};font-weight:800">{_e(c)}</th>' for c in cols) + '</tr>'
    for i, r in enumerate(rows):
        h += '<tr>' + ''.join(f'<td style="{TD}' + ('background:#d9dde5;' if hl and (i, j) in hl else '') + (f'font-weight:700;color:{NAVY};background:#f7f9fc' if j == 0 else '') + f'">{_e(c)}</td>' for j, c in enumerate(r)) + '</tr>'
    h += '</table>'
    if note: h += f'<div style="font-size:14px;color:#444;margin-top:4px">{_e(note)}</div>'
    return _wrap(h, W)


def compare(cols, rows, W=520, fs=None, title=None):
    h = ''
    if title: h += f'<div style="text-align:center;font-weight:800;color:{NAVY};font-size:17px;margin-bottom:4px">{_e(title)}</div>'
    h += f'<table style="border-collapse:collapse;width:100%;background:#fff;{FS}border:1.5px solid #9aa8c0">'
    h += '<tr>' + ''.join(f'<th style="{TD}background:{HEADC[j % len(HEADC)]};color:{NAVY if j == 0 else "#fff"};font-weight:800">{_e(c)}</th>' for j, c in enumerate(cols)) + '</tr>'
    for r in rows:
        h += '<tr>' + ''.join(f'<td style="{TD}' + (f'font-weight:700;color:{NAVY};background:#f7f9fc' if j == 0 else 'text-align:left') + f'">{_e(c)}</td>' for j, c in enumerate(r)) + '</tr>'
    return _wrap(h + '</table>', W)


def boxes(items, W=560, fs=None, cols=None, head_fill='#eef2fa'):
    n = len(items); cols = cols or (n if n <= 2 else 1)
    one = lambda hd, s: (f'<div style="border:1.5px solid #8a97b0;border-radius:8px;background:#fff;overflow:hidden">'
                         f'<div style="background:{head_fill};border-bottom:1px solid #8a97b0;text-align:center;font-weight:800;color:{NAVY};padding:3px 6px">{_e(hd)}</div>'
                         f'<div style="padding:8px 12px">{_e(s)}</div></div>')
    h = f'<div style="display:grid;grid-template-columns:repeat({cols},minmax(0,1fr));gap:8px">' + ''.join(one(a, b) for a, b in items) + '</div>'
    return _wrap(h, W)


def news(head, text, W=540, fs=None, paper='○○신문', date='○○○○년 ○○월 ○○일'):
    h = (f'<div style="border:1.5px solid #9aa3b2;border-radius:4px;background:#fff;padding:8px 14px 10px;border-bottom:4px double #9aa3b2">'
         f'<div style="display:flex;justify-content:space-between;font-size:13px;color:#5a6b85;border-bottom:2px solid {INK};padding-bottom:3px">'
         f'<span>{_e(paper)}</span><span>{_e(date)}</span></div>'
         f'<div style="background:#f0f2f6;text-align:center;font-weight:800;color:{NAVY};font-size:17px;padding:4px;margin:6px 0">{_e(head)}</div>'
         f'<div>{_e(text)}</div></div>')
    return _wrap(h, W)


def note(title, lines, W=540, fs=None, who='수업 노트'):
    ls = ''.join(f'<div style="border-bottom:1px solid #c9d6ea;padding:3px 0;white-space:pre-wrap">{_e(l)}</div>' for l in lines)
    h = (f'<div style="border:1.5px solid #9aa8c0;border-left:8px solid #c9b98a;border-radius:6px;background:#fffdf6;padding:8px 14px">'
         f'<div style="font-size:13px;color:#8a7a50">{_e(who)}</div>'
         f'<div style="font-weight:800;color:{NAVY};font-size:17px;margin:2px 0 4px">{_e(title)}</div>{ls}</div>')
    return _wrap(h, W)


def sheet(question, answer, W=560, fs=None, name='학생 답안', score=None):
    if isinstance(answer, str): answer = [answer]
    sc = f'<span style="float:right;color:#d64545;font-weight:800">{_e(score)}</span>' if score is not None else ''
    h = (f'<div style="border:1.5px solid #8a97b0;border-radius:6px;background:#fff;overflow:hidden">'
         f'<div style="background:#eef2fa;padding:6px 12px"><b style="color:{NAVY}">[서술형]</b> {_e(question)}</div>'
         f'<div style="padding:6px 12px;border-top:1px solid #8a97b0"><div style="font-size:14px;color:#5a6b85">{_e(name)}{sc}</div>'
         + ''.join(f'<div style="color:#1a4fb0">{_e(a)}</div>' for a in answer) + '</div></div>')
    return _wrap(h, W)


# ---------------- 사람 그림 + 말풍선 (그림은 작게, 글은 실제 글자) ----------------
CREAM = '#fffaf0'


def _av(kind, ci, label=None, s=1.0, w=60):
    import ethfig as E
    body = E.person(32, 24, 1.0, kind, ci, None)
    sv = f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 84' width='{w}' height='{w * 84 / 64:.0f}' style='display:block;margin:0 auto'>{body}</svg>"
    lab = f'<div style="display:inline-block;border:1.5px solid {NAVY};border-radius:10px;background:#fff;color:{NAVY};font-weight:800;font-size:14px;padding:0 8px;margin-top:-6px;white-space:nowrap">{_e(label)}</div>' if label else ''
    return f'<div style="flex:0 0 {w + 8}px;text-align:center">{sv}{lab}</div>'


def _bub(s, side='l', fill='#fff', bold=False):
    tail = ('left:-9px;border-right:0;border-top:0' if side == 'l' else 'right:-9px;border-left:0;border-bottom:0' if side == 'r'
            else 'bottom:-9px;left:calc(50% - 8px);border-left:0;border-top:0')
    pos = 'top:18px;' if side in ('l', 'r') else ''
    return (f'<div style="position:relative;flex:1;min-width:0;border:2px solid {NAVY};border-radius:14px;background:{fill};padding:8px 12px;{"font-weight:700;" if bold else ""}">'
            f'<span style="position:absolute;{pos}width:14px;height:14px;background:{fill};border:2px solid {NAVY};{tail};transform:rotate(45deg)"></span>'
            f'<span style="position:relative">{_e(s)}</span></div>')


def _row(av, bub, left=True):
    return f'<div style="display:flex;gap:10px;align-items:flex-start;flex-direction:{"row" if left else "row-reverse"};margin:6px 0">{av}{bub}</div>'


def _frame(inner, bg=CREAM, bd='#e6dcc0', W=560):
    return _wrap(f'<div style="background:{bg};border:1.2px solid {bd};border-radius:14px;padding:6px 6px">{inner}</div>', W)


def dialog(items, kinds=None, W=560, fs=None, title=None):
    import ethfig as E
    h = f'<div style="text-align:center;font-weight:800;color:{NAVY};font-size:17px">{_e(title)}</div>' if title else ''
    for i, (lab, s) in enumerate(items):
        k, ci = E._kind(lab, i, kinds); left = i % 2 == 0
        h += _row(_av(k, ci, lab), _bub(s, 'l' if left else 'r'), left)
    return _frame(h, W=W)


def lecture(s, label='강연자', kind='w', board=None, W=560, fs=None, ci=2):
    h = f'<div style="text-align:center;margin-bottom:4px"><span style="background:#2f5d50;color:#fff;font-weight:700;padding:2px 14px;border:3px solid #7a5a2a;border-radius:4px">{_e(board)}</span></div>' if board else ''
    h += _row(_av(kind, ci, label), _bub(s, 'l'), True)
    return _frame(h, '#f4f7fb', '#cfd8e6', W)


def panel2(items, W=560, fs=None, kinds=None):
    import ethfig as E
    n = len(items)
    cells = ''
    for i, (lab, s) in enumerate(items):
        k, ci = E._kind(lab, i, kinds)
        cells += f'<div style="display:flex;flex-direction:column;gap:12px">{_bub(s, "b").replace("flex:1;", "flex:1;")}{_av(k, ci, lab)}</div>'
    return _frame(f'<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax({140 if n > 2 else 120}px,1fr));gap:10px">{cells}</div>', W=W)


def interview(qas, W=560, fs=None, host='기자', guest='사상가', gk='w'):
    h = ''
    for i, (q, a) in enumerate(qas):
        h += _row(_av('m' if i % 2 == 0 else 'f', 5, host if i == 0 else None, w=48), _bub(q, 'l', '#eaf3ff'), True)
        h += _row(_av(gk, 2, guest if i == 0 else None, w=48), _bub(a, 'r', '#fff8e6'), False)
    return _frame(h, '#f7f9fc', '#d5dde9', W)


def classroom(question, students, board_title=None, board_lines=None, W=560, fs=None):
    import ethfig as E
    h = ''
    if board_lines:
        h += (f'<div style="border:1.5px solid #8a9ab5;border-radius:6px;background:#fff;padding:6px 12px;margin-bottom:6px">'
              + (f'<div style="text-align:center;font-weight:800;color:{NAVY}">{_e(board_title)}</div>' if board_title else '')
              + ''.join(f'<div>{_e(l)}</div>' for l in board_lines) + '</div>')
    h += _row(_av('t', 0, '교사'), _bub(question, 'r'), False)
    n = len(students)
    cells = ''.join(f'<div style="display:flex;flex-direction:column;gap:12px">{_bub(s, "b")}{_av(*E._kind(lab, i, None), lab, w=50)}</div>' for i, (lab, s) in enumerate(students))
    h += f'<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax({140 if n > 3 else 96}px,1fr));gap:8px;margin-top:8px">{cells}</div>'
    return _frame(h, '#f6f9fc', '#cfd8e6', W)


def comic(panels, W=560, fs=None):
    cells = ''
    for i, (k, s, lab) in enumerate(panels):
        cells += (f'<div style="position:relative;border:1.6px solid {INK};background:#fff;padding:8px 8px 10px 8px;display:flex;gap:8px;align-items:flex-start">'
                  f'{_av(k, i, lab, w=46)}{_bub(s, "l")}'
                  f'<span style="position:absolute;left:0;bottom:0;border-top:1.2px solid {INK};border-right:1.2px solid {INK};font-size:13px;font-weight:800;padding:0 5px;background:#fff">{i + 1}</span></div>')
    return _wrap(f'<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:8px">{cells}</div>', W)


def letter(lines, to=None, frm=None, W=540, fs=None):
    h = (f'<div style="background:#fbf6e9;border:1.6px solid #b9a67a;border-radius:6px;padding:12px 18px;box-shadow:inset 0 6px 0 #e9dcb8,inset 0 -6px 0 #e9dcb8">'
         + (f'<div style="font-weight:700">{_e(to)}</div>' if to else '') + f'<div>{_e(" ".join(lines))}</div>'
         + (f'<div style="text-align:right;font-weight:700">{_e(frm)}</div>' if frm else '') + '</div>')
    return _wrap(h, W)


def qtable(rows, cols, marks=None, W=560, fs=None, head='질문'):
    h = f'<table style="border-collapse:collapse;width:100%;background:#fff;{FS}border:1.5px solid #9aa8c0">'
    h += f'<tr><th style="{TD}background:#eef2fa;color:{NAVY};font-weight:800">{_e(head)}</th>' + ''.join(f'<th style="{TD}background:#eef2fa;color:{NAVY};font-weight:800;width:56px">{_e(c)}</th>' for c in cols) + '</tr>'
    for i, r in enumerate(rows):
        h += f'<tr><td style="{TD}text-align:left">{_e(r)}</td>' + ''.join(f'<td style="{TD}font-weight:700;color:{"#d64545" if m in ("예", "○") else INK}">{_e(m)}</td>' for m in (marks[i] if marks else [''] * len(cols))) + '</tr>'
    return _wrap(h + '</table>', W)


def survey(title, items, W=540, fs=None):
    h = f'<div style="border:1.5px solid #8a97b0;border-radius:4px;background:#fff;overflow:hidden"><div style="background:#eef2fa;text-align:center;font-weight:800;color:{NAVY};padding:4px">{_e(title)}</div><div style="padding:6px 14px">'
    for i, (q, ops) in enumerate(items):
        h += f'<div style="font-weight:700;margin-top:4px">{i + 1}. {_e(q)}</div><div style="padding-left:14px">' + ' &nbsp; '.join(f'<span style="white-space:nowrap">{"①②③④⑤⑥"[j]} {_e(o)}</span>' for j, o in enumerate(ops)) + '</div>'
    return _wrap(h + '</div></div>', W)


def experiment(rows, W=540, fs=None):
    h = ''
    for nm, st in rows:
        h += (f'<div style="display:flex;align-items:center;gap:6px;margin:6px 0"><div style="flex:0 0 74px;font-weight:800;color:{NAVY};text-align:center">{_e(nm)}</div>'
              + '<span style="color:#888">→</span>'.join(f'<div style="flex:1;min-width:0;border:1.5px solid {NAVY};border-radius:6px;background:{"#fde8d8" if ("처치" in s or "★" in s) else "#eaf1fb"};padding:4px 6px;text-align:center">{_e(s.replace("★", ""))}</div>' for s in st) + '</div>')
    return _frame(h, '#fffdf6', '#c9b98a', W)


# ---------------- 흐름도·개념도·막대그래프 ----------------
PAL = ['#eaf1fb', '#fdf1e2', '#e9f7ef', '#f4ecfb', '#fff4d6']
BC = ['#2f6fd6', '#d64545', '#2f9e6a', '#c9a227', '#8e5cc4']


def flow(steps, W=560, fs=None, colors=None):
    """흐름도: 넓은 화면은 가로, 폰은 줄바꿈(화살표 포함)."""
    h = ''
    for i, st in enumerate(steps):
        f = colors[i] if colors else PAL[i % 5]
        h += f'<div style="flex:1 1 120px;min-width:0;border:1.5px solid #8a9ab5;border-radius:10px;background:{f};padding:6px 8px;text-align:center;font-weight:600;display:flex;align-items:center;justify-content:center">{_e(st)}</div>'
        if i < len(steps) - 1: h += '<div style="flex:0 0 auto;align-self:center;font-weight:800;color:#444">→</div>'
    return _wrap(f'<div style="display:flex;flex-wrap:wrap;gap:6px;align-items:stretch">{h}</div>', W)


def concept(center, branches, W=520, fs=None):
    cols = ['#5b8def', '#ef7b6b', '#4dbb8a', '#b07be0', '#f0a83a', '#4aa8c9']
    h = f'<div style="text-align:center;margin-bottom:8px"><span style="display:inline-block;background:{NAVY};color:#fff;font-weight:800;font-size:17px;border-radius:14px;padding:6px 18px">{_e(center)}</span></div>'
    h += '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:8px">'
    for i, (nm, d) in enumerate(branches):
        c = cols[i % 6]
        h += f'<div style="border:2px solid {c};border-radius:10px;background:#fff;overflow:hidden"><div style="background:{c};color:#fff;font-weight:800;text-align:center;padding:2px 6px">{_e(nm)}</div><div style="padding:5px 8px">{_e(d)}</div></div>'
    return _frame(h + '</div>', '#fffdf7', '#e6dfcc', W)


def hbars(items, title=None, unit='%', W=540, fs=None, vmax=None):
    vmax = vmax or max(v for _, v in items) * 1.15
    h = f'<div style="text-align:center;font-weight:800;color:{NAVY};font-size:17px;margin-bottom:4px">{_e(title)}</div>' if title else ''
    for t, v in items:
        h += (f'<div style="margin:5px 0"><div style="font-weight:600">{_e(t)}</div><div style="display:flex;align-items:center;gap:6px">'
              f'<div style="height:16px;width:{100 * v / vmax:.1f}%;background:{BC[0]};border-radius:3px"></div><b style="white-space:nowrap">{v:g}{_e(unit)}</b></div></div>')
    return _frame(h, '#fff', '#c5cee0', W)


def bars(cats, series, unit=None, W=520, H=250, ymax=None, title=None, vals=True, colors=None):
    import math
    cl = colors or BC
    m_ = max(max(v for v in s[1] if v is not None) for s in series) * 1.12
    ymax = ymax or (math.ceil(m_ / 20) * 20 if m_ > 20 else math.ceil(m_ / 4) * 4)
    ph = 170
    h = f'<div style="text-align:center;font-weight:800;color:{NAVY};font-size:17px">{_e(title)}</div>' if title else ''
    if unit: h += f'<div style="text-align:right;font-size:14px;color:#5a6b85">{_e(unit)}</div>'
    grid = ''.join(f'<div style="position:absolute;left:0;right:0;bottom:{100 * k / 4}%;border-top:1px solid #e3e8f1"><span style="position:absolute;left:-34px;top:-10px;width:30px;text-align:right;font-size:13px;color:#5a6b85">{ymax * k / 4:g}</span></div>' for k in range(5))
    groups = ''
    for i, c in enumerate(cats):
        bs = ''
        for j, (nm, vs) in enumerate(series):
            v = vs[i]
            if v is None: bs += '<div style="flex:1"></div>'; continue
            bs += (f'<div style="flex:1;max-width:34px;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;height:100%">'
                   + (f'<div style="font-size:13px;font-weight:700;line-height:1.2">{v:g}</div>' if vals else '')
                   + f'<div style="width:100%;height:{100 * v / ymax:.1f}%;background:{cl[j % len(cl)]};border-radius:2px 2px 0 0"></div></div>')
        groups += f'<div style="flex:1;display:flex;justify-content:center;gap:2px;height:100%;padding:0 3px">{bs}</div>'
    labels = ''.join(f'<div style="flex:1;text-align:center;font-weight:700;font-size:14px;line-height:1.25">{_e(c)}</div>' for c in cats)
    h += (f'<div style="position:relative;margin-left:36px;height:{ph}px;border-left:1.5px solid {INK};border-bottom:1.5px solid {INK}">{grid}'
          f'<div style="position:absolute;inset:0;display:flex;align-items:flex-end">{groups}</div></div>'
          f'<div style="display:flex;margin-left:36px;margin-top:3px">{labels}</div>')
    if len(series) > 1 or series[0][0]:
        h += '<div style="display:flex;flex-wrap:wrap;gap:4px 12px;margin-top:4px;font-size:14px">' + ''.join(f'<span><i style="display:inline-block;width:12px;height:12px;background:{cl[j % len(cl)]};border-radius:2px;margin-right:4px"></i>{_e(nm)}</span>' for j, (nm, _) in enumerate(series)) + '</div>'
    return _frame(h, '#fff', '#c5cee0', W)
