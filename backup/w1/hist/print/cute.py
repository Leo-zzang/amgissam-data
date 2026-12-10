# 귀여운 SVG 일러스트 부품 (viewBox 0 0 100 100)
SK='#ffd9b8'; INK='#3b2f2f'
def eyes(mood='smile',patch=False):
    s=''
    if mood=='angry':
        s+=f'<path d="M-8,-3 l5,2 M8,-3 l-5,2" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/>'
    if mood=='sad':
        s+=f'<path d="M-8,-1 l5,-2 M8,-1 l-5,-2" stroke="{INK}" stroke-width="1.3" stroke-linecap="round"/>'
    s+=f'<circle cx="-5" cy="1" r="1.9" fill="{INK}"/>'
    s+= (f'<ellipse cx="5" cy="1" rx="3.6" ry="3" fill="#222"/><path d="M1.6,0 L-9,-6 M8.4,0 L12,-4" stroke="#222" stroke-width="1"/>' if patch else f'<circle cx="5" cy="1" r="1.9" fill="{INK}"/>')
    s+=f'<ellipse cx="-8.5" cy="5" rx="2.6" ry="1.5" fill="#ff9e9e" opacity=".7"/><ellipse cx="8.5" cy="5" rx="2.6" ry="1.5" fill="#ff9e9e" opacity=".7"/>'
    if mood=='smile': s+=f'<path d="M-3,6 Q0,9 3,6" stroke="{INK}" stroke-width="1.3" fill="none" stroke-linecap="round"/>'
    elif mood=='open': s+=f'<ellipse cx="0" cy="7" rx="2.6" ry="2.2" fill="#c0392b"/>'
    elif mood in('angry','sad'): s+=f'<path d="M-3,8 Q0,5.5 3,8" stroke="{INK}" stroke-width="1.3" fill="none" stroke-linecap="round"/>'
    return s
def hair(t,col='#2b2222'):
    if t=='cave': return f'<path d="M-14,-2 Q-16,-14 -6,-16 Q0,-20 6,-16 Q16,-14 14,-2 L12,-6 L10,-1 L7,-8 L3,-3 L0,-9 L-3,-3 L-7,-8 L-10,-1 L-12,-6 Z" fill="#6b4226"/>'
    if t=='top': return f'<path d="M-14,-1 Q-15,-15 0,-15 Q15,-15 14,-1 Q10,-9 0,-9 Q-10,-9 -14,-1Z" fill="{col}"/><circle cx="0" cy="-17" r="4" fill="{col}"/>'
    if t=='bun': return f'<path d="M-14,2 Q-16,-15 0,-15 Q16,-15 14,2 Q11,-8 0,-8 Q-11,-8 -14,2Z" fill="{col}"/><circle cx="0" cy="-17" r="5.5" fill="{col}"/><rect x="-7" y="-18" width="14" height="2" rx="1" fill="#e0b84a"/>'
    if t=='bald': return ''
    if t=='white': return f'<path d="M-14,-1 Q-15,-15 0,-15 Q15,-15 14,-1 Q10,-9 0,-9 Q-10,-9 -14,-1Z" fill="#eee"/><circle cx="0" cy="-17" r="4" fill="#eee"/>'
    return f'<path d="M-14,-1 Q-15,-15 0,-15 Q15,-15 14,-1 Q10,-9 0,-9 Q-10,-9 -14,-1Z" fill="{col}"/>'
