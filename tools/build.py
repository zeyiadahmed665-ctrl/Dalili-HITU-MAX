"""Dalili build script: read data/qa.json (the direct final format) and regenerate README.md.
Run:  python -m tools.build   then   python -m tools.train
The knowledge base lives in data/qa.json — edit it directly, then re-run this script.
"""
import json
from pathlib import Path
B = Path(__file__).parent.parent
qa = json.loads((B / "data" / "qa.json").read_text(encoding="utf-8"))
cats = qa["categories"]
n = sum(len(c["items"]) for c in cats)

md = ["# Dalili — دليل جامعة حلوان التكنولوجية الدولية HITU | Helwan International Technological University Guide",
      "**Developed by unlimited team under the supervision of Mostafa Apo Soliman** — Graduation project",
      "",
      "Dalili is a smart guide for HITU. It answers questions about the university, its 7 programs,",
      "admission and documents, and the future and jobs of each program — in Arabic (Egyptian dialect)",
      "and in English, by typing or by voice.",
      "",
      "## التشغيل | Run", "```",
      "pip install -r requirements.txt",
      "python -m tools.build   # regenerate this README from data/qa.json",
      "python -m tools.train   # tune thresholds + evaluate",
      "uvicorn server:app --port 8000", "```",
      "Open http://localhost:8000 (voice works on localhost/HTTPS in Chrome/Edge) | افتح الرابط من Chrome أو Edge.",
      "",
      "## How it works | كيف يعمل",
      "1. Asks for the user's name first, then uses it. | يسأل عن الاسم أولًا.",
      "2. Language auto-detected per message (Arabic incl. Egyptian dialect, or English). | يكتشف اللغة تلقائيًا.",
      "3. Normalization + IDF-weighted retrieval + follow-up memory; below the tuned confidence threshold (data/config.json) it says it does not know instead of inventing.",
      "4. The 2+2 study system: a diploma after the first 2 years, then a Technological Bachelor's in 4 years total, subject to program rules.",
      "5. Say 'كلمني عن قسم AI' (or 'Tell me about the AI program') — the 'كلمني' prefix is stripped before matching, and a bare department name returns a full answer (study, future, jobs).",
      "6. Guided admission: ask about التقديم and the bot asks whether you are an institute or school graduate and what your score is, then lists the required papers with guidance matched to last-year indicative minimums.",
      "7. 'مين صممك؟' -> mostafa apo soliman, Lead Developer, Team Leader and Executive Supervisor of the unlimited team.",
      "",
      "## Colours | الألوان",
      "Background #0B1F2E (deep petrol slate), surface #0F2A3C, primary teal #2A9D8F, dark teal #1F7A6E, accent soft gold #E9C46A, light text #E8EEF9.",
      "",
      "## Important note | ملاحظة مهمة",
      "Fees per replies from the university's official Facebook page: 15,000 EGP/year for years 1-2 and",
      "20,000 EGP/year for years 3-4 — announced every year and may change. Admission limits are set by",
      "Tansik each year. Always confirm fees and final admission limits from Student Affairs or the official",
      "page before payment or relying on any number. | المصاريف حسب رد الصفحة الرسمية للجامعة على فيسبوك:",
      "15,000 جنيه لأول سنتين و20,000 جنيه للسنتين التالتة والرابعة، وبتتعلن كل سنة وممكن تتغير، والحدود",
      "الدنيا بيتحددها التنسيق كل سنة، فلازم تتأكد من شؤون الطلاب أو الصفحة الرسمية قبل الدفع أو الاعتماد على أي رقم.",
      "",
      f"## Knowledge base ({n} Q&A)", ""]
for c in cats:
    md += [f"### {c['icon']} {c['name']} / {c['name_en']} ({len(c['items'])})", ""]
    for it in c["items"]:
        lines = [f"**س: {it['q'][0]}**  ", f"ج: {it['a']}  "]
        # New entries are Arabic-only for now; skip the English lines for them.
        if it.get("q_en") and it.get("a_en"):
            lines += [f"**Q: {it['q_en'][0]}**  ", f"A: {it['a_en']}"]
        md += lines + [""]
(B / "README.md").write_text("\n".join(md), encoding="utf-8")
print(f"categories={len(cats)} total_items={n}")
for c in cats:
    print(f"  {c['id']}: {len(c['items'])}")
