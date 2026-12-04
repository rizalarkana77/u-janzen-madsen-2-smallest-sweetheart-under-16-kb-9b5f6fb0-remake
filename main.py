import json, os, re, sys

W = re.compile(r"[^\W_]+")
M = {"happy": "yay", "sad": "hug", "tired": "nap", "anxious": "calm",
     "angry": "vent", "excited": "hype", "lonely": "alone", "bored": "game"}


def ws(s):
    return W.findall(s)


def ns(s):
    return [w for w in ws(s) if w != "I" and w[0].isupper()]


def solve(c):
    name = str(c.get("name") or "friend")
    msg = str(c.get("message") or "")
    mw = {w.lower() for w in ws(msg) if len(w) > 2}
    rec, last = [], []
    for line in c.get("history") or []:
        if not isinstance(line, str):
            continue
        if line[:6] == "user: ":
            t = line[6:]
            if mw & {w.lower() for w in ws(t)}:
                rec += [x for x in ns(t) if x not in rec]
        elif line[:11] == "companion: ":
            last = [w.lower() for w in ws(line[11:])]
    r = name + " " + M.get(str(c.get("mood") or ""), "yay")
    if rec:
        r += " " + " ".join(rec)
    while [w.lower() for w in ws(r)] == last:
        r += " again"
    rem, cur = [], ""
    for x in ns(msg):
        if cur and len(cur) + len(x) > 99:
            rem.append(cur)
            cur = x
        else:
            cur = cur + " " + x if cur else x
    if cur:
        rem.append(cur)
    return {"reply": r, "remember": rem[:10]}


def run(t):
    try:
        c = json.loads(t)
    except Exception:
        c = {}
    return json.dumps(solve(c if isinstance(c, dict) else {})) + "\n"


def main():
    g = os.environ.get
    i, o = g("MAKEFUN_INPUT_DIR", "/input"), g("MAKEFUN_OUTPUT_DIR", "/output")
    done = 0
    try:
        fs = os.listdir(i)
    except Exception:
        fs = []
    for f in fs:
        if f.endswith(".in"):
            out = run(open(os.path.join(i, f), encoding="utf-8").read())
            open(os.path.join(o, f[:-3] + ".out"), "w", encoding="utf-8").write(out)
            done = 1
    if not done:
        sys.stdout.write(run(sys.stdin.read()))


if __name__ == "__main__":
    main()