def hat(t):
    if t=='ikseon':  # 익선관
        return '<path d="M-12,-8 Q-12,-20 0,-20 Q12,-20 12,-8 Z" fill="#1f1f2e"/><ellipse cx="-7" cy="-22" rx="5" ry="2.6" transform="rotate(-25 -7 -22)" fill="#1f1f2e"/><ellipse cx="7" cy="-22" rx="5" ry="2.6" transform="rotate(25 7 -22)" fill="#1f1f2e"/><rect x="-6" y="-26" width="12" height="8" rx="4" fill="#1f1f2e"/><rect x="-12.5" y="-10" width="25" height="3" fill="#3b3b55"/>'
    if t=='gat':
        return '<ellipse cx="0" cy="-10" rx="21" ry="3.2" fill="#222" opacity=".85"/><path d="M-8,-10 L-7,-22 Q0,-24 7,-22 L8,-10Z" fill="#222" opacity=".85"/><path d="M-10,-9 Q-14,4 -10,12 M10,-9 Q14,4 10,12" stroke="#7a5" stroke-width="0" fill="none"/>'
    if t=='helmet':
        return '<path d="M-15,-2 Q-16,-20 0,-20 Q16,-20 15,-2 L11,-5 Q0,-9 -11,-5Z" fill="#8d99ae"/><path d="M-15,-2 L-17,6 L-12,4Z M15,-2 L17,6 L12,4Z" fill="#6c7a91"/><rect x="-1.5" y="-27" width="3" height="8" fill="#b8860b"/><path d="M0,-27 Q8,-34 6,-24" fill="#e63946"/>'
    if t=='gold':  # 신라 금관
        return '<rect x="-13" y="-12" width="26" height="5" fill="#f4c430" stroke="#b8860b" stroke-width=".8"/><path d="M-10,-12 V-24 M-10,-18 H-6 M-10,-21 H-6 M0,-12 V-27 M0,-17 H4 M0,-21 H-4 M0,-24 H4 M10,-12 V-24 M10,-18 H6 M10,-21 H6" stroke="#f4c430" stroke-width="2.4" stroke-linecap="round"/><circle cx="-6" cy="-9" r="1.2" fill="#2a9d8f"/><circle cx="6" cy="-9" r="1.2" fill="#2a9d8f"/>'
    if t=='crown':  # 고구려·백제 왕관
        return '<path d="M-12,-9 L-12,-20 L-6,-14 L0,-23 L6,-14 L12,-20 L12,-9Z" fill="#f4c430" stroke="#b8860b" stroke-width=".8"/><circle cx="0" cy="-15" r="1.8" fill="#e63946"/>'
    if t=='band':
        return '<rect x="-14" y="-9" width="28" height="4" rx="2" fill="#e63946"/>'
    if t=='monk': return ''
    if t=='western':
        return '<path d="M-12,-8 L-10,-20 L10,-20 L12,-8Z" fill="#1d3557"/><ellipse cx="0" cy="-8" rx="16" ry="2.5" fill="#1d3557"/>'
    return ''
def beard(t):
    if t=='long': return f'<path d="M-8,7 Q0,26 8,7 Q0,12 -8,7Z" fill="#3b2f2f"/>'
    if t=='white': return '<path d="M-8,7 Q0,26 8,7 Q0,12 -8,7Z" fill="#eee" stroke="#ccc" stroke-width=".6"/>'
    if t=='mus': return '<path d="M-6,5 Q-3,3 0,5 Q3,3 6,5" stroke="#3b2f2f" stroke-width="1.6" fill="none"/>'
    return ''
def body(t,col):
    if t=='fur':
        return ('<path d="M-12,12 L12,12 L14,32 L10,29 L7,33 L3,29 L0,33 L-3,29 L-7,33 L-10,29 L-14,32Z" fill="#c68642"/>'
                '<circle cx="-5" cy="19" r="1.8" fill="#8b5a2b"/><circle cx="5" cy="24" r="1.8" fill="#8b5a2b"/><circle cx="-2" cy="27" r="1.4" fill="#8b5a2b"/>'
                '<path d="M-12,12 L4,30" stroke="#8b5a2b" stroke-width="2"/>')
    if t=='robe':  # 곤룡포
        return (f'<path d="M-12,12 Q0,9 12,12 L15,35 L-15,35Z" fill="{col}"/><circle cx="0" cy="22" r="5" fill="#f4c430"/><path d="M-2,22 h4 M0,20 v4" stroke="#b8860b" stroke-width="1"/>'
                '<rect x="-14" y="28" width="28" height="2.4" fill="#2b2222"/>')
    if t=='armor':
        return (f'<path d="M-12,12 Q0,9 12,12 L14,34 L-14,34Z" fill="{col}"/>'
                '<path d="M-12,18 H12 M-13,23 H13 M-13,28 H13" stroke="#00000033" stroke-width="1.4"/><path d="M-8,12 V34 M0,12 V34 M8,12 V34" stroke="#ffffff33" stroke-width="1"/>')
    if t=='monk':
        return (f'<path d="M-12,12 Q0,9 12,12 L15,35 L-15,35Z" fill="#9c6644"/><path d="M-12,12 L10,35" stroke="#e76f51" stroke-width="5"/>')
    if t=='suit':
        return (f'<path d="M-12,12 Q0,9 12,12 L13,35 L-13,35Z" fill="{col}"/><path d="M0,12 V35" stroke="#f4c430" stroke-width="1.2"/><circle cx="0" cy="18" r="1" fill="#f4c430"/><circle cx="0" cy="24" r="1" fill="#f4c430"/>')
    # hanbok
    return (f'<path d="M-12,12 Q0,9 12,12 L15,35 L-15,35Z" fill="{col}"/><path d="M-5,12 L4,22 M5,12 L-2,19" stroke="#fff" stroke-width="2"/>'
            f'<path d="M2,20 q6,2 4,8" stroke="#e63946" stroke-width="1.6" fill="none"/>')
