# Dalili — دليل جامعة حلوان التكنولوجية الدولية HITU | Helwan International Technological University Guide
**Developed by unlimited team under the supervision of Mostafa Apo Soliman** — Graduation project

Dalili is a smart guide for HITU. It answers questions about the university, its 7 programs,
admission and documents, and the future and jobs of each program — in Arabic (Egyptian dialect)
and in English, by typing or by voice.

## التشغيل | Run
```
pip install -r requirements.txt
python -m tools.build   # regenerate this README from data/qa.json
python -m tools.train   # tune thresholds + evaluate
uvicorn server:app --port 8000
```
Open http://localhost:8000 (voice works on localhost/HTTPS in Chrome/Edge) | افتح الرابط من Chrome أو Edge.

## How it works | كيف يعمل
1. Asks for the user's name first, then uses it. | يسأل عن الاسم أولًا.
2. Language auto-detected per message (Arabic incl. Egyptian dialect, or English). | يكتشف اللغة تلقائيًا.
3. Normalization + IDF-weighted retrieval + follow-up memory; below the tuned confidence threshold (data/config.json) it says it does not know instead of inventing.
4. The 2+2 study system: a diploma after the first 2 years, then a Technological Bachelor's in 4 years total, subject to program rules.
5. Say 'كلمني عن قسم AI' (or 'Tell me about the AI program') — the 'كلمني' prefix is stripped before matching, and a bare department name returns a full answer (study, future, jobs).
6. Guided admission: ask about التقديم and the bot asks whether you are an institute or school graduate and what your score is, then lists the required papers with guidance matched to last-year indicative minimums.
7. 'مين صممك؟' -> mostafa apo soliman, Lead Developer, Team Leader and Executive Supervisor of the unlimited team.

## Colours | الألوان
Background #0B1F2E (deep petrol slate), surface #0F2A3C, primary teal #2A9D8F, dark teal #1F7A6E, accent soft gold #E9C46A, light text #E8EEF9.

## Important note | ملاحظة مهمة
Fees per replies from the university's official Facebook page: 15,000 EGP/year for years 1-2 and
20,000 EGP/year for years 3-4 — announced every year and may change. Admission limits are set by
Tansik each year. Always confirm fees and final admission limits from Student Affairs or the official
page before payment or relying on any number. | المصاريف حسب رد الصفحة الرسمية للجامعة على فيسبوك:
15,000 جنيه لأول سنتين و20,000 جنيه للسنتين التالتة والرابعة، وبتتعلن كل سنة وممكن تتغير، والحدود
الدنيا بيتحددها التنسيق كل سنة، فلازم تتأكد من شؤون الطلاب أو الصفحة الرسمية قبل الدفع أو الاعتماد على أي رقم.

## Knowledge base (259 Q&A)

### 🏛️ عن جامعة HITU / About HITU (17)

**س: ايه هي جامعة HITU**  
ج: جامعة حلوان التكنولوجية الدولية HITU 😊 هي جامعة تكنولوجية حكومية في مصر، بتدرّس برامج تكنولوجية تطبيقية حديثة، والدراسة فيها عملية ومرتبطة بسوق الشغل. هدفها إنك تتخرج جاهز تشتغل على طول، مش بس حافظ نظري. ✨  
**Q: What is HITU university?**  
A: Helwan International Technological University (HITU) 😊 is a public technological university in Egypt. It offers applied, modern technology programs, and the study is practical and connected to the job market, so you graduate ready to work. ✨

**س: جامعة HITU فين مكانها**  
ج: عنوان الجامعة 📍 هو 39 شارع السواح، الأميرية، القاهرة، في الكلية التكنولوجية بالقاهرة. يعني لو رايح تقدم ورقك أو تسأل في شؤون الطلاب، ده العنوان اللي تروحه. 👌  
**Q: Where is HITU located?**  
A: HITU 📍 is located at 39 El-Sawah Street, Amiriya, Cairo, at the Technological College in Cairo. That is the address to go to for admission papers or Student Affairs. 👌

**س: ايه هو الموقع الرسمي للجامعه**  
ج: الموقع الرسمي للجامعة 💻 هو hitu.edu.eg، ومنه تقدر تتأكد من أي خبر عن القبول والمصاريف والأقسام، لأن دي المصادر الرسمية اللي لازم ترجع لها قبل أي خطوة. ✨  
**Q: What is the official website of HITU?**  
A: The official website of the university 💻 is hitu.edu.eg. Always check it to confirm any news about admission, fees and programs, because it is the official source to trust before any step. ✨

**س: الجامعه دي حكوميه ولا خاصه**  
ج: جامعة HITU جامعة تكنولوجية حكومية 😊، وبرامجها تكنولوجية تطبيقية، والشهادة اللي بتاخدها بعد إتمام الدراسة شهادة جامعية تكنولوجية معتمدة حسب نظام الجامعات التكنولوجية في مصر. 💡  
**Q: Is HITU a public or private university?**  
A: HITU is a public technological university 😊. Its programs are applied technology programs, and the degree you earn after completing your studies is a technological university degree under the Egyptian technological universities system. 💡

**س: ايه الفرق بين الجامعه التكنولوجيه والجامعه العاديه**  
ج: الجامعة التكنولوجية 💡 بتركّز على الدراسة العملية والتطبيقية أكتر من الحفظ والنظري، فبتشتغل بإيدك في معامل وورش ومشاريع، وده بيخليك جاهز لسوق الشغل من أول يوم بعد التخرج. 👌  
**Q: What is the difference between a technological university and a regular university?**  
A: A technological university 💡 focuses much more on practical, hands-on study than on memorising theory. You work in labs, workshops and projects, so you are ready for the job market from your first day after graduation. 👌

**س: ليه اختار جامعة HITU**  
ج: من مميزات HITU 😊 إن برامجها حديثة ومطلوبة في سوق الشغل زي الذكاء الاصطناعي والأمن السيبراني وعلوم البيانات، والدراسة عملية، ونظام 2+2 بيديك دبلوم بعد سنتين وبعدها تقدر تكمل للبكالوريوس. ✨  
**Q: Why should I choose HITU?**  
A: HITU 😊 offers modern programs that the job market needs, such as Artificial Intelligence, Cyber Security and Data Science. Study is practical, and the 2+2 system gives you a diploma after two years, then you can continue to a bachelor degree. ✨

**س: قولي ايه النسبة اللي يمثلها الجانب العملي والتدريب الميداني في الدراسة؟**  
ج: تتخطى 60% من الدراسة.  

**س: عرفني الدراسة في الجامعة تعتمد على الحفظ النظري مثل الكليات التقليدية؟**  
ج: لا، تعتمد أساساً على المعامل والورش والتدريب الفعلي داخل المصانع والشركات المتعاقدة مع الجامعة.  

**س: كلمني عن الهدف الأساسي من إنشاء الجامعة؟**  
ج: تأهيل خريجين يمتلكون مهارات تقنية وعملية مباشرة تقلل فجوة التوظيف وتلبي احتياجات المصانع والشركات.  

**س: عرفني ازاي تلخص هذه الجامعة للطالب الجديد في جملة واحدة؟**  
ج: جامعة حكومية تكنولوجية عملية تمنحك مهارات السوق الحقيقية ومساراً مرناً (2 + 2) من الدبلوم العالي إلى البكالوريوس المعادل.  

**س: عرفني ايه اللقب المهني الذي يحصل عليه خريج الجامعة في تخصصه؟**  
ج: لقب «تكنولوجي».  

**س: قولي ايه النقابة المهنية المستقلة الخاصة بالخريجين؟**  
ج: نقابة التكنولوجيين.  

**س: احكيلي عن أهمية اللقب المهني ونقابة التكنولوجيين للخريج؟**  
ج: توفر إطاراً مهنياً ونقابياً منظماً ينظم مزاولة المهنة ويدعم الخريجين.  

**س: قولي ازاي تساعد الشراكات الصناعية والمؤسسات الدولية الطلاب؟**  
ج: توفر فرص تدريب صيفي وتوظيف ودعماً فنياً عبر بروتوكولات تعاون مع جهات صناعية ومؤسسات دولية.  

**س: عرفني ايه أمثلة الدول المرتبطة بالشراكات الدولية في مجال التعليم الفني والتكنولوجي في هذا السياق؟**  
ج: ألمانيا، وإيطاليا، وكوريا.  

**س: قولي ليه تقلل الدراسة في الجامعة من فجوة التوظيف بعد التخرج؟**  
ج: عشان الطالب يتدرب عملياً على أحدث الماكينات والبرمجيات المستخدمة فعلياً في المصانع أثناء الدراسة.  

**س: احكيلي الفرق بين الجامعة دي وكلية الهندسة؟**  
ج: الجامعة دي تكنولوجية عملية: الدراسة 60% عملي و40% نظري، بنظام 2+2 (دبلوم عالي بعد سنتين وبكالوريوس تكنولوجي بعد 4 سنين)، والخريج بياخد لقب «تكنولوجي». كلية الهندسة أكاديمية أكتر وبتخرج مهندس. اختار حسب ميولك: بتحب الشغل العملي والتطبيقي ولا الدراسة النظرية.  

### 🏫 المجمعات التعليمية / Campuses (20)

**س: قولي على كام مجمع تعليمي رئيسي تتوزع الجامعة؟**  
ج: تتوزع على 3 مجمعات تعليمية رئيسية هي: حلوان، والأميرية، وأسيوط.  

**س: عرفني فين يقع المقر الرئيسي لجامعة حلوان التكنولوجية الدولية؟**  
ج: في مجمع حلوان.  

**س: قولي فين يقع مجمع الأميرية؟**  
ج: في القاهرة.  

**س: عرفني ايه فائدة وجود ثلاثة مجمعات تعليمية للطلاب؟**  
ج: تسهيل التحاق الطلاب من مختلف المحافظات وتقريب التخصصات منهم.  

**س: قولي ايه اسم الكلية التكنولوجية الموجودة في مجمعات حلوان والأميرية وأسيوط؟**  
ج: كلية تكنولوجيا الصناعة والطاقة.  

**س: احكيلي عن التخصصات المتاحة في مجمع حلوان؟**  
ج: تكنولوجيا المعلومات (IT) والبرمجيات، والميكاترونكس والأوتوترونكس (السيارات)، والتحكم في العمليات الصناعية، والملابس الجاهزة.  

**س: كلمني عن التخصصات المتاحة في مجمع الأميرية؟**  
ج: تكنولوجيا الكهرباء والإلكترونيات، والميكانيكا والإنتاج، والسيارات، وتكنولوجيا المعلومات.  

**س: عرفني ايه أبرز التخصصات المتاحة في مجمع أسيوط؟**  
ج: تكنولوجيا الكهرباء والإلكترونيات، والميكانيكا، وتكنولوجيا المعلومات.  

**س: قولي ايه التخصص المشترك بين المجمعات الثلاثة (حلوان، الأميرية، أسيوط)؟**  
ج: تكنولوجيا المعلومات (IT).  

**س: عرفني فين تُدرّس «تكنولوجيا الميكاترونكس والأوتوترونكس (السيارات)»؟**  
ج: في مجمع حلوان.  

**س: قولي فين توجد «تكنولوجيا الملابس الجاهزة»؟**  
ج: في مجمع حلوان.  

**س: عرفني فين توجد «تكنولوجيا التحكم في العمليات الصناعية»؟**  
ج: في مجمع حلوان.  

**س: قولي فين توجد «تكنولوجيا الميكانيكا والإنتاج»؟**  
ج: في مجمع الأميرية.  

**س: عرفني فين توجد «تكنولوجيا الكهرباء والإلكترونيات»؟**  
ج: في مجمعي الأميرية وأسيوط.  

**س: كلمني عن التخصصات المرتبطة بالسيارات في الجامعة؟**  
ج: تكنولوجيا الأوتوترونكس (ضمن الميكاترونكس والأوتوترونكس) وتكنولوجيا السيارات.  

**س: عرفني ازاي تواكب الجامعة التطورات الحديثة في سوق العمل؟**  
ج: بتحديث البرامج وإضافة مجالات حديثة مثل الطاقة المتجددة والذكاء الاصطناعي والعلوم الصحية التكنولوجية.  

**س: قولي تتشابه تخصصات مجمع حلوان مع تخصصات مجمع أسيوط بالكامل؟**  
ج: لا؛ يشتركان في تكنولوجيا المعلومات، بينما بيتميز حلوان بتخصصات مثل الميكاترونكس والأوتوترونكس والتحكم في العمليات الصناعية والملابس الجاهزة، ويضم أسيوط الكهرباء والإلكترونيات والميكانيكا.  

**س: عرفني فين تجتمع «تكنولوجيا الكهرباء والإلكترونيات» و«تكنولوجيا المعلومات» و«السيارات» معاً في المجمعات المذكورة؟**  
ج: في مجمع الأميرية (وكمان الميكانيكا والإنتاج).  

**س: كلمني عن العلاقة بين التخصصات الحديثة مثل الذكاء الاصطناعي والطاقة المتجددة وبين برامج الجامعة؟**  
ج: تعتبر من المجالات الحديثة التي تُضاف أو تُحدَّث في البرامج لتواكب احتياجات السوق.  

**س: احكيلي الكلية ليها فروع تانية غير الأميرية؟**  
ج: الجامعة ليها 3 مجمعات تعليمية: حلوان والأميرية وأسيوط، والأقسام السبعة اللي في دليلي ده بتوع كلية الأميرية.  

### 📄 القبول والمستندات / Admission & Documents (44)

