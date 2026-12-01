"""Add the 2026-27 Year at a Glance topic TEKS to lessons in the Carnegie coordinator tool.

usage: python3 add_yag.py index.html   (edits in place; safe to run twice)

For each course topic, a TEKS the YAG lists for the topic that no lesson in that topic carries is added
to every lesson in the topic as kind "Y" (hollow diamond, "listed for the topic on the 2026-27 YAG").
Source lists: yag_2627.json (6th Advanced and 7th Advanced).
"""
import sys, json, os, re
Y = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'yag_2627.json')))
f = sys.argv[1]; s = open(f).read()
MARK = '/* yag-topic */'
if MARK in s: print('already'); sys.exit()
added = []
for k in ('g6', 'a7'):
    i = s.find("\n  %s:{key:'%s'" % (k, k))
    if i < 0: i = s.find('COURSES["%s"]=' % k)
    assert i >= 0, k
    j = s.find('"lessons": [', i); jj = s.find('"lessons":[', i)
    if j < 0 or (0 <= jj < j): j = jj; a = j + len('"lessons":')
    else: a = j + len('"lessons": ')
    assert j >= 0
    # the lessons array: find matching bracket
    depth = 0; e = a
    for e in range(a, len(s)):
        ch = s[e]
        if ch == '[': depth += 1
        elif ch == ']':
            depth -= 1
            if depth == 0: break
    lessons = json.loads(s[a:e+1])
    for mt, teks in Y[k].items():
        m, t = map(int, mt.split('.'))
        ls = [L for L in lessons if L['m'] == m and L['t'] == t]
        have = {c for L in ls for c, _ in L['marks']}
        miss = [c for c in teks if c not in have]
        for L in ls:
            for c in miss: L['marks'].append([c, 'Y'])
        if miss and ls: added.append(f"{k} M{m} T{t}: {', '.join(miss)} on {len(ls)} lessons")
    s = s[:a] + json.dumps(lessons, ensure_ascii=False, separators=(',', ':') if s[j:j+11] == '"lessons":[' else None) + s[e+1:]
def rep(old, new):
    global s
    assert old in s, old[:60]; s = s.replace(old, new, 1)
rep("const MARK_SYM={F:'●',O:'○',I:'◆'};", MARK + "\nconst MARK_SYM={F:'●',O:'○',I:'◆',Y:'◇'};")
rep("I:''},dflt:{", "I:'',Y:'Listed for the topic on the 2026-27 YAG'},dflt:{")
IW = 'TEKS listed on the IPC (Grade 7 lesson)' if 'TEKS listed on the IPC (Grade 7 lesson)' in s else 'TEKS listed for this Grade 7 lesson'
rep("I:'%s'}};" % IW, "I:'%s',Y:'Listed for the topic on the 2026-27 YAG'}};" % IW)
rep("""${ex?'<span><i class="dot I"></i>%s</span>':''}""" % IW,
    """${ex?'<span><i class="dot I"></i>%s</span>':''}${""" % IW + """DATA.lessons.some(L=>L.marks.some(m=>m[1]==='Y'))?'<span><i class="dot Y"></i>listed for the topic on the 2026-27 YAG</span>':''}""")
rep("  .mk.I{border-color:#b8c0cc;background:#f1f3f6}\n",
    "  .mk.I{border-color:#b8c0cc;background:#f1f3f6}\n  .dot.Y{border-radius:1px;transform:rotate(45deg) scale(.8);background:transparent;border:2px solid #4f5b6b}\n  .mk.Y{border-style:dashed}\n")
# sources line for both courses
for k, doc in (('g6', 'Math 6 Advanced YAG 26-27'), ('a7', '26-27 Grade 7 Advanced YAG')):
    pat = re.compile(r"(\n %s:`)" % k)
    mm = pat.search(s); assert mm, k
    note = (f"Topic TEKS from the {doc} (◇) are added to every lesson of a topic when no lesson in that topic already carries them. ")
    end = s.find('`', mm.end()); assert end > 0
    s = s[:end] + ' ' + note.strip() + s[end:]
open(f, 'w').write(s)
print('\n'.join(added))