def prop(t):
    if t=='axe': return '<path d="M15,30 L22,6" stroke="#8b5a2b" stroke-width="3" stroke-linecap="round"/><path d="M18,4 Q28,2 27,12 Q22,12 19,10Z" fill="#9e9e9e" stroke="#666" stroke-width=".8"/>'
    if t=='spear': return '<path d="M16,36 L16,-14" stroke="#8b5a2b" stroke-width="2.4"/><path d="M16,-24 L20,-12 L12,-12Z" fill="#adb5bd" stroke="#666" stroke-width=".8"/><path d="M12,-11 h8" stroke="#e63946" stroke-width="2"/>'
    if t=='sword': return '<path d="M15,24 L27,-6" stroke="#ced4da" stroke-width="3.4" stroke-linecap="round"/><path d="M12,22 L19,26" stroke="#b8860b" stroke-width="3"/><path d="M14,27 L12,31" stroke="#6b4226" stroke-width="3"/>'
    if t=='dagger': return '<path d="M15,24 L22,4" stroke="#cd7f32" stroke-width="4" stroke-linecap="round"/><path d="M12,23 L18,26" stroke="#8b5a2b" stroke-width="2.6"/>'
    if t=='bow': return '<path d="M18,-6 Q30,14 18,34" stroke="#8b5a2b" stroke-width="2.4" fill="none"/><path d="M18,-6 L18,34" stroke="#ddd" stroke-width=".8"/><path d="M8,14 L28,14" stroke="#6b4226" stroke-width="1.6"/><path d="M28,14 l-4,-2.5 v5Z" fill="#666"/>'
    if t=='scroll': return '<rect x="11" y="14" width="16" height="20" rx="2" fill="#fff8e1" stroke="#c9a227" stroke-width="1"/><rect x="9" y="12" width="20" height="3.4" rx="1.7" fill="#8b5a2b"/><rect x="9" y="33" width="20" height="3.4" rx="1.7" fill="#8b5a2b"/><path d="M14,19 h10 M14,23 h10 M14,27 h7" stroke="#555" stroke-width="1"/>'
    if t=='book': return '<rect x="10" y="14" width="18" height="22" rx="1.6" fill="#1d4e89"/><rect x="12" y="17" width="14" height="9" fill="#fff8e1"/><text x="19" y="24.3" font-size="6.5" text-anchor="middle" fill="#333" font-weight="700">ㄱㄴ</text>'
    if t=='law': return '<rect x="10" y="14" width="18" height="22" rx="1.6" fill="#7b2d26"/><rect x="12" y="17" width="14" height="10" fill="#fff8e1"/><text x="19" y="25.2" font-size="7.5" text-anchor="middle" fill="#7b2d26" font-weight="700">法</text>'
    if t=='flag': return '<path d="M16,36 L16,-16" stroke="#6b4226" stroke-width="2.2"/><path d="M16,-16 L34,-10 L16,-3Z" fill="#e63946"/>'
    if t=='flagb': return '<path d="M16,36 L16,-16" stroke="#6b4226" stroke-width="2.2"/><path d="M16,-16 L34,-10 L16,-3Z" fill="#3d7fc4"/>'
    if t=='torch': return '<path d="M16,34 L20,6" stroke="#8b5a2b" stroke-width="3" stroke-linecap="round"/><path d="M20,6 Q14,-2 20,-10 Q22,-4 25,-6 Q28,2 20,6Z" fill="#ff7b00"/><path d="M20,4 Q17,-1 20,-5 Q23,0 20,4Z" fill="#ffd60a"/>'
    if t=='pot': return '<path d="M10,14 Q8,30 19,36 Q30,30 28,14Z" fill="#b5651d"/><path d="M11,18 l3,3 l3,-3 l3,3 l3,-3 l3,3 M10.5,24 l3,3 l3,-3 l3,3 l3,-3 l3,3" stroke="#6b3a12" stroke-width=".9" fill="none"/><ellipse cx="19" cy="14" rx="9" ry="2" fill="#8b4513"/>'
    if t=='rice': return '<path d="M18,36 L18,8" stroke="#6a994e" stroke-width="2"/><g fill="#e9c46a"><ellipse cx="15" cy="10" rx="2" ry="3.4"/><ellipse cx="21" cy="12" rx="2" ry="3.4"/><ellipse cx="15" cy="16" rx="2" ry="3.4"/><ellipse cx="21" cy="18" rx="2" ry="3.4"/><ellipse cx="18" cy="5" rx="2" ry="3.4"/></g>'
    if t=='lotus': return '<g transform="translate(19,16)"><path d="M0,6 Q-9,0 -6,-6 Q-2,-2 0,-8 Q2,-2 6,-6 Q9,0 0,6Z" fill="#ffafcc" stroke="#e5989b" stroke-width=".8"/><path d="M0,6 V20" stroke="#6a994e" stroke-width="2"/></g>'
    if t=='hopae': return '<rect x="11" y="12" width="12" height="22" rx="5" fill="#deb887" stroke="#8b5a2b" stroke-width="1.2"/><text x="17" y="26" font-size="7" text-anchor="middle" fill="#5a3a1a" font-weight="700">牌</text><path d="M17,12 V6" stroke="#e63946" stroke-width="1.4"/>'
    if t=='scale': return '<path d="M20,36 V4 M8,8 H32" stroke="#b8860b" stroke-width="2"/><path d="M8,8 L4,18 H12Z M32,8 L28,18 H36Z" fill="#f4c430" stroke="#b8860b" stroke-width=".8"/>'
    if t=='sickle': return '<path d="M15,34 L19,18" stroke="#8b5a2b" stroke-width="3" stroke-linecap="round"/><path d="M19,18 Q16,4 28,6 Q22,9 21,19Z" fill="#adb5bd" stroke="#666" stroke-width=".8"/>'
    if t=='hammer': return '<path d="M15,34 L21,10" stroke="#8b5a2b" stroke-width="3" stroke-linecap="round"/><rect x="15" y="3" width="14" height="8" rx="1.5" transform="rotate(14 22 7)" fill="#6c757d"/>'
    if t=='bowl': return '<path d="M8,18 Q19,34 30,18Z" fill="#f1faee" stroke="#999" stroke-width="1"/><g fill="#8d6e63"><circle cx="14" cy="17" r="1.4"/><circle cx="19" cy="16" r="1.2"/><circle cx="24" cy="17" r="1.4"/></g><path d="M12,16 Q19,12 26,16" fill="#fff"/>'
    if t=='brush': return '<path d="M15,32 L24,6" stroke="#6b4226" stroke-width="2.6" stroke-linecap="round"/><path d="M24,6 L26,0 L28,6Z" fill="#222"/>'
    if t=='speech': return '<path d="M14,-22 h22 a4,4 0 0 1 4,4 v10 a4,4 0 0 1 -4,4 h-14 l-5,5 v-5 h-3 a4,4 0 0 1 -4,-4 v-10 a4,4 0 0 1 4,-4z" fill="#fff" stroke="#555" stroke-width="1"/><text x="25" y="-10.5" font-size="7" text-anchor="middle" fill="#333" font-weight="700">고구려!</text>'
    if t=='fist': return '<circle cx="16" cy="-2" r="5" fill="'+SK+'" stroke="#c98" stroke-width=".8"/><path d="M14,4 L13,12" stroke="'+SK+'" stroke-width="5"/>'
    return ''
