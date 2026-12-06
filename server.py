"""Dalili - HITU guide, built by unlimited team under the supervision of Mostafa Apo Soliman
Run: uvicorn server:app --port 8000   then open http://localhost:8000"""
import random, re
from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from engine import Engine
from semantic_selector import select_record
from nlp import norm
import auth  # Google sign-in
import llm  # optional AI link (Gemini) — local engine answers first

BASE = Path(__file__).parent
ENG = {"ar": Engine("ar"), "en": Engine("en")}
META = ENG["ar"].kb["meta"]
CAP = {"ar": META.get("captions", {}), "en": META.get("captions_en", {})}

GREET = {"ar": ("مرحبا", "اهلا", "السلام", "سلام", "هاي", "صباح", "مساء", "هلو", "هلا"), "en": ("hi", "hello", "hey", "good morning", "good evening", "greetings", "salam")}
THANKS = {"ar": ("شكرا", "تسلم", "متشكر", "ميرسي", "جزاك"), "en": ("thank", "thanks", "appreciate")}
T = {"ar": {"leads": ["😊 بكل سرور يا {n}،", "✨ تفضّل يا {n}،", "📖 إليك الإجابة يا {n}:", "👌 بالتأكيد يا {n}،", "💡 سؤال مهم يا {n}،"],
            "hi": "👋 أهلًا بك يا {n}! يسعدني مساعدتك. اسألني عن أقسام جامعة HITU والمستندات والقبول ومستقبل كل قسم.", "thx": "🙏 العفو يا {n}! أنا في خدمتك متى احتجت.",
            "none": "🤔 عذرًا يا {n}، لم أعثر على إجابة موثوقة لهذا السؤال في قاعدة معلوماتي. جرّب صياغة أخرى، أو اختر أحد الأسئلة التالية:", "empty": "✍️ اكتب سؤالك أو اضغط على المايك 🎤 يا {n}.",
            "hru": "😊 الحمد لله تمام يا {n}، إنت إيه الأخبار؟", "fine": "😄 الحمد لله، يسعدني سماع ذلك يا {n}! اسألني عن أي شيء في جامعة HITU أو اختر موضوعًا من القائمة.",
            "who": "🎓 أنا دليلي Dalili، دليل ذكي لجامعة حلوان التكنولوجية الدولية HITU، صممني mostafa apo soliman، المطور الأساسي وقائد الفريق والمشرف التنفيذي لفريق unlimited. أجيب عن أسئلة الأقسام والمستندات والقبول ومستقبل كل قسم، وأفهم العربية (بما فيها العامية المصرية) والإنجليزية. تشرّفت بمعرفتك يا {n}!",
            "dev": "👨‍💻 صممني mostafa apo soliman، المطور الأساسي وقائد الفريق والمشرف التنفيذي لفريق unlimited. وهو مصطفى محمود السيد أبو سليمان (Mostafa Mahmoud El-Sayed Abu Soliman)، المطور الأساسي والمشرف العام على النموذج.",
            "mem_empty": "🙂 لسه مسألتنيش أي سؤال في المحادثة دي يا {n}. اسألني وأنا هفتكر كل اللي نتكلم فيه.",
            "mem": "🧠 طبعًا يا {n}! كنا بنتكلم عن {topics}. وآخر سؤال سألتني عليه كان: «{last}». دي آخر أسئلتك لو حابب نكمل منها:"},
     "en": {"leads": ["😊 Certainly, {n}.", "🔎 Here's what I found, {n}.", "✨ Happy to help, {n}.", "💡 Good question, {n}.", "👌 Of course, {n}."],
            "hi": "👋 Hello {n}! Ask me about HITU departments, documents, admission and the future of each program.", "thx": "🙏 You're welcome, {n}! I'm here whenever you need me.",
            "none": "🤔 Sorry {n}, I couldn't find a reliable answer to that in my knowledge base. Try rephrasing, or choose one of these:", "empty": "✍️ Type a question or tap the mic 🎤, {n}.",
            "hru": "😊 I'm doing great, thank you, {n}! How about you?", "fine": "😄 Glad to hear it, {n}! Ask me anything about HITU, or pick a topic from the list.",
            "who": "🎓 I am Dalili, a smart guide for Helwan International Technological University (HITU), designed by mostafa apo soliman, the Lead Developer, Team Leader and Executive Supervisor of the unlimited team. I answer questions about departments, documents, admission and the future of each program, and I understand Arabic (including Egyptian dialect) and English. Nice to meet you, {n}!",
            "dev": "👨‍💻 I was designed by mostafa apo soliman, the Lead Developer, Team Leader and Executive Supervisor of the unlimited team. He is Mostafa Mahmoud El-Sayed Abu Soliman, Lead Developer & General Supervisor of the Model.",
            "mem_empty": "🙂 We haven't asked anything yet in this chat, {n}. Ask me and I'll remember everything we discuss.",
            "mem": "🧠 Of course, {n}! We've been talking about {topics}. Your last question was: \"{last}\". Here are your recent questions if you'd like to continue:"}}