**س: اجيب المستندات منين؟**  
ج: المستندات المطلوبة 📄 يا صديقي هي: بطاقة الترشيح النهائية (بتطبعها من موقع التنسيق)، وصورة شخصية ليك، وأصل شهادة الثانوية أو الدبلوم + صور منها (بتجيبها من مدرستك أو مديرية التربية والتعليم)، وطوابع، وأصل شهادة ميلادك المميكنة + صور (من السجل المدني)، وشهادة ميلاد الأب والأم، وصور من بطاقة الرقم القومي ليك ولولي الأمر، واستمارات التجنيد للطلاب الذكور حسب الحالة (من مكتب التجنيد). ✨ جهّزهم بدري عشان التقديم يمشي بسرعة. 👌  
**Q: Where do I get the required documents?**  
A: The required documents 📄 are: the final nomination card (print it from the Tansik website), a personal photo, the original Thanaweya Amma or technical diploma certificate plus copies (from your school or the education directorate), stamps, your original computerized birth certificate plus copies (from the Civil Registry), the birth certificates of your father and mother, copies of the national ID for you and your guardian, and military service forms for male students as applicable (from the recruitment office). ✨ Prepare them early so your application goes smoothly. 👌

**س: ايه هي خطوات التقديم للجامعه**  
ج: خطوات التقديم 📝 ببساطة: أولاً بتسجّل رغباتك في التنسيق الإلكتروني وبتختار جامعة HITU، وبعد ما تطلع نتيجة الترشيح بتطبع بطاقة الترشيح النهائية، وبعدين بتروح الجامعة بورقك كامل في الموعد اللي بتعلنه شؤون الطلاب، وبتكمل إجراءات القيد ودفع المصاريف حسب تعليمات الجامعة. 💡  
**Q: How do I apply to HITU?**  
A: The admission steps 📝 are simple: first, register your wishes in the electronic Tansik and choose HITU, then when the nomination result appears, print your final nomination card, then go to the university with your complete papers at the time announced by Student Affairs, and complete your enrolment and fee payment as the university instructs. 💡

**س: ايه هي شروط القبول في الجامعه**  
ج: شروط القبول 📋 هي: تكون حاصل على الثانوية العامة أو دبلوم فني معتمد، ويتم ترشيحك عن طريق التنسيق الإلكتروني، وما تكونش اترشحت قبل كده لجامعة تكنولوجية تانية، والقبول بيكون حسب المجموع والرغبات. 👌  
**Q: What are the admission requirements for HITU?**  
A: The admission requirements 📋 are: you must hold a Thanaweya Amma certificate or an approved technical diploma, be nominated through the electronic Tansik, and must not have been previously nominated to another technological university. Admission is based on your score and your wishes. 👌

**س: ايه هو الحد الادني للقبول السنه اللي فاتت**  
ج: دي مؤشرات من السنة اللي فاتت بس يا صديقي، والحد النهائي بيتحدد كل سنة من التنسيق ⚠️: دبلوم فني نظام 3 سنوات حوالي 95.57%، ودبلوم فني نظام 5 سنوات حوالي 85%، وثانوية عامة علمي رياضة حوالي 63.7%. يعني لازم تتأكد من تنسيق السنة دي قبل ما تعتمد على أي رقم. 💡  
**Q: What were the minimum admission scores last year?**  
A: These are last-year indicators only, and the final limits are set by Tansik each year ⚠️: about 95.57% for a 3-year technical diploma, about 85% for a 5-year technical diploma, and about 63.7% for Thanaweya Amma science-math. Always confirm this year Tansik limits before relying on any number. 💡

**س: هل في توزيع جغرافي في القبول**  
ج: لا يا صديقي 👌، القبول في الجامعة مفيهوش توزيع جغرافي، يعني تقدر تقدم من أي محافظة، والقبول بيكون حسب المجموع والرغبات في التنسيق. ✨  
**Q: Is there geographic distribution in HITU admission?**  
A: No 👌, there is no geographic distribution in admission to the university. You can apply from any governorate, and admission depends on your score and wishes in the Tansik. ✨

**س: لو اترشحت لجامعه تكنولوجيه تانيه اقدر اقدم في HITU**  
ج: لو اترشحت قبل كده لجامعة تكنولوجية تانية، مش هينفع تتقبل في HITU بنفس الترشيح ⚠️، لأن من شروط القبول إنك ما تكونش اترشحت لجامعة تكنولوجية تانية. في الحالة دي لازم ترجع لمكتب التنسيق وشؤون الطلاب وتسأل عن الوضع الرسمي بتاعك قبل أي خطوة. 💡  
**Q: What if I was nominated to another technological university?**  
A: If you were previously nominated to another technological university, you cannot be accepted at HITU with that nomination ⚠️, because one admission condition is not having been nominated to another technological university. In that case, check your official status with the Tansik office and Student Affairs before any step. 💡

**س: المصاريف كام في الجامعه**  
ج: المصاريف 💰 حسب رد الصفحة الرسمية للجامعة على فيسبوك: 15,000 جنيه في السنة لأول سنتين، و20,000 جنيه في السنة للسنتين التالتة والرابعة. ⚠️ بس الرقم ده بيتعلن كل سنة وممكن يتغير، فلازم تتأكد من شؤون الطلاب أو من الصفحة الرسمية قبل ما تدفع أي حاجة. 👌  
**Q: How much are the HITU fees?**  
A: The fees 💰 according to replies from the university's official Facebook page: 15,000 EGP per year for the first two years, and 20,000 EGP per year for the third and fourth years. ⚠️ This amount is announced every year and may change, so confirm it with Student Affairs or the official page before paying anything. 👌

**س: ايه هو نظام الدراسه 2+2**  
ج: نظام الدراسة 2+2 📖 معناه إنك بعد أول سنتين بتاخد دبلوم، وبعدها تقدر تكمل للبكالوريوس التكنولوجي في 4 سنين إجمالي، حسب قواعد البرنامج. يعني بتخرج بشهادة بعد سنتين، ولو كملت بتاخد البكالوريوس. ✨  
**Q: What is the 2+2 study system?**  
A: The 2+2 study system 📖 means that after the first two years you earn a diploma, then you can continue to a Technological Bachelor degree in four years in total, subject to the program rules. So you graduate with a qualification after two years, and if you continue, you earn the bachelor degree. ✨

**س: شهاده الميلاد اجيبها منين**  
ج: كل مستند ليه مكان يا صديقي 📄: شهادة الميلاد المميكنة من السجل المدني، وشهادة الثانوية أو الدبلوم من مدرستك أو مديرية التربية والتعليم، وبطاقة الترشيح النهائية بتطبعها من موقع التنسيق الإلكتروني، وصور البطاقة ليك ولولي الأمر من بطاقتكم الأصلية. 👌  
**Q: Where do I get my birth certificate?**  
A: Each document has its place 📄: the computerized birth certificate comes from the Civil Registry, the Thanaweya or diploma certificate from your school or the education directorate, the final nomination card is printed from the electronic Tansik website, and the ID copies come from your original national IDs. 👌

**س: قولي ايه المقصود بنظام المسار المرن (2 + 2)؟**  
ج: سنتان دراسيتان للحصول على الدبلوم العالي التكنولوجي، ثم سنتان إضافيتان للحصول على البكالوريوس التكنولوجي.  

**س: احكيلي عن الشهادة اللي يحصل عليها الطالب بعد إتمام سنتين دراسيتين بنجاح؟**  
ج: الدبلوم العالي التكنولوجي.  

**س: عرفني كام تبلغ مدة الدراسة الإجمالية للحصول على البكالوريوس التكنولوجي؟**  
ج: 4 سنوات دراسية.  

**س: عرفني فين بيتم التدريب الميداني للطلاب أثناء الدراسة؟**  
ج: داخل المصانع والشركات المتعاقدة مع الجامعة وكمان العمل في المعامل والورش.  

**س: قولي ايه الغلط الشائع اللي قد يقع فيه الطالب الجديد بشأن الدراسة بالجامعة؟**  
ج: ظنّه أن الدراسة نظرية بحتة مثل بعض البرامج التقليدية وليست قائمة على التطبيق العملي.  

**س: احكيلي عن الفرق الأساسي بين شهادة السنتين وشهادة الأربع سنوات في الجامعة؟**  
ج: السنتان تمنحان الدبلوم العالي التكنولوجي، والأربع سنوات تمنح البكالوريوس التكنولوجي المعادل من المجلس الأعلى للجامعات.  

**س: قولي ماذا يحدث إذا حصل طالب على الدبلوم العالي بعد سنتين ثم قرر إكمال الدراسة؟**  
ج: يستكمل سنتين إضافيتين ليحصل على درجة البكالوريوس التكنولوجي.  

**س: عرفني تسمح الجامعة بالوصول إلى الدراسات العليا المهنية والتكنولوجية؟**  
ج: نعم، تتيح مساراً لاستكمال الماجستير والدكتوراه المهنية والتكنولوجية بعد البكالوريوس.  

**س: قولي ايه اللي يضمن للطالب أن شهادته الجامعية بعد 4 سنوات معترف بها رسمياً؟**  
ج: عشان البكالوريوس التكنولوجي معادل تماماً لشهادات البكالوريوس من المجلس الأعلى للجامعات.  

**س: عرفني مين الفئات المقبولة للتقديم في الجامعة؟**  
ج: طلاب الثانوية العامة (شعبة علمي علوم وعلمي رياضة)، وطلاب الدبلومات الفنية (نظام 3 و5 سنوات في التخصصات الصناعية والتجارية)، وطلاب المعاهد الفنية المتوسطة.  

**س: قولي تبع أي وزارة بيتم التقديم عبر التنسيق الحكومي؟**  
ج: وزارة التعليم العالي.  

**س: عرفني تشترط الجامعة اختبارات قدرات معقدة في أغلب التخصصات؟**  
ج: لا، لا تشترط اختبارات قدرات معقدة في أغلب التخصصات.  

**س: قولي ماذا قد يُجرى لبعض البرامج بدلاً من اختبارات القدرات المعقدة؟**  
ج: قد تُجرى مقابلة شخصية أو اختبار تحديد مستوى بسيط.  

**س: عرفني في أي مجالين قد يُجرى اختبار تحديد مستوى بسيط لبعض البرامج؟**  
ج: اللغة الإنجليزية والحاسب الآلي.  

**س: كلمني عن أول خطوة عملية يبدأ بها الطالب الجديد عند فتح التنسيق؟**  
ج: متابعة موقع التنسيق الحكومي ومراجعة شروط الشهادة وترتيب التخصص والمجمع المناسب.  

**س: عرفني ماذا يفعل الطالب بعد ظهور نتيجة التنسيق؟**  
ج: يطبع بطاقة الترشيح النهائية ويستعد لأي مقابلة أو تحديد مستوى ثم يستكمل أوراقه وسداد المصروفات بالكلية.  

**س: قولي ايه أبرز المستندات الأساسية المطلوبة عند استكمال القيد؟**  
ج: أصل شهادة الثانوية أو الدبلوم وصورها، أصل شهادة الميلاد المميكنة وصورها، بطاقة الترشيح النهائية، صور البطاقة الشخصية للطالب وولي الأمر، ونماذج التجنيد للطلاب الذكور والصور الشخصية.  

**س: عرفني ليه لازم الانتباه لمواعيد الكلية بعد إعلان التنسيق؟**  
ج: لاستكمال القيد وتسليم الأوراق وسداد المصروفات المقررة رسمياً دون تأخير.  

**س: قولي يختلف التنسيق والقبول من عام لآخر؟**  
ج: نعم، تختلف الحدود الدنيا من عام لآخر حسب المجموع والشعبة وعدد المتقدمين والرغبات.  

**س: عرفني ممكن لخريج الدبلوم الفني الصناعي التقديم في الجامعة؟**  
ج: نعم، يحق له التقديم عبر التنسيق الحكومي والدراسة في المسار المرن (2 + 2).  

**س: قولي توجد حوافز مالية للطلاب المتفوقين؟**  
ج: نعم، تتوفر منح وتخفيضات للمتفوقين.  

**س: عرفني ازاي تُحدد القيمة السنوية الدقيقة لمصروفات كل برنامج ومستوى؟**  
ج: تُعلن رسمياً مع إعلان شؤون الطلاب والتنسيق لكل عام دراسي.  

**س: قولي ليه تعتبر مصروفات الجامعة ميزة للطالب الجديد مقارنة بالبدائل غير الحكومية؟**  
ج: لأنها تعليم حكومي مدعوم يجمع بين التكلفة الأقل بكثير من الخاص والأهلي وبين البرامج التكنولوجية الحديثة.  

**س: عرفني التقديم بيفتح امتى كل سنة؟**  
ج: التقديم بيكون عن طريق التنسيق الحكومي، والمواعيد بتتحدد كل سنة من مكتب التنسيق، فتابع موقع التنسيق والصفحة الرسمية للجامعة عشان تعرف مواعيد السنة دي. ⚠️ متعتمدش على مواعيد السنة اللي فاتت.  

**س: قولي أقدر أقدم ورقي في الجامعة ولا لازم تنسيق؟**  
ج: التقديم للجامعة بيكون عن طريق التنسيق الحكومي بس، مفيش تقديم ورقي مباشر. بتسجل رغباتك في التنسيق، ولو جالك الترشيح بتكمل الأوراق في شؤون الطلبة (مبنى G).  

**س: احكيلي أنا ثانوية عامة أدبي أقدر أقدم في الجامعة؟**  
ج: القبول المعلن للجامعة لعلمي رياضة والدبلومات الفنية، ومفيش إعلان رسمي عن قبول أدبي. لو انت أدبي اسأل شؤون الطلاب أو تابع التنسيق عشان تتأكد من شروط السنة دي.  

**س: احكيلي بعد ما تظهر نتيجة التنسيق أعمل ايه؟**  
ج: بعد النتيجة بتطبع بطاقة الترشيح النهائية من موقع التنسيق، وبتجهز الأوراق (شهادة الثانوية أو المعهد، شهادة الميلاد، صور شخصية، طوابع) وبتروح شؤون الطلبة في مبنى G عشان تكمل التقديم.  