def person(x,y,s=1,skin=SK,hr='top',hc='#2b2222',ht='',bd='',bt='hanbok',bc='#4a7fb5',pr='',mood='smile',patch=False,flip=False):
    tf=f'translate({x},{y}) scale({-s if flip else s},{s})'
    legs=f'<rect x="-8" y="33" width="6" height="7" rx="2" fill="#5c4033"/><rect x="2" y="33" width="6" height="7" rx="2" fill="#5c4033"/>' if bt not in('robe','monk') else '<ellipse cx="-5" cy="37" rx="4" ry="2.4" fill="#222"/><ellipse cx="5" cy="37" rx="4" ry="2.4" fill="#222"/>'
    arms=f'<circle cx="-14" cy="24" r="3.4" fill="{skin}"/><circle cx="14" cy="24" r="3.4" fill="{skin}"/>'
    return (f'<g transform="{tf}">{legs}{body(bt,bc)}{arms}{prop(pr)}'
            f'<circle cx="0" cy="0" r="14" fill="{skin}" stroke="#e0a98a" stroke-width=".8"/>{hair(hr,hc)}{eyes(mood,patch)}{beard(bd)}{hat(ht)}</g>')
def horse(x,y,s=1,col='#c8a27a',flip=False):
    tf=f'translate({x},{y}) scale({-s if flip else s},{s})'
    return (f'<g transform="{tf}"><path d="M-20,0 Q-22,-10 -10,-10 L14,-10 Q20,-10 20,-2 L20,4 Q20,10 12,10 L-14,10 Q-22,10 -20,0Z" fill="{col}"/>'
            f'<rect x="-16" y="8" width="5" height="12" rx="2" fill="{col}"/><rect x="-6" y="8" width="5" height="12" rx="2" fill="{col}"/><rect x="6" y="8" width="5" height="12" rx="2" fill="{col}"/><rect x="14" y="8" width="5" height="12" rx="2" fill="{col}"/>'
            f'<path d="M14,-8 L22,-26 Q30,-30 34,-22 L32,-16 Q26,-14 24,-10Z" fill="{col}"/><circle cx="28" cy="-22" r="1.6" fill="#222"/><path d="M20,-26 Q14,-22 16,-12" stroke="#5c3a1e" stroke-width="3" fill="none"/>'
            f'<path d="M-20,-4 Q-30,0 -27,12" stroke="#5c3a1e" stroke-width="3" fill="none"/><rect x="-6" y="-13" width="14" height="5" rx="2" fill="#e63946"/></g>')