OVER = {  # نبذة عن كل قسم عند السؤال العام
 "about": ({"جامعه", "هيتو", "هليو"}, {"university", "hitu", "helwan"}, "جامعة حلوان التكنولوجية الدولية HITU جامعة تكنولوجية حكومية في مصر، أُنشئت بقرار رئيس مجلس الوزراء رقم 2722 لسنة 2022 باسم جامعة مصر التكنولوجية الدولية، وبقرار رقم 3988 لسنة 2024 اتغير اسمها لجامعة حلوان التكنولوجية الدولية. عنوانها 39 شارع السواح، الأميرية، القاهرة، وبتدرّس 7 برامج تكنولوجية تطبيقية.", "Helwan International Technological University (HITU) is a public technological university in Egypt, established by Prime Minister's Decree No. 2722 of 2022 as Misr International Technological University and renamed by Cabinet Decree No. 3988 of 2024. It is located at 39 El-Sawah Street, Amiriya, Cairo, and offers 7 applied technology programs."),
 "admission": ({"قبول", "تقديم", "تنسيق"}, {"admission", "apply", "admissions"}, "القبول في HITU عن طريق التنسيق الإلكتروني، ولازم تكون حاصل على الثانوية العامة أو دبلوم فني معتمد، وما تكونش اترشحت لجامعة تكنولوجية تانية.", "Admission to HITU is through the electronic Tansik. You must hold a Thanaweya Amma certificate or an approved technical diploma, and must not have been nominated to another technological university."),
 "departments": ({"قسم", "اقسام", "برنامج"}, {"department", "program", "departments", "programs"}, "أقسام HITU سبعة: الذكاء الاصطناعي، وعلوم البيانات، والأوتوترونكس، والميكاترونكس، والملابس الجاهزة، والأمن السيبراني، وأنظمة التحكم الصناعية.", "HITU has seven programs: Artificial Intelligence, Data Science, Autotronics, Mechatronics, Ready-made Garments Technology, Cyber Security, and Industrial Control Systems Technology."),
 "ai": ({"ذكاء", "اصطناعي"}, {"artificial", "intelligence", "ai"}, "قسم الذكاء الاصطناعي بيدرّس البرمجة وتعلم الآلة والتعلم العميق، وخريجه بيشتغل مهندس ذكاء اصطناعي أو مهندس تعلم آلي في شركات التكنولوجيا.", "The Artificial Intelligence program teaches programming, machine learning and deep learning. Its graduates work as AI or machine learning engineers in tech companies."),
 "cyber": ({"امن", "سيبراني"}, {"cyber", "security"}, "قسم الأمن السيبراني بيدرّس حماية الشبكات والأنظمة والتشفير واختبار الاختراق، وخريجه بيشتغل محلل أمن سيبراني أو مهندس أمن شبكات.", "The Cyber Security program teaches network protection, encryption and penetration testing. Its graduates work as cyber security analysts or network security engineers."),
 "data": ({"بيانات", "علوم"}, {"data", "science"}, "قسم علوم البيانات بيدرّس تحليل البيانات وقواعد البيانات والإحصاء، وخريجه بيشتغل محلل بيانات أو مهندس بيانات أو عالم بيانات.", "The Data Science program teaches data analysis, databases and statistics. Its graduates work as data analysts, data engineers or data scientists."),
 "mecha": ({"ميكاترونكس"}, {"mechatronics"}, "قسم الميكاترونكس بيجمع ميكانيكا وكهربا وإلكترونيات وبرمجة، وخريجه بيشتغل في المصانع وخطوط الإنتاج وأنظمة الروبوتات.", "The Mechatronics program combines mechanics, electricity, electronics and programming. Its graduates work in factories, production lines and robotics systems."),
 "auto": ({"اوتوت", "اوتوترونكس", "سيارات"}, {"autotronics", "cars", "car"}, "قسم الأوتوترونكس بيدرّس إلكترونيات السيارات الحديثة والتشخيص بالكمبيوتر والسيارات الهجينة والكهربائية، وخريجه بيشتغل في توكيلات ومراكز صيانة السيارات.", "The Autotronics program teaches modern car electronics, computer diagnosis, and hybrid and electric cars. Its graduates work in car dealerships and service centres."),
 "control": ({"تحكم", "صناعي"}, {"control", "industrial"}, "قسم أنظمة التحكم الصناعية بيدرّس التحكم في خطوط الإنتاج وأنظمة PLC و SCADA، وخريجه بيشتغل مهندس تحكم صناعي أو مهندس أتمتة في المصانع.", "The Industrial Control Systems program teaches production line control, PLC and SCADA systems. Its graduates work as industrial control or automation engineers in factories."),
 "garments": ({"ملابس", "جاهزه", "نسيج"}, {"garment", "garments", "textile"}, "قسم تكنولوجيا الملابس الجاهزة بيدرّس تصميم وإنتاج الملابس والباترون والخياطة ومراقبة الجودة، وخريجه بيشتغل مصمم ملابس أو مهندس إنتاج في مصانع النسيج.", "The Ready-made Garments Technology program teaches clothing design and production, pattern drawing, sewing and quality control. Its graduates work as clothing designers or production engineers in textile factories."),
 "student": ({"طالب", "حياه", "جامعيه"}, {"student", "life", "campus"}, "الحياة الجامعية في HITU عملية، والدراسة 4 سنين بنظام 2+2، وأي معلومة رسمية عن المصاريف أو القبول لازم تتأكد منها من hitu.edu.eg أو شؤون الطلاب.", "Student life at HITU is practical, study lasts 4 years in the 2+2 system, and any official information about fees or admission must be confirmed from hitu.edu.eg or Student Affairs."),
 "newstudent": ({"طالب", "جديد"}, {"new", "student"}, "أول يوم في الجامعة 🎒: احضر بدري، واعرف مكان قاعتك وجدولك من شؤون الطلاب، وخلي معاك بطاقتك وبطاقة الترشيح وورقك، واتعرف على زمايلك. ولو تهت اسأل أي حد، الكل هيساعدك.", "Your first day at the university 🎒: arrive early, find your classroom and timetable from Student Affairs, keep your ID, nomination card and papers with you, and meet your classmates. If you get lost, just ask anyone — everyone will help."),
 "respect": ({"احترام", "جامعه", "تقدير"}, {"respect", "university", "campus"}, "احترام الجامعة 🤝 معناه تحترم دكاترتك وزمايلك، وتحافظ على نظافة المكان والمعامل والأجهزة، وتلتزم بقواعد الجامعة. الجامعة بيتك التاني، واحترامها بيفتح لك باب التعلم.", "Respecting the university 🤝 means respecting your lecturers and classmates, keeping the campus, labs and equipment clean, and following the university rules. The university is your second home, and respecting it opens the door to learning.")}
FINE_CORE = {"تمام", "كويس", "كويسه", "الحمدلله", "الحمد", "بخير", "الفل", "fine", "good", "great", "ok", "okay", "alright", "well"}
FINE_AR = FINE_CORE | {"لله", "والحمد", "ولله", "انا", "وانت", "انت", "كمان", "ماشي", "حلو", "جيد", "الله", "يسلمو", "احسن", "زي", "اوكي"}
FINE_EN = FINE_CORE | {"i", "im", "i'm", "am", "doing", "pretty", "not", "bad", "so", "very", "thanks"}

