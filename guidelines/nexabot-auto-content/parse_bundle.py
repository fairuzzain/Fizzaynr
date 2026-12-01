"""Parse the Nexabot auto-content template library out of the page bundle as literal data (no JS execution)."""
import re, json, sys

src = open(sys.argv[1]).read()
a = src.find('let b=[{id:"ugc"')
e = src.find('defaultDuration:15}];function eo(') + len('defaultDuration:15}]')
seg = src[a + 4:e]

TOK = re.compile(r'''\s*(?:(?P<str>"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')|''' r'(?P<num>\d+(?:\.\d+)?)|(?P<spread>\.\.\.)|(?P<id>[A-Za-z_$][\w$]*)|(?P<p>[{}\[\]():,.=!?&|<>;+*/-]))')
toks = []
i = 0
while i < len(seg):
    m = TOK.match(seg, i)
    if not m or m.end() == i:
        raise SystemExit('tok fail at ' + seg[i:i + 50])
    k = m.lastgroup
    toks.append((k, m.group(k)))
    i = m.end()

env, FN = {}, {}
pos = 0


def peek(o=0):
    return toks[pos + o] if pos + o < len(toks) else (None, None)


def take(v=None):
    global pos
    t = toks[pos]
    if v is not None and t[1] != v:
        raise SystemExit(f'expected {v} got {t} near {toks[pos-5:pos+5]}')
    pos += 1
    return t


def unstr(s):
    esc = {'n': '\n', 't': '\t', 'r': '\r', '"': '"', "'": "'", '\\': '\\', '/': '/'}
    return re.sub(r'\\(x[0-9a-fA-F]{2}|u[0-9a-fA-F]{4}|.)',
                  lambda m: chr(int(m.group(1)[1:], 16)) if m.group(1)[0] in 'xu' and len(m.group(1)) > 1
                  else esc.get(m.group(1), m.group(1)), s[1:-1])


def call(f, args):
    kind = FN.get(f[1]) if isinstance(f, tuple) else None
    if kind == 'pairs':
        return [{"value": x[0], "label": x[1]} for x in args]
    if kind == 'B':
        p, l = (args + ["Story / scene idea"])[:2]
        return {**env['v']['story'], 'label': l, 'placeholder': p, 'maxLength': 160}
    if kind == 'z':
        p, l = (args + ["Main character"])[:2]
        return {**env['v']['character'], 'label': l, 'placeholder': p, 'maxLength': 60}
    raise SystemExit(f'unknown call {f}')


def expr():
    k, v = peek()
    if k == 'str':
        take(); val = unstr(v)
    elif k == 'num':
        take(); val = float(v) if '.' in v else int(v)
    elif v == '!':
        take(); val = take()[1] != '0'
    elif v == '{':
        take(); val = {}
        while peek()[1] != '}':
            if peek()[0] == 'spread':
                take(); val.update(expr())
            else:
                key = take()[1]
                key = unstr(key) if key[0] in '"\'' else key
                take(':'); val[key] = expr()
            if peek()[1] == ',':
                take()
        take('}')
    elif v == '[':
        take(); val = []
        while peek()[1] != ']':
            if peek()[0] == 'spread':
                take(); val.extend(expr())
            else:
                val.append(expr())
            if peek()[1] == ',':
                take()
        take(']')
    elif k == 'id':
        take(); val = env.get(v, ('fn', v))
    else:
        raise SystemExit(f'bad expr {peek()} near {toks[pos-6:pos+6]}')
    while True:
        if peek()[1] == '.' and peek(1)[1] == 'filter':
            # pattern: .filter(e=>"X"!==e.value)
            take(); take(); take('('); take(); take('='); take('>')
            excl = unstr(take()[1]); take('!'); take('='); take('='); take(); take('.'); take('value'); take(')')
            val = [o for o in val if o['value'] != excl]
        elif peek()[1] == '.':
            take(); val = val[take()[1]]
        elif peek()[1] == '(':
            take(); args = []
            while peek()[1] != ')':
                args.append(expr())
                if peek()[1] == ',':
                    take()
            take(')'); val = call(val, args)
        else:
            break
    return val


def skip_function():
    take('function'); take('(')
    while peek()[1] != ')':
        take()
    take(')'); take('{'); d = 1
    while d:
        t = take()[1]
        d += t == '{'
        d -= t == '}'


while pos < len(toks):
    if peek()[1] in ('let', 'var', 'const', ',', ';'):
        take(); continue
    name = take()[1]
    take('=')
    if peek()[1] == 'function':
        start = pos
        skip_function()
        body = ''.join(t[1] for t in toks[start:pos])
        FN[name] = 'pairs' if 't.map' in body else 'B' if 'story' in body else 'z' if 'character' in body else None
        if FN[name] is None:
            raise SystemExit('unknown fn ' + name + body[:200])
        env[name] = ('fn', name)
    else:
        env[name] = expr()

out = {'categories': env['b'], 'templates': env['ea']}
json.dump(out, open(sys.argv[2], 'w'), indent=2, ensure_ascii=False)
print(len(out['categories']), 'categories', len(out['templates']), 'templates')
