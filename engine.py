import json, math
from pathlib import Path
import nlp, nlp_en
B = Path(__file__).parent
INTENT = {"ar": {"ازاي":"how","كيف":"how","ليه":"why","لماذا":"why","مين":"who","من":"who","امتى":"when","متى":"when","فين":"where","اين":"where","كام":"num","كم":"num"},
          "en": {"how":"how","why":"why","who":"who","whom":"who","when":"when","where":"where"}}
def intent(t, lang):
    ws = (nlp.norm(t) if lang == "ar" else t.lower()).replace("؟", " ").replace("?", " ").split()
    return next((INTENT[lang][w] for w in ws if w in INTENT[lang]), None)
def load_cfg():
    c = B / "data" / "config.json"
    return json.loads(c.read_text()) if c.exists() else {}
class Engine:
    def __init__(self, lang="ar", kb=None, threshold=None):
        self.lang = lang; self.T = nlp if lang == "ar" else nlp_en
        self.kb = kb or json.loads((B / "data" / "qa.json").read_text(encoding="utf-8"))
        self.threshold = threshold if threshold is not None else load_cfg().get("thr_" + lang, 0.5)
        qk, ak = ("q", "a") if lang == "ar" else ("q_en", "a_en")
        self.items, df = [], {}
        for cat in self.kb["categories"]:
            for it in cat["items"]:
                # New entries may be Arabic-only (no q_en/a_en yet): fall back
                # to the Arabic question/answer so the engine never crashes.
                qs = it.get(qk) or it.get("q", [])
                ans = it.get(ak) or it.get("a", "")
                qt = set(self.T.toks(" ".join(qs) + " " + (it.get("k", "") if lang == "ar" else ""))); at = set(self.T.toks(ans))
                self.items.append({"cat": cat, "it": it, "qs": qs, "ans": ans, "qt": qt, "at": at, "id": len(self.items),
                                   "vs": [set(self.T.toks(v)) for v in qs], "ints": {intent(v, lang) for v in qs} - {None}})
        for d in self.items:
            for t in d["qt"] | d["at"]: df[t] = df.get(t, 0) + 1
        self.idf = lambda t: math.log(1 + len(self.items) / (1 + df.get(t, 0)))
    def score(self, q, d, qi=None):
        m = self.T.match if hasattr(self.T, "match") else nlp.match
        tot = sum(self.idf(t) for t in q) or 1; s = 0
        for t in q:
            if any(m(t, x) for x in d["qt"]): s += self.idf(t)
            elif any(m(t, x) for x in d["at"]): s += 0.4 * self.idf(t)
        prec = max((sum(any(m(t, x) for x in v) for t in q) / len(v) for v in d["vs"] if v), default=0)
        return s / tot + ((0.2 * prec + (0.06 if qi and qi in d["ints"] else 0)) if s else 0)
    def rank(self, q, qi=None):
        return sorted(((self.score(q, d, qi), d) for d in self.items), key=lambda x: -x[0]) if q else []
    def search(self, text, last_id=None):
        q = self.T.toks(text); qi = intent(text, self.lang); ranked = self.rank(q, qi)
        prev = next((d for d in self.items if d["id"] == last_id), None)
        if prev and (not ranked or ranked[0][0] < 0.6) and len(q) <= 3:      # follow-up question
            same = sorted(((self.score(q, d, qi), d) for d in self.items if d["cat"]["id"] == prev["cat"]["id"]), key=lambda x: -x[0])
            if same and same[0][0] >= 0.3 and same[0][0] >= (ranked[0][0] if ranked else 0):
                ranked = [(max(s, self.threshold), d) for s, d in same]
        if not ranked or ranked[0][0] < self.threshold: return None, ranked[:4]
        return ranked[0], ranked[1:4]
