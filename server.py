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
from nlp import norm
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
def dept_overview(raw, lang):
    """اسم قسم لوحده أو 'كلمني عن قسم X' -> إجابة كاملة: الدراسة + المستقبل + الشغل."""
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

# ===== التقديم الموجّه: سؤال عام عن التقديم -> نسأل عن نوع المؤهل والمجموع =====
ADM_GENERAL_AR = re.compile(r"(عايز اقدم|عاوز اقدم|عايز التحق|عاوز التحق|التقديمات|التقديم|الالتحاق|اقدم ازاي|اقدم في الجامعه|التسجيل في الجامعه)")
ADM_GENERAL_EN = re.compile(r"(i want to apply|want to apply|how (do i|can i) apply|admission|apply to hitu|enrol)", re.I)
SCORE_RE = re.compile(r"(\d{2,3}(?:[.,]\d+)?)\s*%?")
PAPERS_AR = ("الأوراق المطلوبة 📄 يا {n}: بطاقة الترشيح النهائية (بتطبعها من موقع التنسيق)، وصورة شخصية ليك، "
             "وشهادة الثانوية أو المعهد أو المدرسة اللي اتخرجت منها + صور منها، وطوابع، وشهادة ميلادك المميكنة + "
             "شهادة ميلاد الأب والأم، وصور من بطاقة الرقم القومي ليك ولولي الأمر، واستمارات التجنيد للذكور حسب الحالة.")
PAPERS_EN = ("The required papers 📄, {n}: the final nomination card (print it from the Tansik website), a personal photo, "
             "your Thanaweya Amma, institute or school certificate plus copies, stamps, your computerized birth certificate plus "
             "the birth certificates of your father and mother, copies of the national ID for you and your guardian, and military "
             "service forms for male students as applicable.")
def is_adm_general(text, lang):
    w = text.split()
    if len(w) > 8: return False
    # أسئلة محددة (خطوات/شروط/مستندات/حد أدنى/مصاريف) تروح لإجابتها المباشرة
    if lang == "ar":
        if re.search(r"(خطوات|شروط|مستندات|ورق|حد|مصاريف|مجموع|نظام|شكوى|شكاوي|اشتكي|اشتكى|امتى|متى|موعد|مواعيد)", text): return False
    elif re.search(r"(steps|requirements|documents|minimum|fees|score|system)", text, re.I): return False
    return bool((ADM_GENERAL_AR if lang == "ar" else ADM_GENERAL_EN).search(text))
