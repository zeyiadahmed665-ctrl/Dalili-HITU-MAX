"""Dalili tuning + evaluation: measures accuracy on new dialect questions and picks
the best confidence threshold, writing it to data/config.json.
Run: python -m tools.train
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from engine import Engine
B = Path(__file__).parent.parent
# (new dialect question not literally in the KB, keyword that must appear in the right answer)
IN_AR = [
    ("اجيب المستندات منين", "السجل المدني"),
    ("ايه الورق المطلوب", "بطاقة الترشيح"),
    ("قولي الاقسام", "الميكاترونكس"),
    ("ايه اقسام الجامعه", "الأمن السيبراني"),
    ("مستقبل الذكاء الاصطناعي", "مهندس ذكاء اصطناعي"),
    ("شغل قسم الذكاء الاصطناعي ايه", "شركات البرمجيات"),
    ("الامن السيبراني بيدرس ايه", "اختبار الاختراق"),
    ("خريج الامن السيبراني بيشتغل فين", "البنوك"),
    ("علوم البيانات مستقبلها ايه", "محلل بيانات"),
    ("قسم علوم البيانات بيدرس ايه", "قواعد البيانات"),
    ("الميكاترونكس شغلها ايه", "روبوتات"),
    ("خريج الاوتوت بيشتغل فين", "توكيلات"),
    ("التحكم الصناعي بيدرس ايه", "PLC"),
    ("خريج التحكم الصناعي بيشتغل فين", "أتمتة"),
    ("الملابس الجاهزه مستقبلها ايه", "مصمم ملابس"),
    ("قسم الملابس بيدرس ايه", "الباترون"),
    ("شروط القبول ايه", "التنسيق الإلكتروني"),
    ("الحد الادني السنه اللي فاتت", "95.57"),
    ("المصاريف كام", "15,000"),
    ("نظام الدراسه 2+2 يعني ايه", "دبلوم"),
    ("الجامعه فين", "السواح"),
    ("الموقع الرسمي ايه", "hitu.edu.eg"),
    ("ازاي اختار القسم", "ميولك"),
    ("الدراسه كام سنه", "4 سنين"),
    ("الشهاده معترف بيها", "تكنولوجية"),
    ("في تدريب عملي", "معامل"),
    ("نصايح الاسبوع الاول", "المحاضرات"),
    ("اتواصل مع الجامعه ازاي", "شؤون الطلاب"),
    ("الدبلوم يفرق ايه عن البكالوريوس", "البكالوريوس التكنولوجي"),
    ("كلمني عن قسم AI", "تعلم الآلة"),
    ("كلمني عن التقديم", "التنسيق الإلكتروني"),
    ("مين رئيس الجامعة", "السيد قنديل"),
    ("مين عميد الكلية", "أسامة القبيصي"),
    ("تاريخ الجامعة", "2722"),
    ("فين صفحة الجامعة على فيسبوك", "facebook.com/share"),
    ("لينك الواتساب", "قائد المشروع"),
    ("طالب جديد اعمل ايه اول يوم", "شؤون الطلاب"),
    ("ازاي احترم الدكاترة", "المحاضرة"),
    ("نظافة الجامعة", "الزبالة"),
    ("مين منسق قسم الذكاء الاصطناعي", "سيمون عزت"),
    ("اسم الجامعة هيتغير", "العاصمة"),
    ("اوصل الجامعة ازاي", "السواح"),
    ("قواعد الجامعة", "الغش"),
    ("كلمني عن قسم علوم البيانات", "قواعد البيانات"),
    ("مين وكلاء الكلية", "حلمي الزغبي"),
    ("الجامعه بتقبل ثانويه ولا دبلوم", "الثانوية العامة"),
]
OUT_AR = ["سعر الدولار النهاردة كام", "مين كسب الدوري", "ازاي اعمل كشري", "اخبار الطقس بكرة",
          "هل البرشلونة احسن من ريال", "اشتري ايفون ولا سامسونج", "كيف اتعلم الانجليزي",
          "مين رئيس امريكا", "ايه اسعار الذهب", "نتيجة الثانوية العامة", "وصفة كيكة",
          "الفيزياء الكمية", "احسن لاب توب", "ايه هو سعر البيتكوين"]
IN_EN = [
    ("what are the departments at hitu", "Mechatronics"),
    ("where do i get the required documents", "Civil Registry"),
    ("what are the admission requirements", "Tansik"),
    ("what is the future of artificial intelligence", "machine learning engineers"),
    ("what does the ai program study", "Python"),
    ("what jobs can a cyber security graduate do", "banks"),
    ("what does cyber security study", "encryption"),
    ("tell me about the data science program", "databases"),
    ("what is the future of data science", "data analysts"),
    ("what does mechatronics study", "robotics"),
    ("where do mechatronics graduates work", "factories"),
    ("tell me about autotronics", "electric cars"),
    ("what jobs can an autotronics graduate do", "dealerships"),
    ("what does industrial control study", "PLC"),
    ("where do industrial control graduates work", "factories"),
    ("tell me about the garments program", "pattern"),
    ("what is the future of garments technology", "clothing designers"),
    ("how long is the study at hitu", "4 years"),
    ("is the hitu degree recognised", "technological university degree"),
    ("what is the 2+2 system", "diploma"),
    ("how much are the fees", "15,000"),
    ("where is hitu located", "El-Sawah"),
    ("what is the official website of hitu", "hitu.edu.eg"),
    ("how do i choose the right department", "interests"),
    ("is there practical training at hitu", "labs"),
    ("how can i contact hitu", "Student Affairs"),
    ("what is the difference between diploma and bachelor", "four years"),
    ("tell me about the ai program", "machine learning"),
    ("who is the president of hitu", "Elsayed Kandil"),
    ("who is the dean", "Osama El-Qubaisi"),
    ("tell me about the history of hitu", "2722"),
    ("where is the university facebook page", "facebook.com/share"),
    ("what should i do on my first day", "Student Affairs"),
    ("how do i respect my lecturers", "lectures"),
    ("will the university name change", "Capital"),
    ("how do i get to the university", "El-Sawah"),
    ("tell me about the data science program", "databases"),
    ("who coordinates the ai program", "Simon Ezzat"),
    ("does hitu accept thanaweya amma", "Thanaweya Amma"),
]
OUT_EN = ["what is the price of bitcoin", "who won the world cup", "how do i cook pasta",
          "weather tomorrow", "best laptop to buy", "explain quantum physics",
          "who is the president of france", "how to learn french"]


def run(lang, thr):
    e = Engine(lang, threshold=thr)
    IN, OUT = (IN_AR, OUT_AR) if lang == "ar" else (IN_EN, OUT_EN)
    ok = 0
    bad = []
    for q, kw in IN:
        r, _ = e.search(q)
        if r and kw.lower() in r[1]["ans"].lower():
            ok += 1
        else:
            bad.append((q, r[1]["qs"][0] if r else "-- rejected --"))
    rej = sum(1 for q in OUT if e.search(q)[0] is None)
    return ok, len(IN), rej, len(OUT), bad


cfg = {}
for lang in ("ar", "en"):
    best = None
    for thr in [x / 100 for x in range(30, 85, 5)]:
        ok, n, rej, m, bad = run(lang, thr)
        if best is None or ok + 2 * rej > best[0]:
            best = (ok + 2 * rej, thr, ok, n, rej, m, bad)
    _, thr, ok, n, rej, m, bad = best
    cfg["thr_" + lang] = thr
    cfg[lang] = f"in-domain {ok}/{n}, out-of-domain rejected {rej}/{m}"
    print(lang, thr, cfg[lang])
    for q, got in bad:
        print("   x", q, "->", got)
(B / "data" / "config.json").write_text(json.dumps(cfg, ensure_ascii=False))
print("wrote data/config.json:", cfg)