ICON = {"about": "🏛️", "admission": "📄", "departments": "🎓", "ai": "🤖", "cyber": "🛡️", "data": "📊", "mecha": "⚙️", "auto": "🚗", "control": "🎛️", "garments": "👕", "student": "🎒", "newstudent": "🙋", "respect": "🤝", "leadership": "👨‍🏫", "links": "🔗"}
EMOJI_RE = re.compile("[\U0001F000-\U0001FAFF\u2190-\u21FF\u2300-\u23FF\u2460-\u27BF\u2900-\u297F\u2B00-\u2BFF\u3030\u303D\u3297\u3299\uFE0F\u200D\u20E3]")
REACT = [("laugh", "😂🤣😅😆😄😁😀😃", {"ar": "😄 يسعدني إنك مبسوط يا {n}! اسألني عن أي حاجة في جامعة HITU وأنا في الخدمة.", "en": "😄 Glad you're having fun, {n}! Ask me anything about HITU."}),
         ("love", "❤💛🧡💖😍🥰😘🤩💙💚💜🤍", {"ar": "🥰 ده من ذوقك يا {n}! تحب نكمل؟ اسألني عن الأقسام أو المستندات.", "en": "🥰 That's very kind, {n}! Shall we continue? Ask me about the departments or the documents."}),
         ("thumb", "👍👌✌🙏💪👏🔥✨🎉", {"ar": "🙏 شكرًا يا {n}! أنا جاهز لأي سؤال جديد.", "en": "🙏 Thank you, {n}! I'm ready for any new question."}),
         ("wave", "👋🙋🤝", {"ar": "👋 أهلًا بك يا {n}! اسألني عن الأقسام والمستندات والقبول.", "en": "👋 Hello {n}! Ask me about the departments, documents and admission."}),
         ("think", "🤔🧐😕🤷❓❔", {"ar": "🤔 محتار في حاجة يا {n}؟ جرّب تسأل عن موضوع معين أو اختر من الأسئلة دي:", "en": "🤔 Not sure what to ask, {n}? Try a specific topic or pick one of these:"}),
         ("sad", "😢😭😞😔😟", {"ar": "🫂 متقلقش يا {n}، أنا هنا أساعدك. اسألني وهجاوبك.", "en": "🫂 Don't worry, {n}, I'm here to help. Ask me anything."})]
DEFAULT_REACT = {"ar": "😊 أهلًا يا {n}! اكتب سؤالك عن جامعة HITU وأقسامها وأنا في الخدمة.", "en": "😊 Hi {n}! Type your question about HITU and its departments and I'm happy to help."}

# ===== "كلمني عن ..." / "tell me about ..." prefix stripping =====
PREFIX_AR = re.compile(r"^(كلمني|كلميني|كلمنا)\s+(عن\s+)?")
PREFIX_EN = re.compile(r"^(tell me about|tell me)\s+", re.I)
def strip_prefix(text, lang):
    t = text.strip()
    if lang == "ar":
        t = PREFIX_AR.sub("", t)
    else:
        t = PREFIX_EN.sub("", t)
    return t.strip() or text.strip()

# ===== فهم أسماء الأقسام بالعربي والإنجليزي (اختصارات وعامية) =====
DEPT_KEYS = {
 "ai": ({"ذكاء", "اصطناعي", "ai"}, {"artificial", "intelligence", "ai"}),
 "cyber": ({"امن", "سيبراني", "cyber"}, {"cyber", "security"}),
 "data": ({"بيانات", "علوم", "data"}, {"data", "science"}),
 "mecha": ({"ميكاترونكس", "mecha"}, {"mechatronics"}),
 "auto": ({"اوتوت", "اوتوترونكس", "سيارات", "autotronics"}, {"autotronics", "cars", "car"}),
 "control": ({"تحكم", "صناعي", "control"}, {"control", "industrial"}),
 "garments": ({"ملابس", "جاهزه", "نسيج", "garments"}, {"garment", "garments", "textile"}),
}
def department_list_overview(raw, lang):
    """عرض قائمة البرامج عند السؤال العام، من قاعدة البيانات مباشرة."""
    E = ENG[lang]
    q = set(E.T.toks(raw))

    terms = {"قسم", "برنامج"} if lang == "ar" else {"department", "departments", "program", "programs"}
    if not q & terms:
        return None

    if lang == "ar":
        if re.search(r"(انا|تبع|اتقبلت|اتوزعت|مكاني|بطاقه|ترشيح|قسمي)", norm(raw)):
            return None
        dept_words = set().union(*(v[0] for v in DEPT_KEYS.values()))
    else:
        if re.search(r"(my department|which department am i|assigned to)", raw, re.I):
            return None
        dept_words = set().union(*(v[1] for v in DEPT_KEYS.values()))

    if q & dept_words:
        return None

    items = [d for d in E.items if d["cat"]["id"] == "departments"]
    if not items:
        return None

    return "departments", items[0]["ans"], items


def dept_overview(raw, lang):
    """اسم قسم لوحده أو 'كلمني عن قسم X' -> إجابة كاملة: الدراسة + المستقبل + الشغل."""
    specific_ar = r"(فين|أين|اين|مكان|عنوان|مصاريف|رسوم|تكلفة|تكاليف|سعر|بكام|كام|مدة|سنين|سنة|مواد|مقررات|منهج|متطلبات|شروط)"
    specific_en = r"\b(where|location|located|address|fees?|cost|price|how much|duration|how long|subjects?|courses?|curriculum|requirements?)\b"

    if re.search(specific_ar if lang == "ar" else specific_en, raw, re.I):
        return None

    E = ENG[lang]; q = set(E.T.toks(raw))
    if not q or len(q) > 5: return None
    extra = {"قسم", "برنامج", "تكنولوجيا", "department", "program", "technology"} if lang == "ar" else {"department", "program", "technology"}
    for cid, (ka, ke) in DEPT_KEYS.items():
        keys = ka if lang == "ar" else ke
        if q & keys and q <= keys | extra:
            items = [d for d in E.items if d["cat"]["id"] == cid]
            if len(items) >= 6:
                ans = items[0]["ans"] + "\n\n" + items[1]["ans"] + "\n\n" + items[2]["ans"] + "\n\n" + items[5]["ans"]
                return cid, ans, items
    return None