def guided_admission_answer(msg, lang, n):
    """يرد على إجابة المستخدم (نوع المؤهل والمجموع) بعد سؤال التقديم الموجّه."""
    m = msg if lang == "ar" else msg.lower()
    typ = None
    if lang == "ar":
        if re.search(r"(معهد|دبلوم|فني)", m): typ = "diploma"
        elif re.search(r"(مدرسه|مدرسة|ثانوي)", m): typ = "school"
    else:
        if re.search(r"(institute|diploma|technical)", m): typ = "diploma"
        elif re.search(r"(school|thanaweya)", m): typ = "school"
    sc = SCORE_RE.search(m.replace(",", "."))
    score = float(sc.group(1)) if sc else None
    if typ is None and score is None: return None
    warn_ar = (" ⚠️ دي مؤشرات من السنة اللي فاتت بس، والحد النهائي بيتحدد كل سنة من التنسيق، "
               "فلازم تتأكد من تنسيق السنة دي قبل ما تعتمد على أي رقم.")
    warn_en = (" ⚠️ These are last-year indicators only, and the final limits are set by Tansik each year, "
               "so confirm this year's limits before relying on any number.")
    if lang == "ar":
        parts = [PAPERS_AR.format(n=n)]
        if typ == "diploma":
            parts.append("بما إنك خريج معهد (دبلوم فني) 📋، الحدود الاسترشادية من السنة اللي فاتت: دبلوم 3 سنين حوالي 95.57%، ودبلوم 5 سنين حوالي 85%.")
            if score is not None:
                if score >= 95.57: parts.append(f"مجموعك {score}% فوق الحد الاسترشادي للنظامين، ففرصتك كويسة إن شاء الله. 👌")
                elif score >= 85: parts.append(f"مجموعك {score}% فوق الحد الاسترشادي لدبلوم 5 سنين (85%)، لكن أقل من حد دبلوم 3 سنين (95.57%).")
                else: parts.append(f"مجموعك {score}% أقل من الحدود الاسترشادية (85% لدبلوم 5 سنين و95.57% لدبلوم 3 سنين)، فالأفضل تسأل شؤون الطلاب عن بدائلك. 💡")
        elif typ == "school":
            parts.append("بما إنك خريج مدرسة (ثانوية عامة) 📋، الحد الاسترشادي من السنة اللي فاتت لعلمي رياضة حوالي 63.7%.")
            if score is not None:
                if score >= 63.7: parts.append(f"مجموعك {score}% فوق الحد الاسترشادي لعلمي رياضة (63.7%)، ففرصتك كويسة إن شاء الله. 👌")
                else: parts.append(f"مجموعك {score}% أقل من الحد الاسترشادي لعلمي رياضة (63.7%)، فالأفضل تسأل شؤون الطلاب عن بدائلك. 💡")
        elif score is not None:
            parts.append(f"مجموعك {score}% — قارنه بالحدود الاسترشادية من السنة اللي فاتت: دبلوم 3 سنين 95.57%، دبلوم 5 سنين 85%، ثانوية عامة علمي رياضة 63.7%.")
        parts.append(warn_ar)
        return "\n\n".join(parts)
    parts = [PAPERS_EN.format(n=n)]
    if typ == "diploma":
        parts.append("Since you are an institute (technical diploma) graduate 📋, last year's indicative minimums: 3-year diploma about 95.57%, 5-year diploma about 85%.")
        if score is not None:
            if score >= 95.57: parts.append(f"Your score of {score}% is above the indicative minimum for both systems, so your chances look good. 👌")
            elif score >= 85: parts.append(f"Your score of {score}% is above the 5-year diploma minimum (85%) but below the 3-year one (95.57%).")
            else: parts.append(f"Your score of {score}% is below the indicative minimums (85% for 5-year and 95.57% for 3-year diplomas), so please ask Student Affairs about your options. 💡")
    elif typ == "school":
        parts.append("Since you are a school (Thanaweya Amma) graduate 📋, last year's indicative minimum for science-math was about 63.7%.")
        if score is not None:
            if score >= 63.7: parts.append(f"Your score of {score}% is above the science-math indicative minimum (63.7%), so your chances look good. 👌")
            else: parts.append(f"Your score of {score}% is below the science-math indicative minimum (63.7%), so please ask Student Affairs about your options. 💡")
    elif score is not None:
        parts.append(f"Your score of {score}% — compare it with last year's indicative minimums: 3-year diploma 95.57%, 5-year diploma 85%, Thanaweya Amma science-math 63.7%.")
    parts.append(warn_en)
    return "\n\n".join(parts)