**س: عرفني التقديم عن طريق أنهي وزارة؟**  
ج: التقديم بيكون عن طريق التنسيق الحكومي التابع لوزارة التعليم العالي والبحث العلمي.  

**س: قولي في اختبار قبول أو تحديد مستوى قبل ما أدخل؟**  
ج: لبعض البرامج ممكن يتعمل اختبار تحديد مستوى بسيط في الإنجليزي أو الرياضيات، واسأل شؤون الطلاب عن برنامجك بالتحديد.  

**س: احكيلي أول خطوة أعملها لما يفتح التنسيق؟**  
ج: أول خطوة تدخل موقع التنسيق وتسجل رغباتك، وتحط جامعة حلوان التكنولوجية الدولية ضمن رغباتك، وبعد النتيجة بتطبع بطاقة الترشيح النهائية وبتكمل الأوراق في شؤون الطلبة.  

**س: عرفني في منح أو تخفيض مصاريف؟**  
ج: مفيش إعلان رسمي عن منح أو تخفيضات في المصادر المتاحة، والمصاريف بتتعلن كل سنة (15,000 أول سنتين و20,000 تالتة ورابعة حسب رد الصفحة الرسمية). اسأل شؤون الطلاب عن أي منح أو تسهيلات.  

**س: قولي أقدر أغيّر القسم بعد ما أدخل؟**  
ج: تغيير القسم بيكون عن طريق شؤون الطلاب وحسب الأماكن المتاحة وشروط القسم، فاسأل شؤون الطلاب (مبنى G) عن حالتك.  

**س: عرفني التجنيد للذكور أعمل فيه ايه؟**  
ج: استمارات التجنيد للذكور من الأوراق المطلوبة حسب الحالة، وبتتقدم مع أوراق التقديم في شؤون الطلبة (مبنى G).  

**س: عرفني لو مجموعي أقل من الحد الأدنى أعمل ايه؟**  
ج: لو مجموعك أقل من الحدود الاسترشادية (95.57% دبلوم 3 سنين، 85% دبلوم 5 سنين، 63.7% علمي رياضة)، اسأل شؤون الطلاب عن البدائل المتاحة، وتابع التنسيق لأن الحدود النهائية بتتحدد كل سنة من التنسيق.  

**س: قولي أدفع المصاريف ازاي؟**  
ج: بتستلم كود الطالب من مبنى F، وبتختم إذن الدفع في مبنى D عند مكتب العميد والسكرتيرة، وبعدها بتدفع المصاريف. المصاريف حسب رد الصفحة الرسمية للجامعة: 15,000 جنيه في أول سنتين و20,000 جنيه في تالتة ورابعة، وبتتعلن كل سنة فاتأكد من شؤون الطلاب قبل الدفع. ⚠️  

### 📜 نظام الدراسة والشهادات / Study System & Degrees (5)

**س: عرفني ايه النظام الدراسي اللي تعتمد عليه الجامعة؟**  
ج: الجامعة ماشية بنظام الساعات المعتمدة، وبنظام 2+2: بعد أول سنتين بتاخد الدبلوم العالي التكنولوجي، ولو كملت السنتين التانيين بتاخد البكالوريوس التكنولوجي.  

**س: قولي ماذا ممكن للطالب فعله بعد الحصول على الدبلوم العالي التكنولوجي؟**  
ج: يمكنه النزول إلى سوق العمل فوراً أو استكمال سنتين إضافيتين للحصول على البكالوريوس التكنولوجي.  

**س: قولي ايه موقف شهادة البكالوريوس التكنولوجي من حيث المعادلة الرسمية؟**  
ج: معادلة تماماً لشهادات البكالوريوس من المجلس الأعلى للجامعات.  

**س: احكيلي عن الميزة العملية للطالب الجديد من نظام (2 + 2)؟**  
ج: يمنحه مرونة وأماناً وظيفياً مبكراً مع وضوح التدرج من الدبلوم بعد سنتين إلى البكالوريوس بعد أربع سنوات.  

**س: قولي يتاح للخريج استكمال الدراسات العليا بعد البكالوريوس التكنولوجي؟**  
ج: نعم، تتيح الجامعة مساراً لاستكمال الماجستير والدكتوراه المهنية والتكنولوجية.  

### 🎓 الأقسام والبرامج / Departments (6)

**س: قولي الاقسام**  
ج: أقسام الجامعة 🎓 يا صديقي 7 برامج: تكنولوجيا الذكاء الاصطناعي، وتكنولوجيا الأمن السيبراني، وتكنولوجيا علوم البيانات، وتكنولوجيا الميكاترونكس، وتكنولوجيا الأوتوترونكس، وتكنولوجيا أنظمة التحكم الصناعية، وتكنولوجيا الملابس الجاهزة. ✨ كل قسم ليه شغل ومستقبل مختلف، اسألني عن أي قسم وأنا أشرحه لك. 👌  
**Q: What are the departments at HITU?**  
A: The university programs 🎓 are 7: Artificial Intelligence Technology, Cyber Security Technology, Data Science Technology, Mechatronics Technology, Autotronics Technology, Industrial Control Systems Technology, and Ready-made Garments Technology. ✨ Each program has different jobs and a different future, so ask me about any one and I will explain it. 👌

**س: ازاي اختار القسم المناسب ليا**  
ج: عشان تختار القسم المناسب 💡 فكّر في ميولك، وفي 3 حاجات: بتحب ايه (برمجة ولا كهربا ولا ميكانيكا ولا تصميم)، وشاطر في ايه (رياضة ولا عملي ولا تحليل)، وسوق الشغل محتاج ايه. ولو لسه محتار، اسألني عن أي قسم وأنا أقولك بيدرس ايه وشغله ايه، وبعدها القرار هيبقى أسهل. 😊  
**Q: How do I choose the right department?**  
A: To choose the right program 💡, think about your interests and three things: what you love (programming, electricity, mechanics or design), what you are good at (maths, practical work or analysis), and what the job market needs. If you are still unsure, ask me about any program and I will tell you what you study and what jobs it leads to, then the choice becomes easier. 😊

**س: ايه احسن قسم في الجامعه**  
ج: مفيش قسم أحسن من التاني بشكل مطلق 😊، كل قسم ليه سوقه: الذكاء الاصطناعي وعلوم البيانات والأمن السيبراني مطلوبين جداً في الشركات التكنولوجية، والميكاترونكس والأوتوترونكس والتحكم الصناعي مطلوبين في المصانع والسيارات، والملابس الجاهزة مطلوبة في صناعة النسيج والتصدير. الأحسن هو اللي يناسب ميولك وشطارتك. 💡  
**Q: Which is the best department at HITU?**  
A: No program is best in an absolute sense 😊. Each has its market: Artificial Intelligence, Data Science and Cyber Security are in high demand in tech companies, Mechatronics, Autotronics and Industrial Control are needed in factories and cars, and Garments Technology is needed in the textile and export industry. The best one is the one that fits your interests and strengths. 💡

**س: كل قسم بيدرس ايه**  
ج: كل قسم بيدرس مواد تخصصه بشكل عملي 🎓: الذكاء الاصطناعي بيدرس برمجة وتعلم آلي، والأمن السيبراني بيدرس حماية الشبكات، وعلوم البيانات بيدرس تحليل البيانات، والميكاترونكس بيجمع ميكانيكا وكهربا وبرمجة، والأوتوترونكس بيدرس إلكترونيات السيارات، والتحكم الصناعي بيدرس أنظمة المصانع، والملابس الجاهزة بيدرس تصميم وإنتاج الملابس. اسألني عن أي قسم بالاسم وأنا أفصّله لك. ✨  
**Q: What does each department study?**  
A: Each program studies its specialty in a practical way 🎓: Artificial Intelligence covers programming and machine learning, Cyber Security covers network protection, Data Science covers data analysis, Mechatronics combines mechanics, electricity and programming, Autotronics covers car electronics, Industrial Control covers factory systems, and Garments Technology covers clothing design and production. Ask me about any program by name and I will explain it in detail. ✨

**س: الدراسه في الجامعه كام سنه**  
ج: مدة الدراسة 📖 في الجامعة 4 سنين للبكالوريوس التكنولوجي، بنظام 2+2: بعد أول سنتين بتاخد دبلوم، وبعدها بتكمل سنتين كمان للبكالوريوس حسب قواعد البرنامج. 👌  
**Q: How long is the study at HITU?**  
A: Study at the university 📖 lasts 4 years for the Technological Bachelor degree, in the 2+2 system: after the first two years you earn a diploma, then you continue two more years for the bachelor degree, subject to the program rules. 👌

**س: هل الشهاده معترف بيها**  
ج: شهادة الجامعة 🎓 شهادة جامعية تكنولوجية حسب نظام الجامعات التكنولوجية في مصر، ونظام 2+2 بيديك دبلوم بعد سنتين وبكالوريوس تكنولوجي بعد 4 سنين. ولو عايز تتأكد من أي تفصيلة رسمية عن الاعتماد، ارجع لشؤون الطلاب أو الموقع الرسمي hitu.edu.eg. 💡  
**Q: Is the HITU degree recognised?**  
A: The university degree 🎓 is a technological university degree under the Egyptian technological universities system, and the 2+2 system gives you a diploma after two years and a Technological Bachelor after four years. If you want to confirm any official detail about recognition, check with Student Affairs or the official site hitu.edu.eg. 💡

### 🤖 الذكاء الاصطناعي / Artificial Intelligence (15)

**س: قولي عن قسم الذكاء الاصطناعي**  
ج: قسم تكنولوجيا الذكاء الاصطناعي 🤖 بيدرّسك البرمجة وتعلم الآلة والتعلم العميق ومعالجة اللغة والرؤية الحاسوبية، وبتشتغل على مشاريع حقيقية زي الشات بوت وأنظمة التوصية وتحليل الصور. قسم ممتع جداً لو بتحب البرمجة والرياضة. ✨  
**Q: Tell me about the Artificial Intelligence program**  
A: The Artificial Intelligence Technology program 🤖 teaches you programming, machine learning, deep learning, language processing and computer vision, and you work on real projects such as chatbots, recommendation systems and image analysis. It is a very exciting program if you love programming and maths. ✨

**س: مستقبل قسم الذكاء الاصطناعي ايه والشغل بتاعه؟**  
ج: مستقبل قسم الذكاء الاصطناعي ممتاز 🚀: خريجه بيشتغل مهندس ذكاء اصطناعي، أو مهندس تعلم آلي، أو مطور شات بوت وأنظمة ذكية، أو محلل بيانات، أو مطور تطبيقات ذكية، في شركات التكنولوجيا والبنوك والاتصالات والشركات الناشئة. والطلب على التخصص ده بيزيد كل سنة. 💡  
**Q: What is the future of the Artificial Intelligence program and its jobs?**  
A: The future of Artificial Intelligence is excellent 🚀: its graduates work as AI engineers, machine learning engineers, chatbot and smart-system developers, data analysts, or smart-application developers, in tech companies, banks, telecom companies and startups. Demand for this specialty grows every year. 💡

**س: قسم الذكاء الاصطناعي بيدرس ايه**  
ج: في قسم الذكاء الاصطناعي 📖 هتتعلم البرمجة بلغة زي بايثون، وتعلم الآلة، والتعلم العميق والشبكات العصبية، ومعالجة اللغة الطبيعية، والرؤية الحاسوبية، وقواعد البيانات، وهتطبّق كل ده في مشاريع عملية. 👌  
**Q: What does the Artificial Intelligence program study?**  
A: In the Artificial Intelligence program 📖 you will learn programming in a language such as Python, machine learning, deep learning and neural networks, natural language processing, computer vision and databases, and you will apply all of it in practical projects. 👌

**س: ايه المهارات اللي هكتسبها من قسم الذكاء الاصطناعي**  
ج: خريج الذكاء الاصطناعي 💡 بيطلع بمهارات قوية: البرمجة، وبناء نماذج تعلم آلي، وتحليل البيانات، والتفكير التحليلي وحل المشكلات، والتعامل مع أدوات الذكاء الاصطناعي الحديثة، والعمل على مشاريع حقيقية. 👌  
**Q: What skills will I gain from the AI program?**  
A: An Artificial Intelligence graduate 💡 leaves with strong skills: programming, building machine learning models, data analysis, analytical thinking and problem solving, using modern AI tools, and working on real projects. 👌

**س: قسم الذكاء الاصطناعي مناسب لمين**  
ج: قسم الذكاء الاصطناعي مناسب ليك 😊 لو بتحب البرمجة والرياضة والتفكير المنطقي، وبتحب تجرّب وتتعلم حاجات جديدة، وعندك صبر على حل المشكلات. لو بتحب الحفظ بس ومش بتحب الكمبيوتر، القسم ده ممكن يكون تقيل عليك. 💡  
**Q: Who is the AI program suitable for?**  
A: The Artificial Intelligence program suits you 😊 if you love programming, maths and logical thinking, you enjoy trying and learning new things, and you have patience for solving problems. If you only like memorising and do not like computers, this program may feel heavy for you. 💡

**س: الذكاء الاصطناعي بيشتغل فين**  
ج: خريج الذكاء الاصطناعي بيشتغل 🚀 في شركات البرمجيات والتكنولوجيا، وشركات الاتصالات، والبنوك، وشركات التجارة الإلكترونية، والشركات الناشئة، وكمان يقدر يشتغل فريلانس في مشاريع ذكاء اصطناعي عن بعد. ✨  
**Q: Where do AI graduates work?**  
A: Artificial Intelligence graduates work 🚀 in software and technology companies, telecom companies, banks, e-commerce companies and startups, and they can also work freelance on remote AI projects. ✨

