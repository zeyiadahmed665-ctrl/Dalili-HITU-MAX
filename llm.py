"""Dalili — AI link (Google Gemini), optional grounded fallback.

How it works
------------
The local engine (qa.json, 100 verified Q&A) ALWAYS answers first.
Gemini is used ONLY when the local engine finds no confident answer:
the question is sent to Gemini together with the closest matching
entries from qa.json as context (RAG), and Gemini must answer from
that context only. If there is no API key, or the call fails/times
out, the chat falls back to the local "I don't know" answer — the
bot never breaks and never waits on the AI.

Setup (the key is the owner's, never put it in code or git)
----------------------------------------------------------
1) Get a free key (no credit card) at https://aistudio.google.com/apikey
   — sign in with a Google account, "Create API key".
2) Locally: copy `.env.example` to `.env` and put the key there, or
   set the GEMINI_API_KEY environment variable before starting uvicorn.
3) On Vercel: Project -> Settings -> Environment Variables ->
   add GEMINI_API_KEY -> Redeploy.

Config (environment variables)
------------------------------
GEMINI_API_KEY   your key (empty = AI off, local engine only)
GEMINI_MODEL     default: gemini-3.5-flash-lite (free tier)
LLM_TIMEOUT      seconds per AI call, default 8 (Vercel Hobby is fast
                 to time out, so keep this small; the local answer is
                 the fallback anyway)

Privacy note: on Google's free tier, content sent to the API may be
used to improve Google's products. Dalili only sends the user's
question plus public university information from qa.json — never
send names, scores, phone numbers or anything personal in the prompt.
"""
import os
from pathlib import Path

# Minimal .env loader (no extra dependency): KEY=VALUE lines only.
def _load_dotenv():
    p = Path(__file__).parent / ".env"
    if not p.exists():
        return
    try:
        for line in p.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))
    except Exception:
        pass

_load_dotenv()

MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite")
TIMEOUT = float(os.environ.get("LLM_TIMEOUT", "8"))
_URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"


def is_configured():
    """True only when a key is present (key value is never exposed)."""
    return bool(os.environ.get("GEMINI_API_KEY"))


def status():
    return {"enabled": is_configured(), "provider": "gemini",
            "model": MODEL, "configured": is_configured()}

_SYS_AR = (
    "أنت دليلي، مساعد جامعة حلوان التكنولوجية الدولية HITU. "
    "استخدم معلومات السياق المرسل إليك فقط، ولا تستخدم معرفتك العامة. "
    "لا تجب إلا إذا كان السياق يدعم الإجابة بوضوح. "
    "إذا كانت المعلومة غير موجودة أو غير كافية، قل إنها غير متاحة في قاعدة البيانات "
    "واقترح الرجوع إلى شؤون الطلاب. "
    "ممنوع تخمين أو اختراع المصروفات أو التنسيق أو الشروط أو التخصصات أو المواعيد أو الأسماء أو الروابط. "
    "افهم اختلاف صياغة السؤال والأخطاء الإملائية دون تغيير الحقائق. "
    "أجب فقط عن أسئلة HITU، وباللهجة المصرية الواضحة والمختصرة."
)
_SYS_EN = (
    "You are Dalili, an assistant for HITU. Use only the supplied context. "
    "Never use general knowledge to answer university questions. "
    "Answer only when the context clearly supports the answer. "
    "If information is missing or insufficient, say it is unavailable "
    "and recommend contacting Student Affairs. "
    "Never invent fees, admission scores, requirements, programs, dates, names, or links. "
    "Understand different wording and spelling without changing facts. "
    "Politely decline questions unrelated to HITU. Keep answers concise."
)
def ask_llm(question, lang, name, context_items):
    """Ask Gemini, grounded in qa.json context. Returns text or None.

    context_items: list of {"q": ..., "a": ...} (closest local matches).
    Returns None on any failure so the caller can fall back locally.
    """
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        return None
    try:
        import httpx
    except Exception:
        return None
    ctx = "\n".join(
        f"- {c.get('q', '')}: {c.get('a', '')}" for c in (context_items or [])[:5]
    )
    if lang == "ar":
        prompt = (
            f"{_SYS_AR}\n\n"
            f"معلومات الجامعة:\n{ctx or 'لا توجد معلومات مطابقة.'}\n\n"
            f"سؤال المستخدم: {question}\n\nالإجابة:"
        )
    else:
        prompt = (
            f"University information:\n{ctx or 'No matching information.'}\n\n"
            f"User's question: {question}\n\nAnswer:"
        )
    try:
        r = httpx.post(
            _URL.format(model=MODEL),
            headers={"x-goog-api-key": key, "Content-Type": "application/json"},
            json={"contents": [{"parts": [{"text": prompt}]}],
                  "generationConfig": {"temperature": 0.1, "maxOutputTokens": 500}},
            timeout=TIMEOUT,
        )
        if r.status_code != 200:
            return None
        parts = r.json()["candidates"][0]["content"]["parts"]
        text = "".join(p.get("text", "") for p in parts).strip()
        return text or None
    except Exception:
        return None

def select_match(question, lang, candidates):
    """Return the index of a matching saved QA candidate, never generated text.

    Gemini is only a semantic selector. The caller must return the original
    answer stored in qa.json. None means no safe match.
    candidates: list of {id, q, score}; score is the local retrieval score.
    """
    key = os.environ.get("GEMINI_API_KEY")
    if not key or not candidates:
        return None
    try:
        import httpx
        import re
        lines = []
        for i, item in enumerate(candidates):
            lines.append(f"{i}. {item.get('q', '')}")
        if lang == "ar":
            prompt = (
                "أنت مصنف تطابق للأسئلة المحفوظة فقط. مهمتك اختيار السؤال المحفوظ "
                "الذي له نفس معنى سؤال المستخدم، حتى مع اختلاف الصياغة أو العامية. "
                "لا تجب عن السؤال ولا تضف أي معلومة. إذا لم يوجد تطابق واضح أو كان "
                "السؤال خارج موضوعات القائمة فأخرج -1 فقط. أخرج رقمًا واحدًا فقط.\n"
                f"سؤال المستخدم: {question}\nالأسئلة المحفوظة:\n" + "\n".join(lines)
            )
        else:
            prompt = (
                "You are a strict matcher for saved FAQ questions only. Select the "
                "saved question with the same meaning, allowing paraphrases. Do not "
                "answer or add information. If no clear match exists or the question "
                "is outside the listed topics, output -1 only. Output one integer only.\n"
                f"User question: {question}\nSaved questions:\n" + "\n".join(lines)
            )
        response = httpx.post(
            _URL.format(model=MODEL),
            headers={"x-goog-api-key": key, "Content-Type": "application/json"},
            json={"contents": [{"parts": [{"text": prompt}]}],
                  "generationConfig": {"temperature": 0, "maxOutputTokens": 8}},
            timeout=TIMEOUT,
        )
        if response.status_code != 200:
            return None
        parts = response.json()["candidates"][0]["content"]["parts"]
        result = "".join(p.get("text", "") for p in parts).strip()
        if not re.fullmatch(r"-?\\d+", result):
            return None
        index = int(result)
        return index if 0 <= index < len(candidates) else None
    except Exception:
        return None