FLOOR = {"ar": 0.38, "en": 0.27}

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
    if not msg: return {**base, "answer": t["empty"].format(n=n), "followups": sugg(lang)}
    st = small_talk(raw, lang)
    if st: return {**base, "answer": t[st].format(n=n), "followups": sugg(lang) if st != "hru" else []}
    if re.search(MEM_AR if lang == "ar" else MEM_EN, msg):
        a, fu = memory(r.history, lang, n); return {**base, "answer": a, "followups": fu}
    w = msg.split()
    if any(msg.startswith(g) for g in GREET[lang]) and len(w) <= 3: return {**base, "answer": t["hi"].format(n=n), "followups": sugg(lang)}
    if any(x in msg for x in THANKS[lang]) and len(w) <= 4: return {**base, "answer": t["thx"].format(n=n), "followups": sugg(lang)}
    # التقديم الموجّه: إجابة المستخدم (نوع المؤهل / المجموع) بعد سؤال التقديم
    prev_q = r.history[-1].q if r.history else ""
    if prev_q and is_adm_general(prev_q, lang):
        ga = guided_admission_answer(raw, lang, n)
        if ga:
            adm_items = [d for d in ENG[lang].items if d["cat"]["id"] == "admission"]
            return {**base, "answer": ga, "category": adm_items[0]["cat"]["name" if lang == "ar" else "name_en"] if adm_items else "", "cid": "admission", "id": adm_items[1]["id"] if len(adm_items) > 1 else None, "followups": sugg(lang)}
    # سؤال عام عن التقديم -> نسأل عن نوع المؤهل والمجموع
    if is_adm_general(raw, lang):
        ask_ar = ("تمام يا {n} 😊، عشان أفيدك صح في التقديم، عرفني: انت خريج معهد ولا مدرسة؟ ومجموعك كام؟")
        ask_en = ("Great, {n} 😊, so I can help you properly with admission, tell me: are you an institute graduate or a school graduate? And what is your score?")
        adm_items = [d for d in ENG[lang].items if d["cat"]["id"] == "admission"]
        fu = ["خريج معهد (دبلوم فني)", "خريج مدرسة (ثانوية عامة)"] if lang == "ar" else ["Institute graduate (technical diploma)", "School graduate (Thanaweya Amma)"]
        return {**base, "answer": (ask_ar if lang == "ar" else ask_en).format(n=n), "category": adm_items[0]["cat"]["name" if lang == "ar" else "name_en"] if adm_items else "", "cid": "admission", "id": adm_items[1]["id"] if len(adm_items) > 1 else None, "followups": fu}
    # strip "كلمني عن / tell me about" قبل المطابقة
    stripped = strip_prefix(raw, lang)
    ov = overview(stripped, lang)
    if ov:
        cid, text, items = ov; cat = items[0]["cat"]
        return {**base, "answer": ICON.get(cid, "🎓") + " " + text, "category": cat["name" if lang == "ar" else "name_en"], "cid": cid, "id": items[0]["id"], "followups": [d["qs"][0] for d in items[:4]]}
    dv = dept_overview(stripped, lang)
    if dv:
        cid, text, items = dv; cat = items[0]["cat"]
        return {**base, "answer": ICON.get(cid, "🎓") + " " + text, "category": cat["name" if lang == "ar" else "name_en"], "cid": cid, "id": items[0]["id"], "followups": [d["qs"][0] for d in items[:4]]}
    last = r.last_id if r.last_id is not None else next((h.id for h in reversed(r.history) if h.id is not None), None)
    E = ENG[lang]; top, rest = E.search(stripped, last); close = False
    if not top:                                  # أقرب موضوع بثقة متوسطة (بدل الرفض الكامل)
        qt = E.T.toks(stripped); rk = E.rank(qt, None)
        if rk and rk[0][0] >= FLOOR[lang] and len(qt) >= 2:
            m = getattr(E.T, "match", None) or __import__("nlp").match
            if sum(any(m(tq, x) for x in rk[0][1]["qt"]) for tq in qt) >= 2: top, rest, close = rk[0], rk[1:4], True
    if not top:
        # No confident local answer -> try the AI link (Gemini, grounded
        # in the closest qa.json entries). Any failure falls back to the
        # local "I don't know" answer below; the chat never breaks.
        ai = None
        if llm.is_configured():
            ctx = [{"q": x["qs"][0], "a": x["ans"]} for _, x in E.rank(qt, None)[:5]]
            ai = llm.ask_llm(raw, lang, n, ctx)
        if ai:
            return {**base, "answer": ai, "source": "ai", "followups": sugg(lang)}
        return {**base, "answer": t["none"].format(n=n), "followups": sugg(lang)}
    s, d = top; it = d["it"]
    lead = (random.choice(t["leads"]).format(n=n) + " ") if r.turn % 2 == 0 else ""
    paras = [d["ans"]]
    # إجابة أطول وأوضح: معلومة مرتبطة من نفس القسم + نبذة عن القسم
    qt = E.T.toks(stripped); used = {d["id"]}
    rel = [x for sc, x in E.rank(qt, None)[:8] if x["cat"]["id"] == d["cat"]["id"] and x["id"] != d["id"] and sc >= max(0.35, FLOOR[lang])][:1]
    for x in rel:
        paras.append((("💡 ومن المعلومات المرتبطة: " if lang == "ar" else "💡 Related to this: ") + x["ans"])); used.add(x["id"])
    ov_t = OVER.get(d["cat"]["id"]); ctx = (ov_t[2] if lang == "ar" else ov_t[3]) if ov_t else ""
    if ctx and len(" ".join(paras)) < 420 and ctx[:40] not in " ".join(paras):
        paras.append((("📌 نبذة عن القسم: " if lang == "ar" else "📌 Background: ") + ctx))
    if close:
        pre = (f"🔎 لم أجد إجابة مطابقة تمامًا يا {n}، لكن أقرب موضوع هو «{d['qs'][0]}»:" if lang == "ar" else f"🔎 I couldn't find an exact match, {n}, but the closest topic is \"{d['qs'][0]}\":")
        text = pre + "\n\n" + "\n\n".join(paras)
    else:
        text = (lead or (ICON.get(d["cat"]["id"], "🎓") + " ")) + paras[0] + ("\n\n" + "\n\n".join(paras[1:]) if len(paras) > 1 else "")
    out = {**base, "answer": text, "category": d["cat"]["name" if lang == "ar" else "name_en"], "cid": d["cat"]["id"], "id": d["id"], "score": round(s, 2),
           "followups": [x["qs"][0] for _, x in rest if x["cat"]["id"] == d["cat"]["id"] and x["id"] not in used][:3] or sugg(lang, 3, d["id"])}
    if it.get("img"): out["image"] = {"url": f"/static/images/{it['img']}.jpg", "caption": CAP[lang].get(it["img"], "")}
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

app.mount("/static", StaticFiles(directory=BASE / "static"), name="static")
@app.get("/")
def index(): return FileResponse(BASE / "static" / "index.html")
