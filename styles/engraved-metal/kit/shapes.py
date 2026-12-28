"""Turns the logo in brand.js into solid shapes for Blender: the plate and the part that gets engraved.
Two units wide, centred, y up. Works for marks made of lines and for marks made of filled shapes."""
import json, os, re
from shapely import affinity
from shapely.geometry import LineString, Polygon, box
from shapely.ops import unary_union
from svgelements import Path


def brand(path=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'brand.js')):
    s = open(path, encoding='utf-8').read()
    s = s[s.index('export default') + 14:].strip().rstrip(';')
    keep = lambda m: json.dumps(m.group(1)[1:-1].replace("\\'", "'")) if m.group(1) else ''
    s = re.sub(r"('(?:\\.|[^'\\])*')|//[^\n]*", keep, s)       # drop comments, use double quotes
    s = re.sub(r'([{,]\s*)([a-z]\w*)\s*:', r'\1"\2":', s)       # quote the keys
    return json.loads(re.sub(r',(\s*[}\]])', r'\1', s))


def points(sub, n=24):
    out = []
    for g in sub:
        k = type(g).__name__
        if k in ('Move', 'Line', 'Close'):
            if g.end is not None: out.append((g.end.x, g.end.y))
        else: out += [(g.point(i / n).x, g.point(i / n).y) for i in range(1, n + 1)]
    return out


def load(parts=False):
    b = brand()
    r = min(b['corner'], 31.99)
    tile = box(r, r, 64 - r, 64 - r).buffer(r, quad_segs=32)
    if b['lines']:
        def one(a):
            shut = len(a) > 2 and a[0] == a[-1]                 # a closed line gets a round join at its start too
            return LineString(a + ([a[1]] if shut else [])).buffer(b['width'] / 2, quad_segs=16)
        each = [one(a) for a in b['lines']]
    else:
        each = []
        for d in b['shapes']:
            q = None
            for sub in Path(d).as_subpaths():
                p = points(Path(sub))
                if len(p) > 2: p = Polygon(p).buffer(0); q = p if q is None else q.symmetric_difference(p)
            each.append(q)
    f = lambda g: affinity.affine_transform(g, [1 / 32, 0, 0, -1 / 32, -1, 1])
    inside = tile.buffer(-.8)
    if parts:                                                   # one (shape, colour) for each colour of the mark, the last drawn on top
        if isinstance(b['mark'], str): return [(f(unary_union(each).intersection(inside)), b['mark'])]
        out = {}
        for i, g in enumerate(each):
            c = b['mark'][i % len(b['mark'])]
            for k in out: out[k] = out[k].difference(g)
            out[c] = out[c].union(g) if c in out else g
        return [(f(g.intersection(inside)), c) for c, g in out.items()]
    return f(tile), b['tile'], f(unary_union(each).intersection(inside)), b['mark']


if __name__ == '__main__':
    t, a, m, c = load(); print('plate', round(t.area, 3), a, '| mark', round(m.area, 3), c, '| valid', t.is_valid, m.is_valid)