# ==================== بيانات القبول (عدّل من هنا وبس) ====================
# كل رقم هنا من تنسيق 2026 الرسمي، والحد بيتحدد كل سنة من التنسيق.
# لو حطيت None، البوت بيقول للطالب يسأل شؤون الطلاب بدل ما يخترع رقم.
# مصادر الأرقام (تنسيق 2026):
#   صناعي 3 سنين 92.71 و صناعي 5 سنين 75.00: بوابة الحكومة المصرية للتنسيق، بيان الحد الأدنى 2026
#   https://tansik.digital.gov.eg/application/certificates/fani/Limits/2026/1.html  (3 سنوات)
#   https://tansik.digital.gov.eg/application/certificates/fani/Limits/2026/2.html  (5 سنوات)
#   ثانوية عامة علمي رياضة 62.8: https://shbabbek.com/show/283374 (22-9-2026)
ADM_YEAR = 2026
ADM_MIN = {
    "thanaweya": 62.8,     # ثانوية عامة - علمي رياضة (تنسيق 2026)
    "sanaye3": 92.71,      # ثانوي صنايع / دبلوم فني 3 سنين (تنسيق 2026)
    "diploma5": 75.0,      # دبلوم فني 5 سنين (تنسيق 2026)
    "institute2": None,    # معهد سنتين: مفيش حد أدنى منشور لوحده ← حطه هنا لو شؤون الطلاب أدتهولك
}
ADM_LABEL = {
    "thanaweya": ("ثانوية عامة (علمي رياضة)", "Thanaweya Amma (science/math)"),
    "sanaye3": ("ثانوي صنايع / دبلوم فني 3 سنين", "industrial secondary (3-year technical diploma)"),
    "diploma5": ("دبلوم فني 5 سنين", "5-year technical diploma"),
    "institute2": ("معهد سنتين (معهد فني متوسط)", "2-year technical institute"),
    "diploma": ("دبلوم فني", "technical diploma"),
}
# معلومة مختصرة عن كل مؤهل (من بيانات الجامعة اللي في data/qa.json)
ADM_INFO = {
    "thanaweya": ("الثانوية العامة (علمي علوم وعلمي رياضة) من الفئات المقبولة في الجامعة، والتقديم عن طريق التنسيق الحكومي. القبول المعلن لعلمي رياضة، ومفيش إعلان رسمي عن أدبي.",
                  "General secondary (science or math) is an accepted category, and admission is through the government Tansik. The announced admission is for science/math; there is no official announcement for the arts stream."),
    "sanaye3": ("الدبلومات الفنية نظام 3 سنين (زي ثانوي صنايع) من الفئات المقبولة في الجامعة، وخريج الدبلوم الفني الصناعي ليه حق التقديم عبر التنسيق والدراسة في المسار المرن 2+2.",
                "3-year technical diplomas (like industrial secondary) are an accepted category, and industrial technical diploma graduates can apply through Tansik and study in the flexible 2+2 track."),
    "diploma5": ("الدبلومات الفنية نظام 5 سنين من الفئات المقبولة في الجامعة، والتقديم عن طريق التنسيق الحكومي.",
                 "5-year technical diplomas are an accepted category, and admission is through the government Tansik."),
    "institute2": ("فأنت خارج الفئات اللي ليها حد أدنى منشور في تنسيق الجامعات التكنولوجية (الثانوية العامة والدبلومات الفنية 3 و5 سنين).",
                   "you are outside the categories that have a published minimum in the technological universities' Tansik (general secondary and 3-year and 5-year technical diplomas)."),
    "diploma": ("الدبلومات الفنية (نظام 3 سنين ونظام 5 سنين) من الفئات المقبولة في الجامعة، والتقديم عن طريق التنسيق الحكومي.",
                "Technical diplomas (3-year and 5-year systems) are an accepted category, and admission is through the government Tansik."),
}
DEPT_NAMES_AR = {"ai": "الذكاء الاصطناعي", "data": "علوم البيانات", "cyber": "الأمن السيبراني", "mecha": "الميكاترونكس",
                 "auto": "الأوتوترونكس", "control": "أنظمة التحكم الصناعية", "garments": "تكنولوجيا الملابس الجاهزة"}
DEPT_NAMES_EN = {"ai": "Artificial Intelligence", "data": "Data Science", "cyber": "Cyber Security", "mecha": "Mechatronics",
                 "auto": "Autotronics", "control": "Industrial Control Systems", "garments": "Ready-made Garments Technology"}
# تخصصات الدبلومات الفنية -> الأقسام المتاحة
# المفتاح: اسم التخصص، والقيمة: {"keys": كلمات التخصص زي ما الطالب بيكتبها، "depts": أكواد الأقسام، "note": ملاحظة اختيارية}
# أكواد الأقسام: ai, data, cyber, mecha, auto, control, garments
# سيبها فاضية لحد ما الجدول الرسمي يجي، والبوت هيسأل الطالب عن تخصصه أول ما تتحط.
SPEC_MAP = {
    # "كهرباء": {"keys": ["كهربا", "كهرباء", "اليكترونيات"], "depts": ["mecha", "control"], "note": ""},
}
# شروط التحويل بالتفصيل (من جامعة/معهد تاني). إطار عام + شروط كل جامعة، وشروط حلوان بتتضاف هنا لما تيجي من شؤون الطلاب.
TRANSFER_DETAILS = {
    "ar": ("قواعد التحويل بين الجامعات التكنولوجية بيقرها المجلس الأعلى للتعليم التكنولوجي، وكل جامعة بتعلن شروطها ومواعيدها. "
           "مثال معلن من جامعة بني سويف التكنولوجية: تقدير جيد جدًا على الأقل، وبيان حالة بالمواد بالدرجات، وشهادة حسن سير وسلوك، "
           "وطلب تحويل بيتقدم في شؤون الطلاب، والتحويل حسب احتياج البرامج وموافقة مجلس الكلية. "
           "شروط حلوان للسنة دي لسه مش معلنة عندي، فاسأل شؤون الطلاب (مبنى G) على حالتك انت."),
    "en": ("Transfers between technological universities follow the Supreme Council of Technological Education's rules, and each "
           "university publishes its own conditions and dates. One published example (Beni Suef Technological University): at least "
           "a 'very good' grade, a course transcript with grades, a good-conduct certificate, and a transfer request filed at Student "
           "Affairs, with transfers subject to program capacity and the faculty council's approval. HITU's conditions for this year "
           "aren't published yet, so ask Student Affairs (Building G) about your case."),
}
# مصدر المثال: https://btu.edu.eg/ar/تنويه-هام-2/ (أوراق التحويل من الجامعات المناظرة، جامعة بني سويف التكنولوجية)

# ===== بداية المحادثة: الخيارات اللي بتظهر للطالب =====
START_CHIPS = {
    "ar": ["خريج ثانوية عامة", "خريج ثانوي صنايع", "خريج معهد سنتين", "خريج دبلوم 5 سنين", "عايز أحول من جامعة تانية"],
    "en": ["Thanaweya Amma graduate", "Industrial secondary graduate", "2-year institute graduate", "5-year diploma graduate", "I want to transfer"],
}
def start_chips(lang): return list(START_CHIPS[lang])

# ===== التقديم الموجّه: نوع المؤهل + المجموع =====
ADM_GENERAL_AR = re.compile(r"(عايز اقدم|عاوز اقدم|عايز التحق|عاوز التحق|التقديمات|التقديم|الالتحاق|اقدم ازاي|اقدم في الجامعه|التسجيل في الجامعه)")
ADM_GENERAL_EN = re.compile(r"(i want to apply|want to apply|how (do i|can i) apply|admission|apply to hitu|enrol)", re.I)
SCORE_RE = re.compile(r"(?<![\d.])(\d{2,3}(?:[.,]\d+)?)\s*%?")
SCORE_WORDS = re.compile(r"(مجموع|درجه|نسبه|جبت|حاصل|بمعدل|معدل|score|grade|percent)")
DUR_TAIL = re.compile(r"\s*(سن|years?)")
PAPERS_AR = ("الأوراق المطلوبة 📄 يا {n}: بطاقة الترشيح النهائية (بتطبعها من موقع التنسيق)، وصورة شخصية ليك، "
             "وشهادة الثانوية أو المعهد أو المدرسة اللي اتخرجت منها + صور منها، وطوابع، وشهادة ميلادك المميكنة + "
             "شهادة ميلاد الأب والأم، وصور من بطاقة الرقم القومي ليك ولولي الأمر، واستمارات التجنيد للذكور حسب الحالة.")
