G5 = ['ㄱ, ㄴ', 'ㄱ, ㄷ', 'ㄴ, ㄷ', 'ㄴ, ㄹ', 'ㄷ, ㄹ']
G7 = ['ㄱ, ㄴ', 'ㄱ, ㄷ', 'ㄴ, ㄹ', 'ㄱ, ㄷ, ㄹ', 'ㄴ, ㄷ, ㄹ']
def tb(rows):
    out = ''
    for j, r in enumerate(rows):
        out += '<tr>' + ''.join(('<th>%s</th>' if (j == 0 or n == 0) else '<td>%s</td>') % c for n, c in enumerate(r)) + '</tr>'
    return '<table class="tb">' + out + '</table>'
def bogi(*xs):
    return '<div class="bogi"><b>&lt;보기&gt;</b><br>' + '<br>'.join(xs) + '</div>'
def bx(s):
    return '<div class="bx">' + s + '</div>'
