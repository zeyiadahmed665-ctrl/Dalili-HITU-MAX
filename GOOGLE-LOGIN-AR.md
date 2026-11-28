# تسجيل الدخول بحساب Gmail (Google) في دليلي

## الأول: الملفات اللي اتغيرت
- `auth.py` ← ملف جديد (حطه جنب server.py)
- `server.py` ← سطرين بس اتزودوا (لو عندك نسختك المعدلة، زوّد السطرين دول بس):
  1. تحت `import llm` ضيف: `import auth`
  2. فوق السطر `app.mount("/static", ...)` ضيف: `app.include_router(auth.router)`
- `static/index.html` ← زرار تسجيل الدخول + سكريبت في الآخر
- `.env.example` ← متغيرين جداد

مفيش مكتبات جديدة (httpx موجودة أصلًا في requirements.txt).
لحد ما تحط الـ Client ID، الزرار مش بيظهر والموقع بيشتغل عادي.

## ثانيًا: تعمل Client ID من Google (بتاخد حوالي 10 دقايق)
(أسماء القوايم ممكن تختلف شوية حسب تحديثات جوجل)

1. افتح https://console.cloud.google.com وادخل بحساب Gmail بتاعك.
2. فوق جنب اسم المشروع اضغط **Select a project** ← **New Project**. سمّيه `Dalili` ← **Create**. وتأكد إنه اتختار.
3. من القايمة الجانبية: **APIs & Services** ← **OAuth consent screen** (أو **Google Auth Platform**) ← **Get started**.
   - App name: `Dalili HITU`
   - User support email: إيميلك
   - Audience: **External**
   - Contact email: إيميلك ← وافق على الشروط ← **Create**.
4. ادخل على **Clients** (أو **Credentials**) ← **Create Client** (أو Create Credentials ← OAuth client ID).
   - Application type: **Web application**
   - Name: `Dalili Web`
   - تحت **Authorized JavaScript origins** اضغط Add URI وحط:
     - رابط موقعك على Vercel بالظبط، مثال: `https://dalili-hitu-max.vercel.app` (من غير `/` في الآخر)
     - لو عندك دومين تاني حطه كمان
     - للتجربة على جهازك: `http://localhost:8000`
   - سيب **Authorized redirect URIs** فاضي (مش محتاجينه).
   - اضغط **Create**.
5. هيظهرلك **Client ID** شكله كده: `1234567890-abc...apps.googleusercontent.com`. انسخه. (الـ Client secret مش محتاجه ومتبعتوش لأي حد.)
6. مهم: من **Audience** اضغط **Publish app** (In production) عشان أي حد عنده Gmail يقدر يسجل. لو سبته Testing، بس الإيميلات اللي تضيفها في Test users هتقدر تدخل.

## ثالثًا: تحطه في Vercel
1. افتح مشروعك في https://vercel.com ← **Settings** ← **Environment Variables**.
2. ضيف متغير:
   - Name: `GOOGLE_CLIENT_ID` ← Value: الـ Client ID اللي نسخته ← Save.
3. ضيف متغير تاني:
   - Name: `SESSION_SECRET` ← Value: أي كلام عشوائي طويل (32 حرف أو أكتر، حروف وأرقام) ← Save. ده مفتاح سري، متبعتوش لحد.
4. لازم تعمل **Redeploy**: Deployments ← آخر Deployment ← النقط التلاتة ← **Redeploy**. (المتغيرات مش بتشتغل غير بعد إعادة النشر.)
5. ارفع الملفات الجديدة على GitHub (auth.py و server.py و static/index.html) والـ Vercel هينشر لوحده.

## رابعًا: جرّبه
افتح الموقع، المفروض يظهر زرار **Sign in with Google** فوق في الشريط. بعد الدخول بيظهر اسمك وصورتك، والشات بينادي عليك باسمك الأول. زرار **خروج** بيطلعك.

## لو حصلت مشكلة
- الزرار مش ظاهر: اتأكد إن `GOOGLE_CLIENT_ID` متسجل وعملت Redeploy. افتح `/api/auth/config` على موقعك لازم يقول `"enabled": true`.
- خطأ `origin_mismatch`: رابط الموقع في Authorized JavaScript origins مش مطابق للرابط اللي بتفتحه (https / وجود www / سلاش في الآخر). صلحه وانتظر كام دقيقة.
- بيقول "Access blocked": التطبيق لسه Testing ← اعمله Publish أو ضيف إيميلك في Test users.