PAPERS_EN = ("The required papers 📄, {n}: the final nomination card (print it from the Tansik website), a personal photo, "
             "your Thanaweya Amma, institute or school certificate plus copies, stamps, your computerized birth certificate plus "
             "the birth certificates of your father and mother, copies of the national ID for you and your guardian, and military "
             "service forms for male students as applicable.")
CERT_RE = [
    ("institute2", r"(معهد[^.]{0,14}(سنتين|سنتان)|معهد\s*فني\s*متوسط|معهد\s*متوسط|فوق\s*متوسط)"),
    ("sanaye3", r"(ثانوي\s*صنايع|ثانويه\s*صناعيه|ثانوي\s*صناعي|صنايع|دبلوم[^.]{0,12}(3|تلات|ثلاث)\s*سن)"),
    ("diploma5", r"(دبلوم[^.]{0,12}(5|خمس)\s*سن|خمس\s*سنوات)"),
    ("thanaweya", r"(ثانوي(ه)?\s*(ال)?عام(ه)?|عامه\s*رياضه|علمي\s*رياضه|علمي\s*علوم)"),
    ("diploma", r"(دبلوم)"),
]
CERT_RE_EN = [
    ("institute2", r"(2[- ]?year institute|two[- ]?year institute|technical institute|higher institute)"),
    ("sanaye3", r"(industrial secondary|technical secondary|3[- ]?year (technical )?diploma|three[- ]?year)"),
    ("diploma5", r"(5[- ]?year (technical )?diploma|five[- ]?year)"),
    ("thanaweya", r"(thanaweya|general secondary|high school)"),
    ("diploma", r"(diploma)"),
]
# أسئلة المستندات/المصاريف تروح لإجابتها المباشرة، مش لإجابة المؤهل
OTHER_TOPIC = re.compile(r"(مستند|اوراق|ورق|مصاريف|رسوم|سكن|مواصلات|جدول|documents?|papers?|fees)")
TECHNICAL = {"sanaye3", "diploma5", "institute2", "diploma"}

def find_score(t):
    """أول رقم يصلح مجموع (مش مدة زي «3 سنين»)، ويفضّل اللي جنبه %"""
    cands = []
    for m in SCORE_RE.finditer(t):
        v = float(m.group(1).replace(",", "."))
        if not 0 <= v <= 100: continue
        if DUR_TAIL.match(t[m.end():m.end() + 8]): continue
        cands.append((v, "%" in t[m.end():m.end() + 1] or "٪" in t[m.end():m.end() + 1]))
    if not cands: return None
    pct = [v for v, p in cands if p]
    pool = pct or [v for v, _ in cands]
    return pool[-1] if pool else None

def detect_cert(msg, lang):
    """يرجّع (نوع المؤهل, المجموع أو None) من نص الطالب"""
    if not msg: return None, None
    t = norm(msg) if lang == "ar" else msg.lower()
    cert = None
    for key, pat in (CERT_RE if lang == "ar" else CERT_RE_EN):
        if re.search(pat, t): cert = key; break
    if cert is None: return None, None
    score = find_score(t)
    if score is not None and not (SCORE_WORDS.search(t) or "%" in t or "٪" in t): score = None
    if score is None and OTHER_TOPIC.search(t): return None, None
    return cert, score

def adm_name(lang):
    it = [d for d in ENG[lang].items if d["cat"]["id"] == "admission"]
    return it[0]["cat"]["name" if lang == "ar" else "name_en"] if it else ""

def _num(v):
    """80.0 -> '80' و 92.71 -> '92.71'"""
    return ("%g" % v) if isinstance(v, float) else str(v)

def cert_answer(cert, score, lang, n, with_papers=False):
    """إجابة خريج مؤهل معين: معلوماته + الحد الاسترشادي + مقارنة بمجموعه"""
    lab_ar, lab_en = ADM_LABEL[cert]
    mn = ADM_MIN.get(cert)
    if lang == "ar":
        parts = [PAPERS_AR.format(n=n)] if with_papers else []
        parts.append("بما إنك خريج " + lab_ar + " 📋، " + ADM_INFO[cert][0])
        if cert == "diploma":
            parts.append("الحدود الدنيا المعلنة في تنسيق 2026: دبلوم 3 سنين 92.71%، ودبلوم 5 سنين 75%.")
        elif mn is None:
            parts.append("ومفيش رقم منشور لمعهد السنتين، فمش هخترع واحد. الأرقام الرسمية لتنسيق 2026: "
                         "دبلوم 3 سنين 92.71%، دبلوم 5 سنين 75%، ثانوية عامة علمي رياضة 62.8%. "
                         "اسأل شؤون الطلاب (مبنى G) عن وضع معهد السنتين قبل أي خطوة.")
        else:
            parts.append("الحد الأدنى المعلن في تنسيق 2026 حوالي " + _num(mn) + "%.")
        if score is not None and mn is not None:
            if score >= mn:
                parts.append("مجموعك " + _num(score) + "% فوق الحد الأدنى (" + _num(mn) + "%)، ففرصتك كويسة إن شاء الله. 👌")
            else:
                parts.append("مجموعك " + _num(score) + "% أقل من الحد الأدنى (" + _num(mn) + "%)، فالأفضل تسأل شؤون الطلاب عن بدائلك. 💡")
        elif score is not None:
            parts.append("مجموعك " + _num(score) + "% — قارنه بالأرقام اللي فوق، وتأكد من تنسيق السنة اللي بتقدم فيها.")
        else:
            parts.append("قولي مجموعك كام؟ وأنا أقولك فرصتك مقارنة بالحد الأدنى.")
        if cert in TECHNICAL and SPEC_MAP:
            parts.append("تخصصك إيه؟ اكتبه وأنا أقولك الأقسام المتاحة ليك.")
        elif cert in TECHNICAL:
            parts.append("ولو تخصصك فني، الأقسام المتاحة ليك بتتحدد حسب تخصصك ومجموعك، فاسأل شؤون الطلاب على تخصصك بالتحديد.")
        parts.append("⚠️ دي أرقام تنسيق 2026 الرسمية، والحد بيتحدد كل سنة من التنسيق، فلازم تتأكد من تنسيق السنة اللي بتقدم فيها قبل ما تعتمد على أي رقم.")
        return "\n\n".join(parts)
    parts = [PAPERS_EN.format(n=n)] if with_papers else []
    parts.append("Since you are " + ("an " if lab_en[:1] in "aeiou" else "a ") + lab_en + " graduate 📋, " + ADM_INFO[cert][1])
    if cert == "diploma":
        parts.append("Published 2026 Tansik minimums: 3-year diploma 92.71%, 5-year diploma 75%.")
    elif mn is None:
        parts.append("There is no published figure for 2-year institutes, and I won't invent one. "
                     "The official 2026 figures: 3-year diploma 92.71%, 5-year diploma 75%, Thanaweya Amma science-math 62.8%. "
                     "Please ask Student Affairs (Building G) about 2-year institutes before taking any step.")
    else:
        parts.append("The published 2026 Tansik minimum is about " + _num(mn) + "%.")
    if score is not None and mn is not None:
        parts.append("Your score of " + _num(score) + "% is above the published minimum (" + _num(mn) + "%), so your chances look good. 👌"
                     if score >= mn else
                     "Your score of " + _num(score) + "% is below the published minimum (" + _num(mn) + "%), so please ask Student Affairs about your options. 💡")
    elif score is not None:
        parts.append("Your score of " + _num(score) + "% — compare it with the figures above and confirm the Tansik of the year you apply in.")
    else:
        parts.append("What is your score? I'll compare it with the indicative minimum.")
    if cert in TECHNICAL and SPEC_MAP:
        parts.append("What is your specialization? Type it and I'll show the programs open to you.")
    elif cert in TECHNICAL:
        parts.append("If your specialization is technical, the programs open to you depend on it and on your score, so ask Student Affairs about your specialization.")
    parts.append("⚠️ These are the official 2026 Tansik figures, and the limit is set every year, so confirm the Tansik of the year you apply in before relying on any number.")
    return "\n\n".join(parts)