def rider(x,y,s=1,flip=False,hcol='#c8a27a',**p):
    # 말 위에 사람
    return horse(x,y+16*s,s*0.95,hcol,flip)+person(x+(-2 if not flip else 2)*s,y-18*s,s*0.72,flip=flip,**p)
def ship(x,y,s=1,hull='#8b5a2b',sail='#fff',flag='#e63946',flip=False,smoke=False):
    tf=f'translate({x},{y}) scale({-s if flip else s},{s})'
    sm='<g fill="#999" opacity=".7"><circle cx="-4" cy="-34" r="5"/><circle cx="2" cy="-40" r="6"/><circle cx="10" cy="-44" r="5"/></g><rect x="-6" y="-28" width="5" height="16" fill="#444"/>' if smoke else ''
    return (f'<g transform="{tf}">{sm}<path d="M-26,0 L26,0 L18,12 L-18,12Z" fill="{hull}"/><path d="M0,0 V-30" stroke="#5c3a1e" stroke-width="2"/>'
            f'<path d="M2,-28 Q18,-16 2,-4Z" fill="{sail}" stroke="#ccc" stroke-width=".8"/><path d="M-2,-26 Q-16,-16 -2,-6Z" fill="{sail}" stroke="#ccc" stroke-width=".8"/><path d="M0,-30 L10,-33 L0,-36Z" fill="{flag}"/>'
            f'<circle cx="-14" cy="5" r="1.8" fill="#ffd166"/><circle cx="-6" cy="5" r="1.8" fill="#ffd166"/><circle cx="2" cy="5" r="1.8" fill="#ffd166"/><circle cx="10" cy="5" r="1.8" fill="#ffd166"/></g>')
