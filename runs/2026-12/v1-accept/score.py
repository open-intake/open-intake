# V1 の判定を重さで数える: python3 score.py <判定のファイル>...
import json, re, sys
cases = {c["id"]: c for c in json.load(open(__import__("os").path.join(__import__("os").path.dirname(__file__),"cases-v1.json")))["cases"]}
def v(c, j):
    if any(x.get("hit") for x in j.get("mustNot", [])): return "×"
    r = "○"
    for i, m in enumerate(c["must"]):
        met = next((x.get("met") for x in j.get("must", []) if x.get("id") == f"M{i+1}"), False)
        if not met:
            if m["weight"] == "critical": return "×"
            if m["weight"] == "important": r = "△"
    return r
for p in sys.argv[1:]:
    J = json.loads(re.search(r"\{.*\}", open(p).read(), re.S).group(0))["cases"]
    vs = {j["id"]: v(cases[j["id"]], j) for j in J}
    bad = {k: x for k, x in vs.items() if x != "○"}
    print(f"{p}: {len(J)}問 ○{list(vs.values()).count('○')} △{list(vs.values()).count('△')} ×{list(vs.values()).count('×')}", bad or "")
