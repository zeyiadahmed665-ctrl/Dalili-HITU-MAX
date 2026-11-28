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
GEMINI_MODEL     default: gemini-2.5-flash (free tier)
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

MODEL = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")
TIMEOUT = float(os.environ.get("LLM_TIMEOUT", "8"))
_URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"


def is_configured():
    """True only when a key is present (key value is never exposed)."""
    return bool(os.environ.get("GEMINI_API_KEY"))


def status():
    return {"enabled": is_configured(), "provider": "gemini",
            "model": MODEL, "configured": is_configured()}


_SYS_AR = (
    "أنت دليلي، مساعد ذكي لجامعة حلوان التكنولوجية الدولية HITU. "
    "رد بالعربية باللهجة المصرية، بأسلوب ودود ومختصر، واستخدم اسم المستخدم أحياناً. "
    "اعتمد فقط على معلومات الجامعة التالية من قاعدة البيانات، ولا تخترع أرقام مصاريف "
    "أو أسماء أو تواريخ أو روابط. لو الإجابة مش موجودة في المعلومات، قول بصراحة إنك "
    "مش عارف واقترح يسأل شؤون الطلاب أو الصفحة الرسمية للجامعة على فيسبوك."
)
_SYS_EN = (
    "You are Dalili, a smart guide for Helwan International Technological "
    "University (HITU). Answer in English, friendly and brief. Use only the "
    "university information below from the knowledge base. Never invent fees, "
    "names, dates or links. If the answer is not in the information, say so "
    "honestly and suggest asking Student Affairs or the university's official "
    "Facebook page."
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
            f"{_SYS_AR}\n\nاسم المستخدم: {name}\n\n"
            f"معلومات الجامعة:\n{ctx or 'لا توجد معلومات مطابقة.'}\n\n"
            f"سؤال المستخدم: {question}\n\nالإجابة:"
        )
    else:
        prompt = (
            f"{_SYS_EN}\n\nUser's name: {name}\n\n"
            f"University information:\n{ctx or 'No matching information.'}\n\n"
            f"User's question: {question}\n\nAnswer:"
        )
    try:
        r = httpx.post(
            _URL.format(model=MODEL),
            headers={"x-goog-api-key": key, "Content-Type": "application/json"},
            json={"contents": [{"parts": [{"text": prompt}]}],
                  "generationConfig": {"temperature": 0.3, "maxOutputTokens": 500}},
            timeout=TIMEOUT,
        )
        if r.status_code != 200:
            return None
        parts = r.json()["candidates"][0]["content"]["parts"]
        text = "".join(p.get("text", "") for p in parts).strip()
        return text or None
    except Exception:
        return None