**س: قولي ايه أبرز التطبيقات العملية للذكاء الاصطناعي؟**  
ج: تطوير نماذج التعلّم الآلي والتعلّم العميق، وأنظمة التعرف على الصور والصوت، والمساعدات الذكية، وأنظمة التوصية والتنبؤ.  

**س: قولي ايه الفايدة الكبرى للذكاء الاصطناعي؟**  
ج: أتمتة المهام المعقدة، وتحليل كميات هائلة من النصوص والصور والبيانات بسرعة عالية.  

**س: عرفني ليه يعتبر الذكاء الاصطناعي من أكثر المجالات تأثيراً وتطوراً؟**  
ج: لأنه يقود ابتكارات التكنولوجيا الحديثة ويفتح إمكانيات واسعة في البحث وتطوير المنتجات والحلول الذكية.  

**س: قولي ازاي يتكامل الذكاء الاصطناعي مع مجالات أخرى؟**  
ج: يتكامل بقوة مع علوم البيانات وتطوير البرمجيات لبناء حلول ذكية متكاملة.  

**س: عرفني ايه الأساس المعرفي المطلوب لفهم ما يحدث خلف نماذج الذكاء الاصطناعي؟**  
ج: أساس جيد في الرياضيات والإحصاء والبرمجة.  

**س: قولي ايه متطلبات تدريب النماذج الكبيرة في الذكاء الاصطناعي؟**  
ج: قد تتطلب موارد حوسبية قوية (مثل GPU) أو كميات ضخمة من البيانات.  

**س: احكيلي عن المقصود بوصف بعض نماذج الذكاء الاصطناعي بأنها «صندوق أسود»؟**  
ج: أن تفسير سبب اتخاذ النموذج لقرار معين بدقة قد يكون صعباً في بعض النماذج.  

**س: قولي ازاي ممكن أن تظهر التحيزات في أنظمة الذكاء الاصطناعي؟**  
ج: قد تظهر تحيزات في قرارات النموذج إذا كانت البيانات التي تدرب عليها متحيزة.  

**س: عرفني ايه أبرز ايه يميز الذكاء الاصطناعي مقارنة ببقية الأقسام؟**  
ج: التركيز على النماذج الذكية والابتكار والحلول المتقدمة، مقابل تحديات الأساس الرياضي والبرمجي والموارد الحوسبية.  

### 🛡️ الأمن السيبراني / Cyber Security (18)

**س: قولي عن قسم الامن السيبراني**  
ج: قسم تكنولوجيا الأمن السيبراني 🛡️ بيدرّسك حماية الشبكات والأنظمة والبيانات من الاختراق، وأساسيات الشبكات وأنظمة التشغيل والتشفير واختبار الاختراق، وبتتدرّب على حماية الشركات من الهجمات الإلكترونية. قسم مهم جداً وكل الشركات محتاجاه. ✨  
**Q: Tell me about the Cyber Security program**  
A: The Cyber Security Technology program 🛡️ teaches you how to protect networks, systems and data from hacking, plus networking basics, operating systems, encryption and penetration testing, and you train on protecting companies from cyber attacks. It is a very important program that every company needs. ✨

**س: مستقبل قسم الامن السيبراني ايه والشغل بتاعه**  
ج: مستقبل الأمن السيبراني ممتاز 🛡️: خريجه بيشتغل محلل أمن سيبراني، أو مهندس أمن شبكات، أو مختبر اختراق أخلاقي، أو مسؤول حماية بيانات، في البنوك وشركات الاتصالات والشركات الكبيرة والجهات الحكومية. والطلب عليه بيزيد مع زيادة الهجمات الإلكترونية. 💡  
**Q: What is the future of Cyber Security and its jobs?**  
A: The future of Cyber Security is excellent 🛡️: its graduates work as cyber security analysts, network security engineers, ethical hackers, or data protection officers, in banks, telecom companies, large companies and government bodies. Demand grows as cyber attacks increase. 💡

**س: قسم الامن السيبراني بيدرس ايه**  
ج: في قسم الأمن السيبراني 📖 هتتعلم أساسيات الشبكات وأنظمة التشغيل، والتشفير، وأمن قواعد البيانات، واختبار الاختراق الأخلاقي، وكشف الهجمات والاستجابة لها، وإدارة أمن المعلومات. 👌  
**Q: What does the Cyber Security program study?**  
A: In the Cyber Security program 📖 you will learn networking basics and operating systems, encryption, database security, ethical penetration testing, detecting attacks and responding to them, and information security management. 👌

**س: ايه المهارات اللي هكتسبها من الامن السيبراني**  
ج: خريج الأمن السيبراني 💡 بيطلع بمهارات قوية: تحليل المخاطر، وحماية الشبكات، والتعامل مع أدوات الاختبار الأمني، والتفكير الهجومي والدفاعي، والانتباه للتفاصيل، والعمل تحت الضغط. 👌  
**Q: What skills will I gain from Cyber Security?**  
A: A Cyber Security graduate 💡 leaves with strong skills: risk analysis, network protection, using security testing tools, offensive and defensive thinking, attention to detail, and working under pressure. 👌

**س: قسم الامن السيبراني مناسب لمين**  
ج: الأمن السيبراني مناسب ليك 😊 لو بتحب الشبكات والكمبيوتر، وبتحب التفاصيل والتحليل، وعندك فضول تعرف ازاي الهجمات بتحصل وازاي تمنعها، وبتحب تشتغل في حاجة حساسة ومهمة. 💡  
**Q: Who is the Cyber Security program suitable for?**  
A: Cyber Security suits you 😊 if you love networks and computers, you enjoy details and analysis, you are curious about how attacks happen and how to stop them, and you like working on sensitive and important things. 💡

**س: الامن السيبراني بيشتغل فين**  
ج: خريج الأمن السيبراني بيشتغل 🛡️ في البنوك وشركات الاتصالات، وشركات البرمجيات، والجهات الحكومية، وشركات أمن المعلومات، وكمان في مراكز الاستجابة للحوادث السيبرانية. ✨  
**Q: Where do Cyber Security graduates work?**  
A: Cyber Security graduates work 🛡️ in banks and telecom companies, software companies, government bodies, information security companies, and cyber incident response centres. ✨

**س: احكيلي عن الهدف الأساسي لقسم الأمن السيبراني؟**  
ج: حماية الأنظمة والشبكات والبيانات والتطبيقات من الاختراق والسرقة والتعطيل والبرمجيات الضارة.  

**س: قولي ازاي يُمارس الأمن السيبراني عملياً؟**  
ج: عبر تأمين الشبكات والخوادم، واختبار الاختراق واكتشاف الثغرات، ومراقبة الهجمات، ووضع سياسات الحماية، والاستجابة للحوادث الأمنية.  

**س: احكيلي عن المجالات الفرعية المذكورة للأمن السيبراني؟**  
ج: تحليل الثغرات، والدفاع، والاستجابة للطوارئ/الحوادث الأمنية، وحوكمة المعلومات ووضع سياسات الحماية.  

**س: كلمني عن الفرق بين «اختبار الاختراق واكتشاف الثغرات» و«الاستجابة للحوادث الأمنية»؟**  
ج: اكتشاف الثغرات يهدف لرصد نقاط الضعف واستباق الهجوم، بينما الاستجابة للحوادث تركز على التعامل الفوري مع الهجمات والاختراقات عند وقوعها.  

**س: عرفني ليه تعتبر سياسات الحماية وحوكمة المعلومات مهمة؟**  
ج: لأنها تنظم قواعد الأمان والالتزام داخل المؤسسة وتدعم الحماية المستمرة للبيانات والأنظمة.  

**س: احكيلي عن الفايدة الجوهرية للأمن السيبراني للمؤسسات والأفراد؟**  
ج: الحفاظ على سرية المعلومات وسلامتها واستمرارية عمل المؤسسات والأفراد.  

**س: قولي ليه تتزايد أهمية الأمن السيبراني باستمرار؟**  
ج: بسبب تحول الخدمات والأنظمة بشكل متزايد إلى أنظمة رقمية وسحابية تحتاج إلى حماية مستمرة.  

**س: عرفني ايه أبرز مميزات العمل في الأمن السيبراني؟**  
ج: أهميته المتزايدة لكل نظام رقمي، وتنوع مجالاته، وتحقيق رواتب وتقدير مهني جيد لمن يبني خبرة عملية قوية.  

**س: قولي ليه يرتبط الأمن السيبراني بضغط نفسي ومسؤولية عالية؟**  
ج: عشان أي خطأ أو تأخير في التعامل مع تهديد أو اختراق قد يسبب خسائر كبيرة.  

**س: احكيلي عن طبيعة المتابعة المطلوبة من المختص في الأمن السيبراني؟**  
ج: متابعة يومية للتهديدات والثغرات الجديدة مقرونة بتدريب عملي مكثف.  

**س: كلمني عن التحدي الذي قد يواجه المبتدئين في دخول بعض أدوار الأمن السيبراني المتقدمة؟**  
ج: صعوبة الوصول إلى بعض الأدوار المتقدمة دون مشاريع عملية أو شهادات عملية تثبت الكفاءة.  

**س: قولي امتى يناسب الأمن السيبراني شخصاً ما؟**  
ج: لما يكون دقيقاً، ويفضل الأمان الرقمي وتحليل الثغرات والدفاع عن الأنظمة، وقادراً على تحمل المسؤولية والضغط.  

### 📊 علوم البيانات / Data Science (18)

**س: قولي عن قسم علوم البيانات**  
ج: قسم تكنولوجيا علوم البيانات 📊 بيدرّسك جمع البيانات وتنظيفها وتحليلها وعرضها، وقواعد البيانات والإحصاء والبرمجة، وبتشتغل على بيانات حقيقية وتطلع منها قرارات ونصايح للشركات. قسم مطلوب جداً في كل المجالات. ✨  
**Q: Tell me about the Data Science program**  
A: The Data Science Technology program 📊 teaches you how to collect, clean, analyse and visualise data, plus databases, statistics and programming, and you work on real data to produce decisions and advice for companies. It is a program in very high demand in every field. ✨

**س: مستقبل قسم علوم البيانات ايه والشغل بتاعه**  
ج: مستقبل علوم البيانات ممتاز 📊: خريجه بيشتغل محلل بيانات، أو مهندس بيانات، أو عالم بيانات، أو محلل أعمال، في البنوك وشركات الاتصالات والتجارة الإلكترونية وشركات التسويق. كل شركة عندها بيانات ومحتاجة حد يفهمها. 💡  
**Q: What is the future of Data Science and its jobs?**  
A: The future of Data Science is excellent 📊: its graduates work as data analysts, data engineers, data scientists or business analysts, in banks, telecom companies, e-commerce and marketing companies. Every company has data and needs someone who understands it. 💡

**س: قسم علوم البيانات بيدرس ايه**  
ج: في قسم علوم البيانات 📖 هتتعلم البرمجة، والإحصاء، وقواعد البيانات، وتنظيف البيانات وتحليلها، وعرض البيانات في لوحات وخرايط، وأساسيات تعلم الآلة. 👌  
**Q: What does the Data Science program study?**  
A: In the Data Science program 📖 you will learn programming, statistics, databases, cleaning and analysing data, visualising data in dashboards and charts, and the basics of machine learning. 👌

**س: ايه المهارات اللي هكتسبها من علوم البيانات**  
ج: خريج علوم البيانات 💡 بيطلع بمهارات قوية: تحليل البيانات، والتعامل مع قواعد البيانات، والبرمجة، والتفكير التحليلي، وعرض النتائج بشكل واضح، واتخاذ القرار من البيانات. 👌  
**Q: What skills will I gain from Data Science?**  
A: A Data Science graduate 💡 leaves with strong skills: data analysis, working with databases, programming, analytical thinking, presenting results clearly, and making decisions from data. 👌

**س: قسم علوم البيانات مناسب لمين**  
ج: علوم البيانات مناسب ليك 😊 لو بتحب الأرقام والتحليل، وبتحب تكتشف معنى من البيانات، وعندك صبر على التفاصيل، وبتحب البرمجة والإحصاء. 💡  
**Q: Who is the Data Science program suitable for?**  
A: Data Science suits you 😊 if you love numbers and analysis, you enjoy discovering meaning in data, you have patience with details, and you like programming and statistics. 💡

**س: علوم البيانات بيشتغل فين**  
ج: خريج علوم البيانات بيشتغل 📊 في البنوك وشركات الاتصالات، وشركات التجارة الإلكترونية، وشركات التسويق، وشركات التأمين، والجهات الحكومية اللي عندها بيانات كتير. ✨  
**Q: Where do Data Science graduates work?**  
A: Data Science graduates work 📊 in banks and telecom companies, e-commerce companies, marketing companies, insurance companies, and government bodies that hold a lot of data. ✨

**س: كلمني عن التركيز الأساسي لقسم علوم البيانات؟**  
ج: استخراج المعرفة والرؤى من البيانات الضخمة (المنظمة وغير المنظمة) عبر الجمع بين الإحصاء، والبرمجة، وتحليل البيانات، وبناء النماذج التنبؤية.  

**س: كلمني عن لغات وأدوات البرمجة المرتبطة بعلوم البيانات؟**  
ج: لغات مثل Python وSQL وكمان أدوات التحليل وبناء لوحات المتابعة.  

**س: عرفني ازاي بيستخدم قسم علوم البيانات عملياً في الشركات؟**  
ج: في تنظيف البيانات وتجهيزها، وتحليل سلوك العملاء والمبيعات، وبناء لوحات المتابعة (Dashboards)، وتدريب نماذج تتنبأ بالاتجاهات المستقبلية.  

**س: قولي ايه الفرق الوظيفي العام بين تحليل البيانات الخام وبناء النماذج التنبؤية؟**  
ج: تحليل البيانات ولوحات المتابعة يوضح ما حدث وسلوك العملاء والمبيعات، بينما النماذج التنبؤية تساعد على توقع الاتجاهات المستقبلية لدعم القرار.  