def spec_answer(spec_text, lang, n):
    """الأقسام المتاحة لتخصص الطالب (من SPEC_MAP)"""
    t = norm(spec_text) if lang == "ar" else spec_text.lower()
    hit = None
    for name, row in SPEC_MAP.items():
        if any(k in t for k in row.get("keys", [name])): hit = (name, row); break
    if lang == "ar":
        if not hit:
            return ("التخصص ده مش متسجل عندي في جدول التخصصات، فمش هقولك أقسام على غير أساس. "
                    "اسأل شؤون الطلاب (مبنى G) عن الأقسام المتاحة لتخصصك، أو اكتب اسم تخصص تاني.")
        name, row = hit
        depts = "، ".join(DEPT_NAMES_AR.get(d, d) for d in row.get("depts", []))
        out = "تخصص " + name + " 🎓 الأقسام المتاحة ليه: " + depts + "."
        if row.get("note"): out += "\n\n" + row["note"]
        return out + "\n\n⚠️ الأماكن بتتحدد كل سنة من شؤون الطلاب حسب مجموعك، فتأكد منهم قبل ما تعتمد على حاجة."
    if not hit:
        return ("That specialization isn't in my table, so I won't guess your programs. "
                "Ask Student Affairs (Building G) about the programs open to your specialization.")
    name, row = hit
    depts = ", ".join(DEPT_NAMES_EN.get(d, d) for d in row.get("depts", []))
    out = "Programs open to " + name + " 🎓: " + depts + "."
    if row.get("note"): out += "\n\n" + row["note"]
    return out + "\n\n⚠️ Places are set each year by Student Affairs according to your score, so confirm with them."

# ===== التحويلات =====
TRANSFER_RE = re.compile(r"(تحويل|احول|منقول|نقل قيد|معادل|معادله|جامعه تانيه|جامعه تاني|من اكتوبر|القاهره الجديده|تكنولوجيا اكتوبر|transfer)")
TRANSFER_RULES = {
    "ar": ["التحويل بيتعمل عن طريق شؤون الطلاب (مبنى G)، ومفيش تقديم ورقي مباشر للجامعة — التقديم الأساسي بيكون عن طريق التنسيق الحكومي.",
           "لو كنت اترشحت قبل كده لجامعة تكنولوجية تانية، مش هينفع تتقبل في HITU بنفس الترشيح، ولازم ترجع لمكتب التنسيق الأول.",
           "تغيير القسم بعد القبول برضه عن طريق شؤون الطلاب، وحسب الأماكن المتاحة وشروط القسم."],
    "en": ["Transfers are handled by Student Affairs (Building G); there is no direct paper application — the main admission route is the government Tansik.",
           "If you were already nominated to another technological university, you cannot be accepted at HITU with that nomination; go back to the Tansik office first.",
           "Changing your program after admission is also done through Student Affairs, subject to available places and the program's rules."],
}
def is_transfer(text, lang):
    return bool(TRANSFER_RE.search(norm(text) if lang == "ar" else text.lower()))

def transfer_answer(lang, n):
    if lang == "ar":
        out = "التحويل 📋 يا " + n + ":\n" + "\n".join("• " + x for x in TRANSFER_RULES["ar"])
        if TRANSFER_DETAILS.get("ar"):
            out += "\n\n" + TRANSFER_DETAILS["ar"]
        else:
            out += ("\n\nشروط التحويل بالتفصيل (الحد الأدنى، المستندات، والمواعيد) لسه مش متسجلة عندي، "
                    "فاسأل شؤون الطلاب (مبنى G) قبل أي خطوة. 💡")
        return out
    out = "Transfers 📋, " + n + ":\n" + "\n".join("• " + x for x in TRANSFER_RULES["en"])
    if TRANSFER_DETAILS.get("en"):
        out += "\n\n" + TRANSFER_DETAILS["en"]
    else:
        out += "\n\nThe detailed transfer conditions (minimum, documents, dates) aren't recorded yet, so ask Student Affairs (Building G) before taking any step. 💡"
    return out

def ask_cert(lang, n):
    """سؤال نوع المؤهل + المجموع"""
    if lang == "ar":
        return ("تمام يا " + n + " 😊، عشان أفيدك صح: انت خريج إيه؟ اختار من اللي تحت، وقولي مجموعك كام كمان.")
    return ("Great, " + n + " 😊 — which certificate do you hold? Pick one below and tell me your score too.")

def cert_chips(lang):
    if lang == "ar":
        return ["ايه هي خطوات التقديم للجامعه", "اجيب المستندات منين؟", "المصاريف كام في الجامعه"]
    return ["What are the admission steps?", "Where do I get the documents?", "How much are the fees?"]