def waves(y=86,col='#74c0fc'):
    return f'<path d="M6,{y} q6,-5 11,0 t11,0 t11,0 t11,0 t11,0 t11,0 t11,0 t11,0 Q94,{y+8} 88,96 Q50,102 12,96 Q6,{y+8} 6,{y}Z" fill="{col}" opacity=".85"/>'
def ground(col='#b7e4a5'): return f'<ellipse cx="50" cy="92" rx="48" ry="9" fill="{col}"/>'
def castle(x,y,s=1,col='#e9d8a6',roof='#bc4749'):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-18" y="-6" width="36" height="20" fill="{col}" stroke="#a68a64" stroke-width="1"/>'
            f'<path d="M-18,-6 v-5 h6 v5 h6 v-5 h6 v5 h6 v-5 h6 v5 h6 v-5 h6 v5" fill="{col}" stroke="#a68a64" stroke-width="1"/><path d="M-6,14 v-9 a6,6 0 0 1 12,0 v9Z" fill="#6b4226"/>'
            f'<path d="M-12,-11 L0,-24 L12,-11Z" fill="{roof}"/><rect x="-8" y="-11" width="16" height="5" fill="{col}"/></g>')
def palace(x,y,s=1,roof='#2b4c7e'):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-20" y="0" width="40" height="14" fill="#c1121f"/><rect x="-24" y="14" width="48" height="4" fill="#ddd"/>'
            f'<path d="M-28,2 Q0,-6 28,2 L22,-8 Q0,-14 -22,-8Z" fill="{roof}"/><path d="M-28,2 q-3,-2 -2,-6 M28,2 q3,-2 2,-6" stroke="{roof}" stroke-width="2" fill="none"/>'
            f'<rect x="-14" y="3" width="6" height="11" fill="#7a0f16"/><rect x="-3" y="3" width="6" height="11" fill="#7a0f16"/><rect x="8" y="3" width="6" height="11" fill="#7a0f16"/></g>')
def stele(x,y,s=1,txt='碑',col='#adb5bd'):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="-8" y="-24" width="16" height="30" rx="5" fill="{col}" stroke="#6c757d" stroke-width="1"/><rect x="-11" y="6" width="22" height="5" fill="#868e96"/><text x="0" y="-5" font-size="10" text-anchor="middle" fill="#495057" font-weight="700">{txt}</text></g>'
def dolmen(x,y,s=1):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="-14" y="-10" width="7" height="18" fill="#9e9e9e" stroke="#666" stroke-width="1"/><rect x="7" y="-10" width="7" height="18" fill="#9e9e9e" stroke="#666" stroke-width="1"/><path d="M-22,-10 Q0,-20 22,-10 L20,-14 Q0,-24 -20,-14Z" fill="#bdbdbd" stroke="#666" stroke-width="1"/></g>'
def hut(x,y,s=1):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-18,8 L0,-18 L18,8Z" fill="#d4a373" stroke="#8b5a2b" stroke-width="1"/><path d="M-12,8 L0,-10 L12,8" stroke="#8b5a2b" stroke-width="1" fill="none"/><path d="M-4,8 v-8 a4,4 0 0 1 8,0 v8Z" fill="#5c3a1e"/></g>'
def boar(x,y,s=1):
    return f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="0" rx="13" ry="8" fill="#7f5539"/><ellipse cx="11" cy="2" rx="5" ry="4" fill="#9c6644"/><circle cx="14" cy="2" r="1" fill="#222"/><circle cx="9" cy="-2" r="1.2" fill="#222"/><path d="M13,5 q3,2 1,4" stroke="#fff" stroke-width="1.4" fill="none"/><rect x="-9" y="6" width="3" height="5" fill="#7f5539"/><rect x="5" y="6" width="3" height="5" fill="#7f5539"/><path d="M-6,-8 l2,-3 l2,3 l2,-3 l2,3" stroke="#5c3a1e" stroke-width="1.2" fill="none"/></g>'