**س: احكيلي عن الفايدة الكبرى اللي يقدمها علم البيانات للمؤسسات؟**  
ج: تحويل الأرقام والجداول الخام إلى قرارات دقيقة تقلل المخاطر وتزيد الكفاءة في مختلف القطاعات.  

**س: قولي ليه بيتميز قسم علوم البيانات بمرونة عالية في سوق العمل؟**  
ج: عشان البيانات موجودة في قطاعات متعددة مثل البنوك، والصحة، والتجارة الإلكترونية، والاتصالات، وكمان بيدي العمل عن بُعد أو كـ Freelancer بسهولة نسبية.  

**س: عرفني يقتصر مجال علوم البيانات على قطاع التكنولوجيا فقط؟**  
ج: لا، بل يتسم بمرونة كبيرة ويمتد إلى البنوك، والصحة، والتجارة الإلكترونية، والاتصالات وغيرها.  

**س: قولي قد ايه ملاءمة علوم البيانات للعمل الحر (Freelance) أو عن بُعد؟**  
ج: مناسبة جداً مقارنة بكثير من التخصصات المعتمدة على معدات مادية ثابتة.  

**س: عرفني ايه القاعدة الذهبية التي تعبر عن تأثير جودة البيانات في هذا المجال؟**  
ج: «بيانات سيئة = قرارات خاطئة»؛ فجودة النتائج تعتمد كلياً على جودة البيانات.  

**س: قولي ايه أبرز العيوب أو التحديات العملية لعلوم البيانات؟**  
ج: الاعتماد الكلي على جودة البيانات، والحاجة للتعلم المستمر بسبب سرعة تطور الأدوات والمكتبات، وأن تنظيف البيانات قد يكون مرهقاً ويستهلك وقتاً كبيراً.  

**س: عرفني ليه يمثل تنظيف البيانات تحدياً للمبتدئين والمحترفين؟**  
ج: لأنه يمثل نسبة كبيرة من الوقت وقد يكون مرهقاً، ومع ذلك بدونه تصبح التحليلات والنماذج غير دقيقة.  

**س: عرفني امتى يكون قسم علوم البيانات خياراً مناسباً لشخص؟**  
ج: لما يميل إلى الأرقام والإحصاء والبرمجة ويحب استخراج القرارات العملية من البيانات.  

### ⚙️ الميكاترونكس / Mechatronics (16)

**س: قولي عن قسم الميكاترونكس**  
ج: قسم تكنولوجيا الميكاترونكس ⚙️ بيجمع بين الميكانيكا والكهربا والإلكترونيات والبرمجة، وبتتعلم تصميم وتشغيل الأنظمة الذكية زي الروبوتات وخطوط الإنتاج الآلية. قسم عملي وممتع لو بتحب تشتغل بإيدك. ✨  
**Q: Tell me about the Mechatronics program**  
A: The Mechatronics Technology program ⚙️ combines mechanics, electricity, electronics and programming, and you learn to design and operate smart systems such as robots and automated production lines. It is a practical, enjoyable program if you like working with your hands. ✨

**س: مستقبل قسم الميكاترونكس ايه والشغل بتاعه**  
ج: مستقبل الميكاترونكس قوي ⚙️: خريجه بيشتغل مهندس ميكاترونكس، أو مهندس صيانة وتشغيل، أو فني أنظمة آلية وروبوتات، في المصانع وشركات الأجهزة والطاقة وخطوط الإنتاج. والمصانع الحديثة كلها محتاجة التخصص ده. 💡  
**Q: What is the future of Mechatronics and its jobs?**  
A: The future of Mechatronics is strong ⚙️: its graduates work as mechatronics engineers, maintenance and operations engineers, or automated systems and robotics technicians, in factories, equipment companies, energy companies and production lines. Modern factories all need this specialty. 💡

**س: قسم الميكاترونكس بيدرس ايه**  
ج: في قسم الميكاترونكس 📖 هتتعلم الميكانيكا، والدوائر الكهربائية والإلكترونية، والتحكم الآلي، والبرمجة والمتحكمات، وأساسيات الروبوتات، والتصميم ببرامج الهندسة. 👌  
**Q: What does the Mechatronics program study?**  
A: In the Mechatronics program 📖 you will learn mechanics, electrical and electronic circuits, automatic control, programming and microcontrollers, robotics basics, and design with engineering software. 👌

**س: ايه المهارات اللي هكتسبها من الميكاترونكس**  
ج: خريج الميكاترونكس 💡 بيطلع بمهارات قوية: فهم الأنظمة الميكانيكية والكهربائية، والبرمجة والتحكم، وتشخيص الأعطال وصيانتها، والعمل في ورش ومعامل، وحل المشكلات العملية. 👌  
**Q: What skills will I gain from Mechatronics?**  
A: A Mechatronics graduate 💡 leaves with strong skills: understanding mechanical and electrical systems, programming and control, diagnosing faults and maintaining them, working in workshops and labs, and solving practical problems. 👌

**س: قسم الميكاترونكس مناسب لمين**  
ج: الميكاترونكس مناسب ليك 😊 لو بتحب تفك وتركّب، وبتحب الميكانيكا والكهربا مع بعض، وبتحب تشتغل عملي في ورش ومعامل أكتر من الحفظ. 💡  
**Q: Who is the Mechatronics program suitable for?**  
A: Mechatronics suits you 😊 if you love taking things apart and putting them together, you like mechanics and electricity together, and you prefer practical work in workshops and labs over memorising. 💡

**س: الميكاترونكس بيشتغل فين**  
ج: خريج الميكاترونكس بيشتغل ⚙️ في المصانع وخطوط الإنتاج، وشركات الأجهزة الكهربائية، وشركات الطاقة، وورش الصيانة، وشركات الأتمتة والروبوتات. ✨  
**Q: Where do Mechatronics graduates work?**  
A: Mechatronics graduates work ⚙️ in factories and production lines, electrical equipment companies, energy companies, maintenance workshops, and automation and robotics companies. ✨

**س: عرفني ازاي تستجيب أنظمة الميكاترونكس للبيئة المحيطة بها؟**  
ج: عبر المستشعرات التي تلتقط الإشارات ووحدات التحكم والبرمجة التي تشغّل المحركات والأجزاء الميكانيكية.  

**س: كلمني عن الدور اللي تلعبه الأذرع الروبوتية في هذا المجال؟**  
ج: تمثل تطبيقاً عملياً يجمع بين الحركة الميكانيكية الدقيقة والتحكم والبرمجة لأداء مهام متكررة أو دقيقة.  

**س: احكيلي عن الفايدة الأساسية لتطبيقات الميكاترونكس في الصناعة؟**  
ج: رفع سرعة ودقة التصنيع وتقليل الاعتماد على الأعمال الشاقة أو الخطرة يدوياً.  

**س: كلمني عن مميزات قسم الميكاترونكس؟**  
ج: يفتح الباب أمام مجالات حديثة كالروبوتات والأتمتة الصناعية، ويجمع بين العمل الملموس والبرمجة والتحكم، ويدعم تطوير المصانع الحديثة.  

**س: عرفني ازاي يسهم الميكاترونكس في تقليل المخاطر المهنية؟**  
ج: عبر أتمتة المهام الشاقة أو الخطرة التي كان يؤديها العنصر البشري يدوياً.  

**س: قولي ليه قد يشعر الطالب بالتشتت في بداية دراسة الميكاترونكس؟**  
ج: لأنه بيحتاج إلماماً بأكثر من تخصص (ميكانيكا، إلكترونيات، تحكم، برمجة) في الوقت نفسه.  

**س: عرفني ايه أبرز عيوب التجارب والنماذج الأولية في الميكاترونكس؟**  
ج: ارتفاع تكلفة العتاد (Hardware) مثل المستشعرات والمواتير والقطع الميكانيكية والإلكترونية.  

**س: قولي ليه تعتبر صيانة أعطال أنظمة الميكاترونكس أكثر تعقيداً؟**  
ج: عشان العطل قد بيحتاج فحصاً ميكانيكياً وإلكترونياً وبرمجياً معاً لتحديد سببه بدقة.  

**س: احكيلي عن تحدٍ يُلخّص طبيعة الميكاترونكس؟**  
ج: تعدد التخصصات وتكلفة العتاد.  

**س: قولي لمين يناسب تخصص الميكاترونكس أكثر؟**  
ج: لمن يفضل الجمع بين البرمجة والأنظمة الملموسة والروبوتات وأتمتة خطوط الإنتاج.  

### 🚗 الأوتوترونكس / Autotronics (18)

**س: قولي عن قسم الاوتوتронكس**  
ج: قسم تكنولوجيا الأوتوترونكس 🚗 بيدرّسك إلكترونيات وكهربا السيارات الحديثة، وأنظمة الحقن والإشعال والفرامل والتحكم، والتشخيص بأجهزة الكمبيوتر، والسيارات الهجينة والكهربائية. قسم ممتاز لو بتحب العربيات والتكنولوجيا. ✨  
**Q: Tell me about the Autotronics program**  
A: The Autotronics Technology program 🚗 teaches you the electronics and electricity of modern cars, injection, ignition, braking and control systems, computer diagnosis, and hybrid and electric cars. It is an excellent program if you love cars and technology. ✨

**س: مستقبل قسم الاوتوتронكس ايه والشغل بتاعه**  
ج: مستقبل الأوتوترونكس ممتاز 🚗: خريجه بيشتغل فني تشخيص أعطال سيارات، أو مهندس إلكترونيات سيارات، أو مسؤول صيانة في التوكيلات ومراكز الخدمة، ومع انتشار السيارات الكهربائية الطلب عليه بيزيد كل سنة. 💡  
**Q: What is the future of Autotronics and its jobs?**  
A: The future of Autotronics is excellent 🚗: its graduates work as car fault diagnosis technicians, car electronics engineers, or maintenance officers in dealerships and service centres, and with the spread of electric cars, demand keeps growing every year. 💡

**س: قسم الاوتوتронكس بيدرس ايه**  
ج: في قسم الأوتوترونكس 📖 هتتعلم ميكانيكا وكهربا السيارات، والإلكترونيات والحساسات، وأنظمة الحقن والإشعال، والتشخيص بالكمبيوتر، والسيارات الهجينة والكهربائية. 👌  
**Q: What does the Autotronics program study?**  
A: In the Autotronics program 📖 you will learn car mechanics and electricity, electronics and sensors, injection and ignition systems, computer diagnosis, and hybrid and electric cars. 👌

**س: ايه المهارات اللي هكتسبها من الاوتوتронكس**  
ج: خريج الأوتوترونكس 💡 بيطلع بمهارات قوية: تشخيص أعطال السيارات الحديثة، والتعامل مع أجهزة الفحص، وفهم إلكترونيات السيارات، وصيانة الأنظمة الكهربائية، والتعامل مع العملاء في مراكز الخدمة. 👌  
**Q: What skills will I gain from Autotronics?**  
A: An Autotronics graduate 💡 leaves with strong skills: diagnosing faults in modern cars, using diagnostic devices, understanding car electronics, maintaining electrical systems, and dealing with customers in service centres. 👌

**س: قسم الاوتوتронكس مناسب لمين**  
ج: الأوتوترونكس مناسب ليك 😊 لو بتحب العربيات، وبتحب تفهم ازاي بتشتغل، وبتحب الشغل العملي في ورش ومراكز صيانة، وعندك اهتمام بالإلكترونيات. 💡  
**Q: Who is the Autotronics program suitable for?**  
A: Autotronics suits you 😊 if you love cars, you enjoy understanding how they work, you like practical work in workshops and maintenance centres, and you are interested in electronics. 💡

**س: الاوتوتронكس بيشتغل فين**  
ج: خريج الأوتوترونكس بيشتغل 🚗 في توكيلات السيارات ومراكز الصيانة، وورش السيارات الحديثة، وشركات قطع الغيار، وشركات النقل، وكمان يقدر يفتح ورشة خاصة بيه. ✨  
**Q: Where do Autotronics graduates work?**  
A: Autotronics graduates work 🚗 in car dealerships and maintenance centres, modern car workshops, spare parts companies and transport companies, and they can also open their own workshop. ✨

**س: عرفني ايه علاقة قسم الأوتوترونكس بقسم الميكاترونكس؟**  
ج: الأوتوترونكس فرع متخصص من الميكاترونكس يركز تحديداً على الأنظمة الإلكترونية والكهربية والتحكم الذكي في السيارات والمركبات الحديثة.  

**س: عرفني ايه أبرز الأنظمة والتقنيات اللي يعمل عليها مهندس الأوتوترونكس؟**  
ج: أنظمة حقن الوقود، وحساسات السيارة، ووحدات التحكم الإلكترونية (ECUs)، وأنظمة الفرامل الذكية، والقيادة المساعدة، والسيارات الكهربائية والهجينة.  

**س: قولي ايه وظيفة وحدات التحكم الإلكترونية (ECUs) في سياق الأوتوترونكس؟**  
ج: إدارة ومراقبة الأنظمة والوظائف الإلكترونية والذكية داخل السيارة بناءً على قراءات الحساسات والبرمجة.  

**س: قولي ايه الفوائد الرئيسية للأوتوترونكس في مجال المركبات؟**  
ج: تحسين أمان السيارات، وتقليل استهلاك الوقود والانبعاثات، وتشخيص الأعطال بدقة وسرعة.  

**س: عرفني ليه يزداد الطلب على تخصص الأوتوترونكس مع تطور قطاع السيارات؟**  
ج: بسبب انتشار السيارات الذكية والكهربائية والهجينة واعتمادها المتزايد على الإلكترونيات ووحدات التحكم والحساسات.  

**س: قولي فين تتركز مجالات العمل الواضحة لخريجي الأوتوترونكس؟**  
ج: في مراكز الصيانة المتقدمة، والتوكيلات، ومصانع السيارات.  

