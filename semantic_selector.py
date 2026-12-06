import json
import os
import re
import urllib.request
from pathlib import Path

BASE = Path(__file__).parent
KB_PATH = BASE / "data" / "qa.json"
ENV_PATH = Path.home() / ".config" / "gemini-agent.env"
MODEL = "gemini-3.5-flash-lite"


def load_key():
    key = os.environ.get("GEMINI_API_KEY")
    if key:
        return key

    if ENV_PATH.exists():
        for line in ENV_PATH.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line.startswith("GEMINI_API_KEY="):
                return line.split("=", 1)[1].strip().strip("\"'")
    return None


def load_records(lang):
    kb = json.loads(KB_PATH.read_text(encoding="utf-8"))
    records = []

    for category in kb["categories"]:
        for index, item in enumerate(category["items"]):
            questions = item.get("q_en") if lang == "en" else item.get("q")
            answer = item.get("a_en") if lang == "en" else item.get("a")

            if not questions or not answer:
                continue

            records.append({
                "id": f'{category["id"]}:{index}',
                "category": category.get("name_en", category["id"]) if lang == "en" else category["name"],
                "questions": questions,
                "answer": answer,
            })

    return records



def filter_role_records(question, lang, records):
    q = question.lower()

    if lang == "ar":
        asks_head = any(x in q for x in (
            "رئيس قسم", "رؤساء الأقسام", "رؤساء اقسام",
            "رؤساء القسم", "رئيس الأقسام"
        ))
        asks_coordinator = "منسق" in q
    else:
        asks_head = (
            "head of" in q or "department head" in q
            or "heads of" in q
        )
        asks_coordinator = "coordinator" in q

    if asks_head:
        aliases = [
            alias
            for department in DEPARTMENT_ALIASES.values()
            for alias in department[lang]
        ]

        asks_specific_department = any(
            (
                bool(re.search(r"(?<!\\w)" + re.escape(alias) + r"(?!\\w)", q))
                if lang == "en" and alias == "ai"
                else alias in q
            )
            for alias in aliases
        )

        if asks_specific_department:
            return []

        return [r for r in records if r["id"] == "leadership:8"]

    if asks_coordinator:
        return [
            r for r in records
            if r["id"] in ("leadership:4", "leadership:5")
        ]

    return records


DEPARTMENT_ALIASES = {
    "ai": {
        "ar": ["ذكاء اصطناعي", "الذكاء الاصطناعي"],
        "en": ["artificial intelligence", "ai"],
    },
    "cyber": {
        "ar": ["امن سيبراني", "أمن سيبراني", "الأمن السيبراني"],
        "en": ["cyber security", "cybersecurity"],
    },
    "data": {
        "ar": ["علوم البيانات", "علوم بيانات"],
        "en": ["data science"],
    },
    "mecha": {
        "ar": ["ميكاترونكس", "الميكاترونكس"],
        "en": ["mechatronics"],
    },
    "auto": {
        "ar": ["اوتوترونكس", "أوتوترونكس"],
        "en": ["autotronics"],
    },
    "control": {
        "ar": ["تحكم صناعي", "أنظمة التحكم الصناعية"],
        "en": ["industrial control"],
    },
    "garments": {
        "ar": ["ملابس جاهزة", "تكنولوجيا الملابس"],
        "en": ["ready-made garments", "garments technology"],
    },
}


def filter_department_fee_records(question, lang, records):
    q = question.lower()

    fee_pattern = (
        r"(مصاريف|مصروفات|رسوم|تكلفة|تكاليف|بكام|كام)"
        if lang == "ar"
        else r"\b(fees?|tuition|cost|price|how much)\b"
    )

    if not re.search(fee_pattern, q, re.I):
        return records

    if lang == "en" and re.match(
        r"^(i|we|they|he|she)\s+"
        r"(am|is|are|was|were|have|has|had|paid|pay|need|want)\b",
        q,
        re.I,
    ):
        return []

    fee_records = [
        record for record in records
        if any(
            re.search(fee_pattern, str(question_text), re.I)
            for question_text in record["questions"]
        )
    ]

    department_id = None

    for cid, aliases in DEPARTMENT_ALIASES.items():
        for alias in aliases[lang]:
            if alias.isascii() and alias.isalpha() and len(alias) <= 3:
                matched = re.search(
                    rf"\b{re.escape(alias)}\b", q, re.I
                )
            else:
                matched = alias.lower() in q

            if matched:
                department_id = cid
                break

        if department_id:
            break

    if not department_id:
        allowed_ids = (
            {"admission:6", "admission:30", "admission:31",
             "admission:39", "admission:43"}
            if lang == "ar"
            else {"admission:6"}
        )
        return [
            record for record in fee_records
            if record["id"] in allowed_ids
        ]

    return [
        record for record in fee_records
        if record["id"].startswith(department_id + ":")
    ]

def select_record(question, lang="ar"):
    key = load_key()
    if not key:
        return None

    records = load_records(lang)
    if not records:
        return None

    records = filter_role_records(question, lang, records)
    records = filter_department_fee_records(question, lang, records)
    if not records:
        return None

    if lang == "en":
        instruction = (
            "Select a record only if its answer explicitly provides the exact information requested. "
            "Strictly distinguish roles and titles: a program coordinator is NOT necessarily a department head, "
            "a university president is NOT a department head, and related positions are not interchangeable. "
            "Do not treat related information as a direct answer. "
            "Do not infer, assume, or fill missing facts. "
            "If the requested fact or exact role is not explicitly stated, choose NONE. "
            "When uncertain, always choose NONE."
        )
    else:
        instruction = (
            "اختر سجلًا فقط إذا كانت إجابته تقدم المعلومة المطلوبة نفسها بشكل صريح. "
            "ميّز بدقة بين المناصب والمسميات: منسق البرنامج ليس بالضرورة رئيس القسم، "
            "ورئيس الجامعة ليس رئيس قسم، ولا يجوز اعتبار المناصب المرتبطة ببعضها متطابقة. "
            "لا تعتبر المعلومة القريبة من السؤال إجابة مباشرة. "
            "ممنوع الاستنتاج أو الافتراض أو استكمال المعلومات الناقصة. "
            "إذا كان المنصب أو المطلوب غير مذكور صراحةً، اختر NONE. "
            "عند الشك اختر NONE دائمًا."
        )

    payload_records = [
        {
            "id": r["id"],
            "category": r["category"],
            "questions": r["questions"],
            "answer": r["answer"],
        }
        for r in records
    ]

    prompt = (
        f"{instruction}\n"
        f"User question: {question}\n"
        f"Verified records:\n{json.dumps(payload_records, ensure_ascii=False)}\n"
        'Return JSON only: {"id":"record_id"} or {"id":"NONE"}'
    )

    body = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "temperature": 0,
            "maxOutputTokens": 100,
            "responseMimeType": "application/json",
        },
    }

    url = (
        f"https://generativelanguage.googleapis.com/v1beta/models/"
        f"{MODEL}:generateContent"
    )

    request = urllib.request.Request(
        url,
        data=json.dumps(body).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": key,
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            result = json.loads(response.read().decode("utf-8"))

        text = result["candidates"][0]["content"]["parts"][0]["text"]
        selected = json.loads(text).get("id")

        if selected == "NONE":
            return None

        for record in records:
            if record["id"] == selected:
                return record

    except Exception as exc:
        print(f"Semantic selector error: {type(exc).__name__}")
        return None

    return None


def select_answer(question, lang="ar"):
    record = select_record(question, lang)
    return record["answer"] if record else None