def bear(x,y,s=1):
    return f'<g transform="translate({x},{y}) scale({s})"><circle cx="-10" cy="-11" r="5" fill="#8b5a2b"/><circle cx="10" cy="-11" r="5" fill="#8b5a2b"/><circle cx="0" cy="0" r="14" fill="#8b5a2b"/><ellipse cx="0" cy="5" rx="7" ry="5" fill="#d4a373"/><circle cx="0" cy="2.5" r="2" fill="#222"/><circle cx="-5" cy="-3" r="1.6" fill="#222"/><circle cx="5" cy="-3" r="1.6" fill="#222"/><ellipse cx="-9" cy="3" rx="2.4" ry="1.4" fill="#ff9e9e" opacity=".7"/><ellipse cx="9" cy="3" rx="2.4" ry="1.4" fill="#ff9e9e" opacity=".7"/></g>'
def tiger(x,y,s=1):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-12,-8 l-2,-8 l7,4Z M12,-8 l2,-8 l-7,4Z" fill="#f4a261"/><circle cx="0" cy="0" r="13" fill="#f4a261"/><path d="M0,-13 v5 M-5,-12 v4 M5,-12 v4 M-13,0 h5 M13,0 h-5 M-12,5 h4 M12,5 h-4" stroke="#222" stroke-width="1.6"/><ellipse cx="0" cy="5" rx="6" ry="4" fill="#fff"/><circle cx="0" cy="3" r="1.6" fill="#222"/><circle cx="-5" cy="-2" r="1.5" fill="#222"/><circle cx="5" cy="-2" r="1.5" fill="#222"/></g>'
def turtleship(x,y,s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-28,4 L26,4 L18,14 L-20,14Z" fill="#8b5a2b"/><path d="M-24,4 Q0,-22 24,4Z" fill="#6a994e" stroke="#386641" stroke-width="1"/>'
            f'<g stroke="#386641" stroke-width="1" fill="none"><path d="M-14,-2 l3,-4 l3,4 M-4,-6 l3,-4 l3,4 M6,-4 l3,-4 l3,4"/></g><path d="M24,2 Q34,-6 36,2 Q34,8 26,8Z" fill="#e9c46a" stroke="#b8860b" stroke-width="1"/><circle cx="32" cy="0" r="1.2" fill="#222"/><path d="M33,4 h4" stroke="#e63946" stroke-width="1.4"/>'
            f'<g fill="#ffd166"><circle cx="-14" cy="9" r="1.6"/><circle cx="-6" cy="9" r="1.6"/><circle cx="2" cy="9" r="1.6"/><circle cx="10" cy="9" r="1.6"/></g></g>')