def is_adm_general(text, lang):
    w = text.split()
    if len(w) > 8: return False
    # أسئلة محددة (خطوات/شروط/مستندات/حد أدنى/مصاريف) تروح لإجابتها المباشرة
    if lang == "ar":
        if re.search(r"(خطوات|شروط|مستندات|ورق|حد|مصاريف|مجموع|نظام|شكوى|شكاوي|اشتكي|اشتكى|امتى|متى|موعد|مواعيد)", text): return False
    elif re.search(r"(steps|requirements|documents|minimum|fees|score|system)", text, re.I): return False
    return bool((ADM_GENERAL_AR if lang == "ar" else ADM_GENERAL_EN).search(text))

FLOOR = {"ar": 0.38, "en": 0.27}
CLOSE_TOPIC_ENABLED = False   # closest-topic fallback is disabled: a low-confidence match must not be shown as an answer. FLOOR still feeds the AI context.

class H(BaseModel):
    q: str = ""
    id: int | None = None
    cat: str = ""

class Req(BaseModel):
    message: str
    name: str = ""
    lang: str = "ar"
    last_id: int | None = None
    turn: int = 0
    history: list[H] = []

def detect(text, default):
    ar = len(re.findall(r"[\u0600-\u06FF]", text)); en = len(re.findall(r"[A-Za-z]", text))
    return "en" if en > ar else ("ar" if ar > en else default)

app = FastAPI(title="Dalili")
app.add_middleware(GZipMiddleware, minimum_size=800)
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

def sugg(lang, n=3, exclude=None):
    return [random.choice(d["qs"][:1]) for d in random.sample([d for d in ENG[lang].items if d["id"] != exclude], n)]

def small_talk(raw, lang):
    """رد فوري على: ازيك / انت مين / مين طورك / تمام …"""
    m = re.sub(r"[؟?!.,،]", " ", norm(raw) if lang == "ar" else raw.lower()); w = m.split()
    if lang == "ar":
        if re.search(r"(انت مين|انت ايه|مين انت|من انت|عرفني بنفسك|عرفنا بنفسك|قدم نفسك|اتكلم عن نفسك|حدثني عن نفسك|اسمك ايه|اسمك اي|ما اسمك|عرف نفسك|تعرف نفسك)", m): return "who"
        if re.search(r"(مين (طورك|صممك|صنعك|عملك|برمجك|دربك)|من (طورك|صممك|صنعك|برمجك|انشاك|دربك)|مين اللي (طورك|عملك|صممك|برمجك|صنعك)|مين المطور|مين مطورك|مين الفريق|فريق التطوير)", m): return "dev"
        if len(w) <= 4 and re.search(r"(اي|ايه) (ال)?اخبار(ك|كم)?$", m): return "hru"
        if len(w) <= 6 and re.search(r"(ازيك|ازيكم|عامل ايه|عاملين ايه|عامل اي|اخبارك|كيف حالك|كيف الحال|شلونك|طمني عليك)", m): return "hru"
        if w and len(w) <= 5 and all(x in FINE_AR for x in w) and any(x in FINE_CORE for x in w): return "fine"
    else:
        if re.search(r"(who are you|what are you|introduce yourself|tell me about yourself|your name|what should i call you)", m): return "who"
        if re.search(r"(who (made|created|built|developed|designed|programmed|trained) you|who is behind you|who developed you|your (developer|developers|creator|creators|team)|which team)", m): return "dev"
        if len(w) <= 7 and re.search(r"(how are you|how's it going|hows it going|how are things|how do you do|how have you been|what's up|whats up)", m): return "hru"
        if w and len(w) <= 5 and all(x in FINE_EN for x in w) and any(x in FINE_CORE for x in w): return "fine"
    return None

MEM_AR = r"(كنت بتكلمني|كنت بتسالني|كنا بنتكلم|كنا بنتحدث|اخر سؤال|اخر حاجه سالتك|سالتك عن ايه|سالتك ايه|كنت بسالك|فكرني|ذكرني|تفتكر|لسه فاكر|ما الذي تحدثنا|عن ماذا تحدثنا|كلمتني عن ايه|كلمتك عن ايه|كنت واقف|كنا فين|وقفنا عند|ايه اللي فات)"
MEM_EN = r"(what (were we|did we|have we) (talk|discuss|talking|discussing)|what did i (ask|say)|remind me|our (last|previous) (question|conversation)|last question|do you remember|where were we|where did we stop)"

def memory(hist, lang, n):
    t = T[lang]; qs = [h for h in hist if h.q.strip()]
    if not qs: return t["mem_empty"].format(n=n), []
    topics = []
    for h in qs:
        if h.cat and h.cat not in topics: topics.append(h.cat)
    topics = ("، " if lang == "ar" else ", ").join(topics[-4:]) or ("أسئلة متنوعة" if lang == "ar" else "various questions")
    seen, fu = set(), []
    for h in reversed(qs):
        if h.q not in seen: seen.add(h.q); fu.append(h.q)
        if len(fu) == 3: break
    return t["mem"].format(n=n, topics=topics, last=qs[-1].q[:120]), fu

def overview(raw, lang):
    E = ENG[lang]; q = set(E.T.toks(raw))
    if not q or len(q) > 4: return None
    for cid, (ka, ke, ta, te) in OVER.items():
        keys = ka if lang == "ar" else ke
        core = {"mask": {"قناع", "mask"}, "tutfamily": {"عايله", "family"}}.get(cid)
        if q <= keys and (not core or q & core):
            items = [d for d in E.items if d["cat"]["id"] == cid]
            return cid, (ta if lang == "ar" else te), items
    return None