**س: عرفني ازاي يسهم الأوتوترونكس في الجوانب البيئية للسيارات؟**  
ج: عبر تحسين كفاءة التشغيل وأنظمة التحكم مما ببيساعد على تقليل استهلاك الوقود والانبعاثات.  

**س: قولي ايه أبرز ايه يميز الأوتوترونكس في المقارنة السريعة؟**  
ج: التخصص الدقيق والواضح في إلكترونيات وتشخيص أنظمة المركبات الحديثة.  

**س: كلمني عن عيب يرتبط بنطاق عمل الأوتوترونكس؟**  
ج: ارتباطه أساساً بقطاع السيارات والمركبات أكثر من القطاعات الأخرى.  

**س: عرفني ايه التحدي المادي المرتبط بتشخيص وبرمجة السيارات الحديثة؟**  
ج: ارتفاع أسعار أجهزة الفحص والبرمجة المتخصصة للسيارات الحديثة.  

**س: قولي ليه يحتاج العاملون في الأوتوترونكس إلى تحديث مهاراتهم باستمرار؟**  
ج: عشان تقنيات المركبات وأنظمة التحكم والسيارات الكهربائية تتغير بسرعة.  

**س: عرفني امتى يكون الأوتوترونكس خياراً مثالياً للطالب؟**  
ج: لما يجمع بين شغف السيارات والمركبات وبين الإلكترونيات والبرمجة وتشخيص الأعطال.  

### 🎛️ أنظمة التحكم الصناعية / Industrial Control Systems (6)

**س: قولي عن قسم انظمة التحكم الصناعيه**  
ج: قسم تكنولوجيا أنظمة التحكم الصناعية 🎛️ بيدرّسك التحكم في خطوط الإنتاج والمصانع، وأنظمة PLC و SCADA والحساسات، وبتتعلم تشغّل وتراقب وتطوّر أنظمة الإنتاج الآلية. قسم أساسي في أي مصنع حديث. ✨  
**Q: Tell me about the Industrial Control Systems program**  
A: The Industrial Control Systems Technology program 🎛️ teaches you how to control production lines and factories, PLC and SCADA systems and sensors, and you learn to operate, monitor and develop automated production systems. It is an essential program in any modern factory. ✨

**س: مستقبل قسم التحكم الصناعي ايه والشغل بتاعه**  
ج: مستقبل التحكم الصناعي قوي 🎛️: خريجه بيشتغل مهندس تحكم صناعي، أو مهندس أتمتة، أو فني تشغيل وصيانة خطوط إنتاج، في المصانع وشركات الأغذية والأدوية والبتروكيماويات والطاقة. 💡  
**Q: What is the future of Industrial Control and its jobs?**  
A: The future of Industrial Control is strong 🎛️: its graduates work as industrial control engineers, automation engineers, or production line operation and maintenance technicians, in factories and food, pharmaceutical, petrochemical and energy companies. 💡

**س: قسم التحكم الصناعي بيدرس ايه**  
ج: في قسم التحكم الصناعي 📖 هتتعلم أساسيات الكهربا والإلكترونيات، وأنظمة PLC، وأنظمة SCADA للمراقبة، والحساسات والمشغلات، وشبكات المصانع الصناعية. 👌  
**Q: What does the Industrial Control program study?**  
A: In the Industrial Control program 📖 you will learn electricity and electronics basics, PLC systems, SCADA monitoring systems, sensors and actuators, and industrial factory networks. 👌

**س: ايه المهارات اللي هكتسبها من التحكم الصناعي**  
ج: خريج التحكم الصناعي 💡 بيطلع بمهارات قوية: برمجة أنظمة PLC، ومراقبة خطوط الإنتاج، وتشخيص الأعطال الصناعية، والتعامل مع الحساسات وأنظمة الأتمتة، والعمل داخل بيئة المصانع. 👌  
**Q: What skills will I gain from Industrial Control?**  
A: An Industrial Control graduate 💡 leaves with strong skills: programming PLC systems, monitoring production lines, diagnosing industrial faults, dealing with sensors and automation systems, and working inside factory environments. 👌

**س: قسم التحكم الصناعي مناسب لمين**  
ج: التحكم الصناعي مناسب ليك 😊 لو بتحب الكهربا والأنظمة، وبتحب تشتغل في مصانع وخطوط إنتاج، وعندك اهتمام بالأتمتة والتكنولوجيا الصناعية. 💡  
**Q: Who is the Industrial Control program suitable for?**  
A: Industrial Control suits you 😊 if you love electricity and systems, you enjoy working in factories and production lines, and you are interested in automation and industrial technology. 💡

**س: التحكم الصناعي بيشتغل فين**  
ج: خريج التحكم الصناعي بيشتغل 🎛️ في المصانع وخطوط الإنتاج، وشركات الأغذية والأدوية، وشركات البتروكيماويات، ومحطات الطاقة، وشركات الأتمتة الصناعية. ✨  
**Q: Where do Industrial Control graduates work?**  
A: Industrial Control graduates work 🎛️ in factories and production lines, food and pharmaceutical companies, petrochemical companies, power stations, and industrial automation companies. ✨

### 👕 تكنولوجيا الملابس الجاهزة / Ready-made Garments Technology (17)

**س: قولي عن قسم تكنولوجيا الملابس الجاهزه**  
ج: قسم تكنولوجيا الملابس الجاهزة 👕 بيدرّسك تصميم وإنتاج الملابس، من رسم الباترون والقص والخياطة لحد مراقبة الجودة وإدارة خطوط الإنتاج في مصانع الملابس. قسم عملي ومطلوب في صناعة النسيج والتصدير. ✨  
**Q: Tell me about the Ready-made Garments Technology program**  
A: The Ready-made Garments Technology program 👕 teaches you clothing design and production, from pattern drawing, cutting and sewing to quality control and managing production lines in garment factories. It is a practical program in demand in the textile and export industry. ✨

**س: مستقبل قسم الملابس الجاهزه ايه والشغل بتاعه**  
ج: مستقبل الملابس الجاهزة ممتاز 👕: خريجه بيشتغل مصمم ملابس، أو مهندس إنتاج في مصانع الملابس، أو مسؤول جودة، أو مشرف خط إنتاج، في مصانع النسيج والملابس وشركات التصدير. ومصر من أكبر الدول المصدّرة للملابس. 💡  
**Q: What is the future of Garments Technology and its jobs?**  
A: The future of Garments Technology is excellent 👕: its graduates work as clothing designers, production engineers in garment factories, quality officers, or production line supervisors, in textile and garment factories and export companies. Egypt is one of the biggest garment exporters. 💡

**س: قسم الملابس الجاهزه بيدرس ايه**  
ج: في قسم الملابس الجاهزة 📖 هتتعلم رسم الباترون، والقص والخياطة، وتصميم الملابس، وأنواع الأقمشة، ومراقبة الجودة، وإدارة خطوط الإنتاج. 👌  
**Q: What does the Garments Technology program study?**  
A: In the Garments Technology program 📖 you will learn pattern drawing, cutting and sewing, clothing design, fabric types, quality control, and production line management. 👌

**س: ايه المهارات اللي هكتسبها من الملابس الجاهزه**  
ج: خريج الملابس الجاهزة 💡 بيطلع بمهارات قوية: تصميم الملابس ورسم الباترون، والخياطة والقص، وفهم الأقمشة، ومراقبة الجودة، وإدارة الإنتاج، والذوق الفني في التصميم. 👌  
**Q: What skills will I gain from Garments Technology?**  
A: A Garments Technology graduate 💡 leaves with strong skills: clothing design and pattern drawing, sewing and cutting, understanding fabrics, quality control, production management, and artistic taste in design. 👌

**س: قسم الملابس الجاهزه مناسب لمين**  
ج: الملابس الجاهزة مناسب ليك 😊 لو بتحب التصميم والأزياء، وبتحب تشتغل بإيدك، وعندك ذوق فني، وبتحب تشوف منتج حقيقي بيطلع من إيدك. 💡  
**Q: Who is the Garments Technology program suitable for?**  
A: Garments Technology suits you 😊 if you love design and fashion, you enjoy working with your hands, you have artistic taste, and you like seeing a real product come out of your hands. 💡

**س: الملابس الجاهزه بيشتغل فين**  
ج: خريج الملابس الجاهزة بيشتغل 👕 في مصانع الملابس والنسيج، وشركات التصدير، وورش التصميم، ومحلات وبراندات الملابس، وكمان يقدر يفتح مشروع خاص بيه في التصميم والإنتاج. ✨  
**Q: Where do Garments Technology graduates work?**  
A: Garments Technology graduates work 👕 in clothing and textile factories, export companies, design workshops, clothing shops and brands, and they can also start their own design and production business. ✨

**س: قولي ايه المراحل اللي يغطيها قسم الملابس الجاهزة؟**  
ج: تبدأ من الفكرة والتصميم والباترون واختيار الخامات، وتصل إلى القص والحياكة ومراقبة الجودة وإدارة خطوط الإنتاج.  

**س: عرفني ازاي بيستخدم تخصص الملابس الجاهزة عملياً؟**  
ج: في عمل الباترون (يدوياً أو ببرامج CAD)، وحساب تكلفة واستهلاك الأقمشة، وضبط جودة الغرز والتقفيل، وإدارة سلاسل الإنتاج في المصانع.  

**س: كلمني عن دور برامج CAD في مجال الملابس الجاهزة؟**  
ج: ببتستخدم في عمل الباترون وتطويره بدقة وكمان الأساليب اليدوية.  

**س: عرفني ايه المقصود بمراقبة الجودة في الملابس الجاهزة؟**  
ج: ضبط جودة الخامات والغرز والتقفيل لضمان ثبات مستوى المنتج النهائي.  

**س: احكيلي عن الفايدة الأساسية لإدارة إنتاج الملابس الجاهزة بشكل سليم؟**  
ج: إنتاج ملابس بجودة ثابتة وتكلفة مدروسة وبكميات مناسبة للسوق المحلي والتصدير.  

**س: قولي ليه يعتبر قطاع الملابس الجاهزة حيوياً ومستمراً؟**  
ج: عشان الملابس من الاحتياجات الأساسية والتجارية الدائمة التي لا ينقطع الطلب عليها.  

**س: عرفني ازاي يجمع قسم الملابس الجاهزة بين الجوانب المختلفة؟**  
ج: يجمع بين الحس الفني/التصميمي (مثل التصميم والباترون) والإدارة الهندسية للإنتاج وضبط الجودة والتكاليف.  

**س: قولي ايه الفرص المهنية المتنوعة المتاحة في هذا القسم؟**  
ج: العمل في المصانع وخطوط الإنتاج، أو التوجه نحو إنشاء علامة تجارية أو مشروع خاص.  

**س: احكيلي عن التحديات المالية والتشغيلية في صناعة الملابس الجاهزة؟**  
ج: قد تكون هوامش الربح في بعض مراحل التصنيع تنافسية مع ارتفاع ضغط مواعيد التسليم.  

**س: قولي على ماذا يعتمد هذا القطاع بشكل كبير في سوق العمل؟**  
ج: على توافر الخامات والعمالة الفنية في سوق العمل.  

**س: عرفني ازاي تؤثر العوامل الخارجية في قسم الملابس الجاهزة؟**  
ج: يتأثر بتغيرات الموضة والمواسم وسلاسل التوريد.  

### 🎒 الحياة الجامعية والأسئلة الشائعة / Student Life & FAQs (15)

**س: الدراسه في الجامعه فيها تدريب عملي**  
ج: أيوه 😊، الدراسة في الجامعة عملية بطبيعتها، وبتشتغل في معامل وورش ومشاريع تطبيقية طول الدراسة، وده بيجهّزك للتدريب والشغل في الشركات والمصانع بعد كده. ولأي تفاصيل رسمية عن التدريب، اسأل شؤون الطلاب. 💡  
**Q: Is there practical training at HITU?**  
A: Yes 😊, study at the university is practical by nature. You work in labs, workshops and applied projects throughout your studies, which prepares you for training and work in companies and factories afterwards. For any official training details, ask Student Affairs. 💡

**س: ايه نصايح الاسبوع الاول في الجامعه**  
ج: نصايح أول أسبوع 🎒: احضر المحاضرات من أول يوم، واتعرف على زمايلك ودكاترتك، واعرف مكان شؤون الطلاب والمكتبة والمعامل، وخلّي ورقك كامل ومتأكد من جدولك، وما تتكسفش تسأل عن أي حاجة. البداية الصح بتفرق كتير. 😊  
**Q: What are the first week tips for a new student?**  
A: First week tips 🎒: attend lectures from day one, meet your classmates and lecturers, learn where Student Affairs, the library and the labs are, keep your papers complete and confirm your timetable, and never feel shy to ask about anything. A good start makes a big difference. 😊

**س: ازاي اتواصل مع الجامعه**  
ج: أفضل طريقة للتواصل 📞 هي تروح شؤون الطلاب في الجامعة على عنوان 39 شارع السواح، الأميرية، القاهرة، أو تتابع الموقع الرسمي hitu.edu.eg لأي إعلان رسمي. ⚠️ ما تعتمدش على أرقام منشورة في صفحات غير رسمية، واتأكد دايماً من المصدر الرسمي. 👌  
**Q: How can I contact HITU?**  
A: The best way to contact the university 📞 is to visit Student Affairs at 39 El-Sawah Street, Amiriya, Cairo, or follow the official site hitu.edu.eg for any official announcement. ⚠️ Do not rely on numbers published on unofficial pages, and always confirm from the official source. 👌