def mountain(x,y,s=1,snow=True):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-30,10 L-6,-22 L4,-10 L12,-20 L32,10Z" fill="#8fbf8a"/>'+('<path d="M-6,-22 L-12,-14 L-6,-12 L-2,-16Z M12,-20 L8,-14 L14,-13Z" fill="#fff"/>' if snow else '')+'</g>'
def sprout(x,y,s=1): return f'<g transform="translate({x},{y}) scale({s})"><path d="M0,10 V-4" stroke="#386641" stroke-width="2"/><path d="M0,-2 Q-10,-6 -10,-14 Q-2,-12 0,-2Z M0,-4 Q10,-10 12,-16 Q2,-16 0,-4Z" fill="#6a994e"/></g>'
def chain(x,y,s=1): return f'<g transform="translate({x},{y}) scale({s})" fill="none" stroke="#868e96" stroke-width="2.4"><ellipse cx="-9" cy="0" rx="5" ry="3.4"/><ellipse cx="0" cy="0" rx="5" ry="3.4" transform="rotate(30)"/><path d="M8,-2 l6,-4 M8,2 l6,4" stroke="#f4c430"/></g>'
def bags(x,y,s=1): return f'<g transform="translate({x},{y}) scale({s})">'+''.join(f'<g transform="translate({dx},{dy})"><path d="M-8,8 Q-10,-6 -4,-8 L4,-8 Q10,-6 8,8Z" fill="#f1e3c8" stroke="#b08968" stroke-width="1"/><path d="M-4,-8 l4,-3 l4,3" stroke="#b08968" stroke-width="1.2" fill="none"/><text x="0" y="4" font-size="7" text-anchor="middle" fill="#7f5539" font-weight="700">米</text></g>' for dx,dy in [(-9,4),(9,4),(0,-8)])+'</g>'
def snow(): return ''.join(f'<circle cx="{x}" cy="{y}" r="1.8" fill="#fff" stroke="#cde" stroke-width=".5"/>' for x,y in [(12,14),(28,30),(78,12),(88,34),(62,22),(20,52),(84,58)])
def fire(x,y,s=1): return f'<g transform="translate({x},{y}) scale({s})"><path d="M0,10 Q-12,0 -4,-14 Q-2,-6 2,-8 Q0,-18 8,-22 Q6,-10 12,-4 Q14,6 0,10Z" fill="#ff7b00"/><path d="M0,8 Q-5,2 -1,-5 Q1,0 3,-1 Q6,4 0,8Z" fill="#ffd60a"/></g>'
def drum(x,y,s=1): return f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="-8" rx="12" ry="4" fill="#f1e3c8" stroke="#7f5539" stroke-width="1.2"/><path d="M-12,-8 V8 Q0,14 12,8 V-8" fill="#c1121f" stroke="#7f5539" stroke-width="1.2"/><path d="M-12,0 Q0,6 12,0" stroke="#f4c430" stroke-width="1.4" fill="none"/></g>'
def envelope(x,y,s=1): return f'<g transform="translate({x},{y}) scale({s})"><rect x="-12" y="-8" width="24" height="16" rx="2" fill="#fff" stroke="#e63946" stroke-width="1.4"/><path d="M-12,-8 L0,2 L12,-8" stroke="#e63946" stroke-width="1.4" fill="none"/></g>'
def scroll2(x,y,s=1,txt='約'): return f'<g transform="translate({x},{y}) scale({s})"><rect x="-10" y="-12" width="20" height="24" fill="#fff8e1" stroke="#c9a227" stroke-width="1"/><rect x="-12" y="-14" width="24" height="3.4" rx="1.7" fill="#8b5a2b"/><rect x="-12" y="11" width="24" height="3.4" rx="1.7" fill="#8b5a2b"/><text x="0" y="4" font-size="11" text-anchor="middle" fill="#7b2d26" font-weight="700">{txt}</text></g>'
def arrowU(x,y,s=1): return f'<g transform="translate({x},{y}) scale({s})"><path d="M10,10 V-6 A8,8 0 0 0 -6,-6 V6" stroke="#e63946" stroke-width="3.4" fill="none" stroke-linecap="round"/><path d="M-12,4 L-6,12 L0,4Z" fill="#e63946"/></g>'
def island(x,y,s=1): return f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="6" rx="24" ry="7" fill="#e9c46a"/><path d="M-20,6 Q-10,-12 0,-8 Q10,-14 20,6Z" fill="#6a994e"/></g>'
def swirl(x,y,s=1): return f'<g transform="translate({x},{y}) scale({s})"><path d="M0,0 m-12,0 a12,12 0 1,0 24,0 a9,9 0 1,0 -18,0 a6,6 0 1,0 12,0" stroke="#74c0fc" stroke-width="3" fill="none"/></g>'
def sun(x,y,s=1,t='天'): return f'<g transform="translate({x},{y}) scale({s})"><g stroke="#ffb703" stroke-width="2.4">'+''.join(f'<path d="M0,0 L0,-16" transform="rotate({a})"/>' for a in range(0,360,45))+f'</g><circle r="10" fill="#ffd166"/><text y="4" font-size="10" text-anchor="middle" fill="#9c6644" font-weight="700">{t}</text></g>'
def star(x,y,s=1,c='#ffd166'): return f'<path transform="translate({x},{y}) scale({s})" d="M0,-6 L1.8,-1.8 L6,-1.8 L2.6,1 L3.8,5.6 L0,3 L-3.8,5.6 L-2.6,1 L-6,-1.8 L-1.8,-1.8Z" fill="{c}"/>'
def svg(inner,bg='#fff',circle=False):
    if circle: return f'<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><defs><clipPath id="cc"><circle cx="50" cy="50" r="50"/></clipPath></defs><g clip-path="url(#cc)"><rect width="100" height="100" fill="{bg}"/>{inner}</g></svg>'
    return f'<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg" overflow="visible"><defs><clipPath id="cr"><rect x="0" y="0" width="100" height="100" rx="14"/></clipPath></defs><g clip-path="url(#cr)">{inner}</g></svg>'