@app.post("/api/chat")
def chat(r: Req):
    orig = r.message.strip(); clean = EMOJI_RE.sub("", orig).strip()
    lang = detect(clean or orig, r.lang if r.lang in ENG else "ar"); t = T[lang]; n = r.name.strip() or ("friend" if lang == "en" else "صديقي")
    if orig and not re.search(r"[\w\u0600-\u06FF]", clean):          # رسالة إيموجي فقط
        flat = EMOJI_RE.sub(lambda m: m.group(0), orig); rea = next((v for _, em, v in REACT if any(c in flat for c in em)), DEFAULT_REACT)
        return {"lang": lang, "answer": rea[lang].format(n=n), "followups": sugg(lang) if any(c in flat for c in "🤔🧐😕🤷❓❔") else []}
    raw = clean; msg = raw.lower() if lang == "en" else norm(raw); base = {"lang": lang}
    if not msg: return {**base, "answer": t["empty"].format(n=n), "followups": start_chips(lang)}
    st = small_talk(raw, lang)
    if st: return {**base, "answer": t[st].format(n=n), "followups": start_chips(lang) if st != "hru" else []}
    if re.search(MEM_AR if lang == "ar" else MEM_EN, msg):
        a, fu = memory(r.history, lang, n); return {**base, "answer": a, "followups": fu}
    w = msg.split()
    if any(msg.startswith(g) for g in GREET[lang]) and len(w) <= 3: return {**base, "answer": t["hi"].format(n=n), "followups": start_chips(lang)}
    if any(x in msg for x in THANKS[lang]) and len(w) <= 4: return {**base, "answer": t["thx"].format(n=n), "followups": start_chips(lang)}
    # ===== نوع المؤهل (ثانوية / صنايع / معهد سنتين / دبلوم 5) + المجموع =====
    prev_q = r.history[-1].q if r.history else ""
    prev_cert = detect_cert(prev_q, lang)[0] if prev_q else None
    cert, score = detect_cert(raw, lang)
    if cert is None and prev_cert:
        m_bare = re.fullmatch(r"\s*(\d{2,3}(?:[.,]\d+)?)\s*[%٪]?\s*", raw)
        if m_bare and 0 <= float(m_bare.group(1).replace(",", ".")) <= 100:
            cert, score = prev_cert, float(m_bare.group(1).replace(",", "."))
    if cert is None and score is not None and prev_cert:
        cert = prev_cert                     # الطالب بعت المجموع لوحده بعد ما اختار مؤهله
    if cert is None and prev_cert in TECHNICAL and SPEC_MAP and not is_transfer(raw, lang):
        return {**base, "answer": spec_answer(raw, lang, n), "category": adm_name(lang), "cid": "admission", "followups": cert_chips(lang)}
    if cert:
        return {**base, "answer": cert_answer(cert, score, lang, n, with_papers=bool(prev_q and is_adm_general(prev_q, lang))),
                "category": adm_name(lang), "cid": "admission", "followups": cert_chips(lang)}
    if score is not None:
        m = raw.lower() if lang == "en" else norm(raw)
        if re.search(r"(مجموع|درجه|نسبه|جبت|معدل|score|grade)", m) and re.search(r"(اقدم|تقديم|قبول|تنسيق|مجموع|apply|admission)", m):
            return {**base, "answer": ask_cert(lang, n), "category": adm_name(lang), "cid": "admission", "followups": start_chips(lang)}
    # ===== التحويلات =====
    if is_transfer(raw, lang):
        return {**base, "answer": transfer_answer(lang, n), "category": adm_name(lang), "cid": "admission", "followups": cert_chips(lang)}
    # سؤال عام عن التقديم -> نسأل عن نوع المؤهل والمجموع
    if is_adm_general(raw, lang):
        return {**base, "answer": ask_cert(lang, n), "category": adm_name(lang), "cid": "admission", "followups": start_chips(lang)}
    # strip "كلمني عن / tell me about" قبل المطابقة
    stripped = strip_prefix(raw, lang)
    asks_department_heads = (
        any(x in stripped for x in (
            "رئيس قسم", "رؤساء الأقسام", "رؤساء اقسام",
            "رؤساء القسم", "رئيس الأقسام"
        ))
        if lang == "ar"
        else any(x in stripped.lower() for x in (
            "head of", "department head", "heads of"
        ))
    )
    dl = None if asks_department_heads else department_list_overview(stripped, lang)
    if dl:
        cid, text, items = dl
        cat = items[0]["cat"]
        return {**base, "answer": ICON.get(cid, "🎓") + " " + text,
                "category": cat["name" if lang == "ar" else "name_en"],
                "cid": cid, "id": items[0]["id"],
                "followups": [d["qs"][0] for d in items[:4]]}

    ov = overview(stripped, lang)
    if ov:
        cid, text, items = ov; cat = items[0]["cat"]
        return {**base, "answer": ICON.get(cid, "🎓") + " " + text, "category": cat["name" if lang == "ar" else "name_en"], "cid": cid, "id": items[0]["id"], "followups": [d["qs"][0] for d in items[:4]]}
    dv = dept_overview(stripped, lang)
    if dv:
        cid, text, items = dv; cat = items[0]["cat"]
        return {**base, "answer": ICON.get(cid, "🎓") + " " + text, "category": cat["name" if lang == "ar" else "name_en"], "cid": cid, "id": items[0]["id"], "followups": [d["qs"][0] for d in items[:4]]}
    # Gemini selects a verified KB record; the server returns its original answer.
    E = ENG[lang]
    record = select_record(raw, lang)

    if not record:
        return {**base, "answer": t["none"].format(n=n), "followups": sugg(lang)}

    try:
        category_id, index = record["id"].split(":", 1)
        category = next(
            c for c in E.kb["categories"] if c["id"] == category_id
        )
        source_item = category["items"][int(index)]
        d = next(
            x for x in E.items
            if x["cat"]["id"] == category_id and x["it"] is source_item
        )

        if d["ans"] != record["answer"]:
            raise ValueError("Answer mismatch")

    except (KeyError, ValueError, IndexError, StopIteration):
        return {**base, "answer": t["none"].format(n=n), "followups": sugg(lang)}

    out = {
        **base,
        "answer": record["answer"],
        "category": d["cat"]["name" if lang == "ar" else "name_en"],
        "cid": category_id,
        "id": d["id"],
        "followups": sugg(lang, 3, d["id"]),
    }

    if d["it"].get("img"):
        img = d["it"]["img"]
        out["image"] = {
            "url": f"/static/images/{img}.jpg",
            "caption": CAP[lang].get(img, ""),
        }

    return out

@app.get("/api/categories")
def categories(lang: str = "ar"):
    return [{"id": c["id"], "name": c["name" if lang == "ar" else "name_en"], "icon": c["icon"], "count": len(c["items"])} for c in ENG["ar"].kb["categories"]]

@app.get("/api/questions")
def questions(cat: str = "", lang: str = "ar"):
    lang = lang if lang in ENG else "ar"
    return [{"q": d["qs"][0]} for d in ENG[lang].items if not cat or d["cat"]["id"] == cat]

@app.middleware("http")
async def cache(request, call_next):
    resp = await call_next(request)
    if request.url.path.startswith("/static/images/"): resp.headers["Cache-Control"] = "public, max-age=604800, immutable"
    elif request.url.path.startswith("/api/") and request.method == "GET" and "health" not in request.url.path: resp.headers["Cache-Control"] = "public, max-age=3600"
    return resp

@app.get("/api/health")
def health(): return {"ok": True}

@app.get("/api/ai-status")
def ai_status():
    """Is the AI link on? (never exposes the key, only whether one is set)"""
    return llm.status()

app.include_router(auth.router)
app.mount("/static", StaticFiles(directory=BASE / "static"), name="static")
@app.get("/")
def index(): return FileResponse(BASE / "static" / "index.html")