**س: ازاي اتاكد ان المعلومات دي صحيحه**  
ج: عشان تتأكد من أي معلومة 💡 ارجع للمصادر الرسمية: الموقع الرسمي hitu.edu.eg، وشؤون الطلاب في الجامعة، ومكتب التنسيق لأي حاجة تخص الترشيح والحدود الدنيا. وأي مصاريف أو حدود قبول لازم تتأكد منها كل سنة قبل ما تعتمد عليها. ⚠️  
**Q: How can I verify this information?**  
A: To verify any information 💡, go back to the official sources: the official site hitu.edu.eg, Student Affairs at the university, and the Tansik office for anything about nomination and minimum scores. Any fees or admission limits must be confirmed every year before you rely on them. ⚠️

**س: لو مش عارف اختار قسم اعمل ايه**  
ج: لو محتار بين الأقسام 😊 جرّب الطريقة دي: اسألني عن كل قسم بيدرس ايه وشغله ايه، وقارن بينهم، وشوف بتحب ايه وشاطر في ايه. وممكن كمان تسأل خريجين وطلاب في الأقسام دي عن تجربتهم. القرار الصح بييجي من المعرفة، مش من التخمين. 💡  
**Q: What if I do not know which department to choose?**  
A: If you are confused between programs 😊, try this: ask me about each program, what it studies and what jobs it leads to, compare them, and see what you love and what you are good at. You can also ask graduates and students in those programs about their experience. The right choice comes from knowledge, not guessing. 💡

**س: هل في سكن للطلاب**  
ج: معنديش معلومة رسمية مؤكدة عن سكن جامعي في HITU ⚠️، فالأفضل تسأل شؤون الطلاب في الجامعة مباشرة أو تتابع الموقع الرسمي hitu.edu.eg، عشان تاخد الإجابة الصح من المصدر الرسمي. 👌  
**Q: Is there student housing at HITU?**  
A: I do not have a confirmed official answer about university housing at HITU ⚠️, so it is best to ask Student Affairs at the university directly or follow the official site hitu.edu.eg, so you get the correct answer from the official source. 👌

**س: هل في انشطه طلابيه في الجامعه**  
ج: الأنشطة الطلابية 🎒 بتختلف من سنة للتانية، فالأفضل تسأل شؤون الطلاب أو تتابع إعلانات الجامعة الرسمية عشان تعرف الأنشطة المتاحة السنة دي. والمشاركة في الأنشطة بتفيدك في مهاراتك وعلاقاتك. 😊  
**Q: Are there student activities at HITU?**  
A: Student activities 🎒 vary from year to year, so it is best to ask Student Affairs or follow the official university announcements to know what is available this year. Joining activities helps your skills and your network. 😊

**س: ايه الفرق بين الدبلوم والبكالوريوس**  
ج: الفرق ببساطة 📖: الدبلوم بتاخده بعد أول سنتين في نظام 2+2، والبكالوريوس التكنولوجي بتاخده بعد 4 سنين إجمالي لما تكمل السنتين التانيين حسب قواعد البرنامج. الدبلوم شهادة، والبكالوريوس درجة أعلى بتفتح فرص شغل أكتر. ✨  
**Q: What is the difference between the diploma and the bachelor degree?**  
A: The difference is simple 📖: the diploma comes after the first two years in the 2+2 system, and the Technological Bachelor comes after four years in total when you complete the other two years, subject to the program rules. The diploma is a qualification, and the bachelor is a higher degree that opens more job opportunities. ✨

**س: الجامعه بتقبل ثانويه عامه ولا دبلوم بس**  
ج: الجامعة بتقبل الثانوية العامة والدبلوم الفني المعتمد 😊، والقبول بيكون عن طريق التنسيق الإلكتروني حسب المجموع والرغبات. ومن المؤشرات اللي فاتت: ثانوية عامة علمي رياضة حوالي 63.7%، ودبلوم 3 سنوات حوالي 95.57%، ودبلوم 5 سنوات حوالي 85%، ودي مؤشرات السنة اللي فاتت بس، والحد النهائي بيتحدد كل سنة من التنسيق. 💡  
**Q: Does HITU accept Thanaweya Amma or only technical diplomas?**  
A: The university accepts Thanaweya Amma and approved technical diplomas 😊, and admission is through the electronic Tansik based on score and wishes. Last-year indicators were: about 63.7% for Thanaweya Amma science-math, about 95.57% for a 3-year diploma, and about 85% for a 5-year diploma. These are last-year indicators only, and the final limits are set by Tansik each year. 💡

**س: احكيلي في سكن للطلبة المغتربين؟**  
ج: مفيش إعلان رسمي عن سكن جامعي في المصادر المتاحة، فاسأل شؤون الطلاب (مبنى G) عن السكن والبدائل المتاحة للمغتربين.  

**س: قولي الحضور والغياب نظامه ايه؟**  
ج: الحضور مهم جدًا خصوصًا في الورش والمعامل لأن الدراسة عملية بنسبة 60%، وقواعد الغياب بتتحدد من الكلية، فاسأل شؤون الطلاب أو إدارة القسم عن التفاصيل.  

**س: احكيلي الامتحانات في الجامعة عاملة ازاي؟**  
ج: التقييم بيجمع بين العملي والنظري والورش والمشاريع، وتفاصيل الامتحانات ومواعيدها بتنزل من الكلية كل ترم، فتابع المنصة وشؤون الطلاب.  

**س: عرفني في أنشطة طلابية أو اتحاد طلبة؟**  
ج: الأنشطة الطلابية بتتعلن من الكلية وشؤون الطلاب، فاسألهم عن الأنشطة والفرق المتاحة في السنة دي.  

**س: قولي أقدر أشتغل وأنا بدرس؟**  
ج: الدراسة عملية ومحتاجة حضور في الورش والمعامل، فلو هتشتغل اختار شغل مرن ومتأثرش على حضورك ودراستك، والأولوية للجامعة.  

**س: احكيلي لو رسبت في مادة أعمل ايه؟**  
ج: لو رسبت في مادة اسأل شؤون الطلاب وإدارة القسم عن نظام إعادة المادة والمواعيد، لأن القواعد بتتحدد من الكلية.  

### 🙋 طالب جديد / New Student (18)

**س: أنا طالب جديد اعمل ايه في أول يوم**  
ج: أول يوم يا صديقي 🎒: احضر بدري، واعرف مكان قاعتك وجدولك من شؤون الطلاب، واتعرف على زمايلك، وخلي معاك بطاقتك وبطاقة الترشيح وورقك. ولو تهت اسأل أي حد في الجامعة، الكل هيساعدك. 😊  
**Q: What should I do on my first day at HITU?**  
A: On your first day 🎒: arrive early, find your classroom and timetable from Student Affairs, meet your classmates, and keep your ID, nomination card and papers with you. If you get lost, just ask anyone at the university — everyone will help. 😊

**س: اجيب معايا ايه أول يوم**  
ج: خد معاك أول يوم 📄: بطاقة الرقم القومي، وبطاقة الترشيح، وصور شخصية، ونسخ من شهادة الثانوية أو الدبلوم وشهادة الميلاد، وقلم ونوتة. وخلّي أصول الورق معاك للاطلاع بس. 👌  
**Q: What should I bring on my first day?**  
A: Bring on your first day 📄: your national ID, your nomination card, personal photos, copies of your Thanaweya or diploma certificate and birth certificate, plus a pen and a notebook. Keep the originals with you for checking only. 👌

**س: اعرف جدولي منين**  
ج: جدول المحاضرات 📅 بتعلنه الكلية قبل بداية الدراسة، وبتعرفه من شؤون الطلاب أو من لوحة إعلانات القسم، وتابع صفحة الجامعة الرسمية على فيسبوك لأي تحديث في الجدول. 💡  
**Q: How do I know my timetable?**  
A: Your lecture timetable 📅 is announced by the college before the term starts. You can get it from Student Affairs or your department's notice board, and follow the university's official Facebook page for any updates. 💡

**س: فين شؤون الطلاب**  
ج: شؤون الطلاب 📍 موجودة في مقر الجامعة، 39 شارع السواح، الأميرية، القاهرة، وهي المكان اللي تسأل فيه عن الورق والقبول والجداول وأي إجراء رسمي. 👌  
**Q: Where is Student Affairs?**  
A: Student Affairs 📍 is at the university campus, 39 El-Sawah Street, Amiriya, Cairo. It is the place to ask about papers, admission, timetables and any official procedure. 👌

**س: اعرف انا في قسم ايه ازاي**  
ج: قسمك بيتحدد من بطاقة الترشيح 🎓، ومن شؤون الطلاب تقدر تتأكد من القسم اللي اترشحت ليه، ولو عايز تعرف عن كل قسم قبل ما تختار، اسألني: كلمني عن قسم AI أو أي قسم تاني. 😊  
**Q: How do I know which department I am in?**  
A: Your department is shown on your nomination card 🎓, and Student Affairs can confirm the program you were nominated to. If you want to learn about each program first, ask me: tell me about the AI program or any other one. 😊

**س: لو تهت في الجامعة اسأل مين**  
ج: لو تهت أو عندك مشكلة 🆘 اسأل شؤون الطلاب، أو أي دكتور أو موظف في الجامعة، أو زمايلك الأكبر منك. وما تتكسفش تسأل أبدًا، ده حقك وكل الناس هناك عشان تساعدك. 😊  
**Q: Who do I ask if I get lost at the university?**  
A: If you get lost or have a problem 🆘, ask Student Affairs, any lecturer or staff member, or older students. Never feel shy to ask — it is your right, and everyone there is there to help you. 😊

**س: اوصل الجامعة ازاي**  
ج: عنوان الجامعة 📍 39 شارع السواح، الأميرية، القاهرة، في الكلية التكنولوجية بالقاهرة. اسأل عن أقرب محطة مترو أو مواصلات لمنطقة الأميرية قبل ما تروح أول مرة، وخلّي معاك العنوان مكتوب. 👌  
**Q: How do I get to the university?**  
A: The university address 📍 is 39 El-Sawah Street, Amiriya, Cairo, at the Technological College in Cairo. Check the nearest metro station or transport to Amiriya before your first visit, and keep the address written down. 👌

**س: نصايح أول أسبوع**  
ج: نصايح أول أسبوع 🎒: احضر كل المحاضرات من أول يوم، واتعرف على زمايلك ودكاترتك، واعرف مكان شؤون الطلاب والمكتبة والمعامل، وخلّي ورقك كامل، ونظّم وقتك من البداية. البداية الصح بتفرق كتير. 😊  
**Q: What are the first week tips for a new student?**  
A: First week tips 🎒: attend every lecture from day one, meet your classmates and lecturers, learn where Student Affairs, the library and the labs are, keep your papers complete, and organise your time from the start. A good start makes a big difference. 😊

**س: عرفني لمين تناسب جامعة حلوان التكنولوجية الدولية بشكل أكبر؟**  
ج: للطالب الذي يفضل التطبيق العملي والعمل الميداني والتقني على الحفظ والتلقين النظري.  

**س: قولي تناسب الجامعة طالباً يفضل الحفظ النظري فقط ولا يحب الورش والمعامل؟**  
ج: لا، عشان أساس الدراسة فيها عملي وميداني وتقني.  

**س: عرفني ايه اللي يحسم قرار طالب محتار بين كلية نظرية تقليدية وجامعة حلوان التكنولوجية الدولية؟**  
ج: رغبته في التطبيق العملي واكتساب المهارات التقنية والعمل في الورش والمصانع والارتباط المباشر بسوق العمل.  

**س: قولي ايه أول خطوة ينصح بها الطالب الجديد قبل بدء الدراسة؟**  
ج: اختيار التخصص المناسب لميوله العملية وتحديد المجمع الأقرب أو الأنسب لخطته من بين حلوان والأميرية وأسيوط.  

**س: عرفني ليه يُنصح الطالب الجديد بمراجعة أساسيات اللغة الإنجليزية والحاسب الآلي قبل الدراسة؟**  
ج: لتسهيل متابعة الأدوات والمصطلحات التقنية وللاستعداد لأي اختبار تحديد مستوى بسيط في بعض البرامج.  

**س: كلمني عن أهمية الالتزام بتعليمات السلامة والمواعيد في الورش والمعامل والمصانع؟**  
ج: عشان العمل الميداني والتدريب العملي يتطلبان دقة وانضباطاً منذ البداية كجزء أساسي من التأهيل.  

**س: عرفني المنصة بتاعة الجامعة أدخل عليها ازاي؟**  
ج: المنصة بتتفعل مع كود الطالب اللي بتستلمه من مبنى F، ولو واجهتك مشكلة في الدخول اسأل شؤون الطلاب في مبنى G عن رابط الدخول والخطوات.  

**س: قولي جدول المحاضرات بينزل امتى وفين؟**  
ج: الجداول بتنزل من الكلية كل ترم على المنصة، فتابع المنصة واسأل شؤون الطلاب لو الجدول لسه منزلش.  

**س: احكيلي لو عندي مشكلة في المنصة أو الكود أعمل ايه؟**  
ج: لو عندك مشكلة في المنصة أو كود الطالب روح مبنى F (استلام الأكواد والمنصة) أو اسأل شؤون الطلاب في مبنى G.  

**س: عرفني الدراسة بالعربي ولا بالإنجليزي؟**  
ج: لغة الدراسة بتتحدد من الكلية لكل برنامج، واسأل شؤون الطلاب أو إدارة القسم عن برنامجك بالتحديد.  

### 🏢 المباني والأماكن / Buildings & Places (6)

**س: عرفني ايه الموجود في مبنى G في الكلية؟**  
ج: في مبنى G توجد شؤون الطلبة.  

**س: قولي ايه الموجود في مبنى D في الكلية؟**  
ج: في مبنى D يوجد مكتب العميد والسكرتيرة، وهناك بيتم ختم إذن الدفع الخاص بالمصاريف. وأي شكاوى تكون في مكتب عميد الكلية، وهناك وكمان المهندسون والدكاترة.  

