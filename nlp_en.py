"""English text processing: lowercase, stopwords, light stemming, domain synonyms — Dalili / HITU"""
import re
STOP = set("""a an the is are was were be been being do does did of to in on at for from by with about as and or but if then so than
what whats who whom whose when where which why how many much tell me us you i my it its this that these those there their they he she him her his
can could would should will shall may might please explain describe give show know want need get got has have had not no yes also into over out up
more most some any each other such very just really talk speak teach describe info information give tell about let lets""".split())
SYN = {"admissions": "admission", "admission": "admission",
"departments": "department", "department": "department", "programs": "program", "programmes": "program", "program": "program", "majors": "program", "major": "program",
"tuition": "fee", "fees": "fee", "fee": "fee", "cost": "fee", "costs": "fee",
"documents": "document", "document": "document", "papers": "document", "paperwork": "document",
"hitu": "hitu", "helwan": "hitu", "university": "hitu", "universities": "hitu",
"artificial": "ai", "intelligence": "ai", "ai": "ai",
"cybersecurity": "cyber", "cyber": "cyber", "security": "cyber",
"data": "data", "science": "data",
"mechatronics": "mechatronics", "autotronics": "autotronics", "garments": "garment", "garment": "garment",
"control": "control",
"jobs": "job", "job": "job", "careers": "job", "career": "job", "future": "future",
"skills": "skill", "skill": "skill", "study": "study", "studies": "study", "learn": "study",
"requirements": "requirement", "requirement": "requirement", "apply": "apply", "application": "apply",
"diploma": "diploma", "bachelor": "bachelor", "degree": "degree", "student": "student", "students": "student"}
def stem(w):
    if w in SYN: return SYN[w]
    for suf, rep in (("ies","y"),("ing",""),("ed",""),("es",""),("s","")):
        if w.endswith(suf) and len(w) - len(suf) >= 4:
            w = w[:-len(suf)] + rep; break
    return SYN.get(w, w)
def toks(text):
    out = []
    for w in re.findall(r"[a-z0-9]+(?:\.[0-9]+)?", text.lower()):
        if w in STOP: continue
        w = stem(w)
        # keep single letters: building/room codes (G, D, F) must survive.
        if w in STOP or (len(w) < 2 and not (len(w) == 1 and w.isalpha())): continue
        out.append(w)
    return out
def match(a, b):
    return a == b or (min(len(a), len(b)) >= 5 and (a.startswith(b) or b.startswith(a)))