**س: احكيلي عن الموجود في مبنى F في الكلية؟**  
ج: في مبنى F بيتم استلام أكواد الطلاب اللازمة لدفع المصاريف، ووكمان المنصة.  

**س: قولي فين أختم إذن الدفع الخاص بالمصاريف؟**  
ج: في مبنى D عند مكتب العميد والسكرتيرة.  

**س: عرفني فين أقدم شكوى في الكلية؟**  
ج: في مبنى D في مكتب عميد الكلية.  

**س: قولي فين أحصل على كود الطالب لدفع المصاريف؟**  
ج: في مبنى F.  

### 🤝 احترام الجامعة / Respecting the University (6)

**س: ازاي احترم الدكاترة**  
ج: احترام الدكاترة 🤝 معناه تسمعهم في المحاضرة، وتسأل بأدب، وتلتزم بمواعيدك، وتقدّر مجهودهم في تعليمك. الدكتور مش بس بيشرح، ده بيشاركك خبرة سنين، فالاحترام بيفتح لك باب التعلم. 😊  
**Q: How do I respect my lecturers?**  
A: Respecting your lecturers 🤝 means listening in lectures, asking politely, keeping your appointments, and appreciating their effort in teaching you. A lecturer shares years of experience, and respect opens the door to learning. 😊

**س: ازاي اتعامل مع زمايلي باحترام**  
ج: احترام زمايلك 🤝 معناه تسمعهم من غير مقاطعة، وتساعد اللي محتاج مساعدة، وما تتريقش على حد، وتشتغل معاهم في المشاريع بروح فريق. الجامعة مش بس دراسة، دي مكان بتتعلم فيه تتعامل مع الناس. 😊  
**Q: How do I treat my classmates with respect?**  
A: Respecting your classmates 🤝 means listening without interrupting, helping whoever needs help, never mocking anyone, and working together on projects as a team. University is not only study — it is where you learn to deal with people. 😊

**س: ازاي احافظ على نظافة الجامعة**  
ج: نظافة الجامعة 🧹 مسؤوليتك انت كمان: ارمي الزبالة في مكانها، وحافظ على القاعات والمعامل نظيفة، وما تكتبش على الحيطان أو الديسكات. الجامعة بيتك التاني، ونظافتها بتعكس احترامك ليها. ✨  
**Q: How do I keep the university clean?**  
A: Keeping the university clean 🧹 is your responsibility too: throw rubbish in its place, keep lecture halls and labs clean, and do not write on walls or desks. The university is your second home, and its cleanliness reflects your respect for it. ✨

**س: ازاي احافظ على المعامل والأجهزة**  
ج: المعامل والأجهزة 🔬 أمانة في إيدك: استخدمها زي ما الدكتور يعلّمك، وبلّغ عن أي عطل بدل ما تخبيه، وما تاخدش حاجة مش بتاعتك. الأجهزة دي بتخدمك وبتخدم اللي بعدك، فحافظ عليها. 👌  
**Q: How do I take care of the labs and equipment?**  
A: Labs and equipment 🔬 are a trust in your hands: use them as your lecturer teaches you, report any fault instead of hiding it, and do not take anything that is not yours. This equipment serves you and those after you, so take care of it. 👌

**س: ايه قواعد الجامعة اللي لازم التزم بيها**  
ج: قواعد الجامعة 📋 بتحميك وبتحمي غيرك: الالتزام بمواعيد المحاضرات، واحترام الدكاترة والزملاء، والمحافظة على المكان والأجهزة، وعدم الغش في الامتحانات. اللي بيلتزم بالقواعد بيكسب احترام الكل. 💡  
**Q: What are the university rules I must follow?**  
A: University rules 📋 protect you and others: attending lectures on time, respecting lecturers and classmates, taking care of the place and equipment, and never cheating in exams. Whoever follows the rules earns everyone's respect. 💡

**س: ليه احترام الجامعة مهم**  
ج: احترام الجامعة وتقديرها ❤️ معناه إنك تقدّر الفرصة اللي جاتلك تتعلم في جامعة حكومية بتدرّس تخصصات حديثة، وتحافظ على سمعتها ومكانها، وتكون خريج يشرّفها. الجامعة بتديك علم ومستقبل، فأقل حاجة تقديرها واحترامها. ✨  
**Q: Why is respecting the university important?**  
A: Respecting and appreciating the university ❤️ means valuing the chance to study at a public university with modern programs, protecting its reputation, and becoming a graduate who honours it. The university gives you knowledge and a future, so the least you can do is respect it. ✨

### 👨‍🏫 قيادات الجامعة وتاريخها / University Leadership & History (9)

**س: كلمني عن تاريخ الجامعة**  
ج: جامعة حلوان التكنولوجية الدولية 🏛️ أُنشئت بقرار رئيس مجلس الوزراء رقم 2722 لسنة 2022 باسم جامعة مصر التكنولوجية الدولية، وبقرار مجلس الوزراء رقم 3988 لسنة 2024 اتغير اسمها لجامعة حلوان التكنولوجية الدولية، وهي جامعة تكنولوجية حكومية ضمن قانون الجامعات التكنولوجية رقم 72 لسنة 2019. ✨  
**Q: Tell me about the history of HITU**  
A: Helwan International Technological University 🏛️ was established by Prime Minister's Decree No. 2722 of 2022 as Misr International Technological University, and by Cabinet Decree No. 3988 of 2024 its name was changed to Helwan International Technological University. It is a public technological university under the Technological Universities Law No. 72 of 2019. ✨

**س: مين رئيس الجامعة**  
ج: رئيس الجامعة 🎓 هو د. السيد قنديل (Dr. Elsayed Kandil)، رئيس جامعة حلوان التكنولوجية الدولية. 👌  
**Q: Who is the president of HITU?**  
A: The president of the university 🎓 is Dr. Elsayed Kandil, President of Helwan International Technological University. 👌

**س: مين عميد الكلية**  
ج: عميد الكلية التكنولوجية بالقاهرة والمشرف الأكاديمي على الجامعة 🎓 هو د. أسامة القبيصي (Dr. Osama El-Qubaisi). 👌  
**Q: Who is the dean of the college?**  
A: The Dean of the Technological College in Cairo and Academic Supervisor of the university 🎓 is Dr. Osama El-Qubaisi. 👌

**س: مين وكلاء الكلية**  
ج: وكلاء الكلية 🎓 هم: د. حلمي الزغبي (Dr. Helmy El-Zoghbi)، وكيل الكلية، ود. الأمير محمد إمام منصور (Dr. Al-Amir Mohammed Imam Mansour)، وكيل الكلية لشؤون الخدمة والتدريب، ود. أشرف ميمي (Dr. Ashraf Mimi)، وكيل الكلية. 👌  
**Q: Who are the vice deans of the college?**  
A: The vice deans of the college 🎓 are Dr. Helmy El-Zoghbi, Vice Dean of the College, Dr. Al-Amir Mohammed Imam Mansour, Vice Dean for Community Service and Training Affairs, and Dr. Ashraf Mimi, Vice Dean of the College. 👌

**س: مين منسق قسم الذكاء الاصطناعي**  
ج: منسق برنامج تكنولوجيا الذكاء الاصطناعي 🤖 هو د. سيمون عزت (Dr. Simon Ezzat)، ومنسق برنامج تكنولوجيا علوم البيانات 📊 هو د. سيد الفار (Dr. Sayed El-Far). 👌  
**Q: Who coordinates the AI program?**  
A: The coordinator of the Artificial Intelligence Technology program 🤖 is Dr. Simon Ezzat, and the coordinator of the Data Science Technology program 📊 is Dr. Sayed El-Far. 👌

**س: مين منسقي باقي الأقسام**  
ج: منسقي باقي الأقسام 🎓: د. أحمد سويدان منسق الميكاترونكس، ود. عبير حسن منسقة الأمن السيبراني، ود. خالد مصطفى منسق الأوتوترونكس، ود. جولينا سمير رئيس قسم أنظمة التحكم الصناعية، ود. عزيزة التلاوي منسقة الملابس الجاهزة. 👌  
**Q: Who coordinates the other departments?**  
A: The other program coordinators 🎓: Dr. Ahmed Sweidan (Mechatronics), Dr. Abeer Hassan (Cyber Security), Dr. Khaled Mostafa (Autotronics), Dr. Golina Samir (Head of the Industrial Control Systems Department), and Dr. Aziza El-Telawi (Ready-made Garments). 👌

**س: مين دكتورة نجلاء**  
ج: الأسماء دي ذكرها قائد المشروع ضمن قيادات الجامعة، لكن لم نتحقق بشكل مستقل من مناصبهم في HITU ⚠️: د. نجلاء خلاف ظهر اسمها كمشرفة على أنشطة طلابية من غير منصب مؤكد، ولم نجد لدكتور شريف أو دكتورة هند زيادة صلة مؤكدة بـ HITU. للتأكد ارجع لشؤون الجامعة. 💡  
**Q: Who is Dr. Sherif?**  
A: These names were mentioned by the project leader among the university leadership, but we could not independently verify their positions at HITU ⚠️: Dr. Naglaa Khilaf appeared as a supervisor of student activities with no confirmed title, and no confirmed HITU link was found for Dr. Sherif or Dr. Hind Ziada. Please confirm with Student Affairs. 💡

**س: هو اسم الجامعة هيتغير**  
ج: المجلس الأعلى للتعليم التكنولوجي وافق على تغيير اسم الجامعة لجامعة العاصمة التكنولوجية الدولية (Capital International Technological University) ⚠️، لكن الإجراءات القانونية لسه مخلصتش، والاسم الحالي الرسمي لسه جامعة حلوان التكنولوجية الدولية HITU. 👌  
**Q: Will the university name change?**  
A: The Supreme Council for Technological Education has approved changing the university's name to Capital International Technological University ⚠️, but the legal procedures are not complete yet, and the current official name is still Helwan International Technological University (HITU). 👌

**س: مين رؤساء الأقسام السبعة**  
ج: رؤساء ومنسقو الأقسام السبعة في جامعة HITU 🎓: الذكاء الاصطناعي 🤖 د. سيمون عزت، وعلوم البيانات 📊 د. سيد الفار، والأمن السيبراني 🛡️ د. عبير حسن، والميكاترونكس ⚙️ د. أحمد سويدان، والأوتوترونكس 🚗 د. خالد مصطفى، وأنظمة التحكم الصناعية 🎛️ د. جولينا سمير، والملابس الجاهزة 👕 د. عزيزة التلاوي. 👌  
**Q: Who are the heads of the seven departments?**  
A: The heads and coordinators of the seven departments at HITU 🎓: Artificial Intelligence 🤖 Dr. Simon Ezzat, Data Science 📊 Dr. Sayed El-Far, Cyber Security 🛡️ Dr. Abeer Hassan, Mechatronics ⚙️ Dr. Ahmed Sweidan, Autotronics 🚗 Dr. Khaled Mostafa, Industrial Control Systems 🎛️ Dr. Golina Samir, and Ready-made Garments 👕 Dr. Aziza El-Telawi. 👌

### 🔗 الروابط الرسمية / Official Links (5)

**س: فين صفحة الجامعة على فيسبوك**  
ج: صفحة الجامعة الرسمية على فيسبوك 📘 هي: https://www.facebook.com/share/1DCWpGBJHM/ — تابعها لأخبار القبول والمصاريف والأقسام. ✨  
**Q: Where is the university Facebook page?**  
A: The university's official Facebook page 📘 is: https://www.facebook.com/share/1DCWpGBJHM/ — follow it for admission, fees and program news. ✨

**س: ايه الموقع الرسمي للجامعة**  
ج: الموقع الرسمي المعلن للجامعة 💻 هو hitu.edu.eg، ولو ما فتحش معاك فصفحة الفيسبوك الرسمية هي القناة الشغالة حالياً لأخبار الجامعة. ✨  
**Q: What is the official website of the university?**  
A: The university's announced official website 💻 is hitu.edu.eg, and if it does not open for you, the official Facebook page is currently the working channel for university news. ✨

**س: فين جروب الواتساب بتاع الجامعة**  
ج: رابط الواتساب 📱 لسه متضافش في دليلي، وهيتضاف لما يبعته قائد المشروع. لحد ما يتضاف، تابع صفحة الجامعة الرسمية على فيسبوك: https://www.facebook.com/share/1DCWpGBJHM/ 👌  
**Q: Where is the university WhatsApp link?**  
A: The WhatsApp link 📱 has not been added to Dalili yet, and it will be added when the project leader sends it. Until then, follow the university's official Facebook page: https://www.facebook.com/share/1DCWpGBJHM/ 👌

**س: فين انستجرام الجامعة**  
ج: روابط الإنستجرام والتليجرام 📸 لسه متضافتش في دليلي، وهتتضاف لما يبعتها قائد المشروع. لحد ما تتضاف، تابع صفحة الجامعة الرسمية على فيسبوك: https://www.facebook.com/share/1DCWpGBJHM/ 👌  
**Q: Where is the university Instagram?**  
A: The Instagram and Telegram links 📸 have not been added to Dalili yet, and they will be added when the project leader sends them. Until then, follow the university's official Facebook page: https://www.facebook.com/share/1DCWpGBJHM/ 👌

**س: اتواصل مع الجامعة ازاي**  
ج: تقدر تتواصل مع الجامعة 📞 من مقرها: 39 شارع السواح، الأميرية، القاهرة، أو تسأل في شؤون الطلاب عن أي إجراء، وتتابع صفحة الفيسبوك الرسمية: https://www.facebook.com/share/1DCWpGBJHM/ 👌  
**Q: How can I contact the university?**  
A: You can contact the university 📞 at its campus: 39 El-Sawah Street, Amiriya, Cairo, or ask Student Affairs about any procedure, and follow the official Facebook page: https://www.facebook.com/share/1DCWpGBJHM/ 👌
