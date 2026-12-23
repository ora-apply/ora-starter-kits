<div dir="rtl" lang="fa">

# راهنمای نصب و اجرا روی ویندوز — پروژه تست خودکار API

نگار جان، این پروژه یک نمونه کوچک و واقعی از **تست خودکار API** است:
یک API تمرینی رزرو ویلا روی لپ‌تاپ خودت اجرا می‌شود (بدون نیاز به اینترنت) و مجموعه‌ای از تست‌های <span dir="ltr">pytest</span> آن را بررسی می‌کنند:
جستجو و فیلترها، جزئیات ویلا، ورود (login) و رزرو. در پایان یک **گزارش HTML** و یک **نمودار قبولی/ردی** ساخته می‌شود.

چون قبلاً با Postman و Cypress کار کرده‌ای، خیلی از مفهوم‌ها برایت آشناست: کد وضعیت (200، 201، 400، 404، 409)، بدنه JSON، و بررسی (assertion). فرقش این است که این بار تست‌ها به‌صورت کد پایتون نوشته شده‌اند و با یک دستور همه با هم اجرا می‌شوند.

---

## قدم ۱ — نصب Python

1. برو به <span dir="ltr">https://www.python.org/downloads/</span> و **Download Python** را بزن.
2. فایل نصب را باز کن و **حتماً** تیک <span dir="ltr">**Add python.exe to PATH**</span> را بزن.
3. **Install Now** را بزن.

بررسی نصب: <span dir="ltr">Windows + R</span> ← بنویس <span dir="ltr">cmd</span> ← Enter، بعد:

</div>

~~~
python --version
~~~

<div dir="rtl" lang="fa">

---

## قدم ۲ — (پیشنهادی) نصب VS Code

از <span dir="ltr">https://code.visualstudio.com/</span> نصب کن و افزونه **Python** را اضافه کن.
بعد <span dir="ltr">File → Open Folder</span> و پوشه <span dir="ltr">qa-automation</span> را باز کن. برای ترمینال: <span dir="ltr">Terminal → New Terminal</span>.

---

## قدم ۳ — رفتن به پوشه پروژه

</div>

~~~
cd C:\projects\qa-automation
~~~

<div dir="rtl" lang="fa">

(آدرس را با جای پوشه خودت عوض کن. یا پوشه را در File Explorer باز کن، در نوار آدرس بنویس <span dir="ltr">cmd</span> و Enter بزن.)

---

## قدم ۴ — محیط جدا و نصب بسته‌ها

</div>

~~~
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
~~~

<div dir="rtl" lang="fa">

اگر PowerShell خطای <span dir="ltr">running scripts is disabled</span> داد، یک بار این را اجرا کن و دوباره فعال‌سازی را امتحان کن:

</div>

~~~
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
~~~

<div dir="rtl" lang="fa">

---

## قدم ۵ — اجرای همه تست‌ها

</div>

~~~
python run_tests.py
~~~

<div dir="rtl" lang="fa">

یا روی فایل <span dir="ltr">**run_tests.bat**</span> دوبار کلیک کن.

باید در پایان ببینی:

</div>

~~~
39 passed
SUMMARY: 39 tests | 39 passed | 0 failed | 0 skipped
~~~

<div dir="rtl" lang="fa">

(اگر اینترنت نداشته باشی: <span dir="ltr">34 passed, 5 skipped</span> — تست‌های API اینترنتی رد نمی‌شوند، فقط skip می‌شوند.)

خروجی‌ها در پوشه <span dir="ltr">output</span>:
- <span dir="ltr">report.html</span> — گزارش کامل؛ با دوبار کلیک در مرورگر باز می‌شود
- <span dir="ltr">results.csv</span> — یک ردیف برای هر تست
- <span dir="ltr">test_summary_chart.png</span> — نمودار نتیجه تست‌ها به تفکیک بخش (Smoke، Search، Villa، Login، Booking، External)

اگر دوست داشتی API را دستی هم ببینی: <span dir="ltr">python demo_api.py</span> و بعد در مرورگر <span dir="ltr">http://127.0.0.1:8765/api/villas</span> را باز کن. (برای اجرای تست‌ها لازم نیست؛ <span dir="ltr">run_tests.py</span> خودش API را روشن و خاموش می‌کند.)

---

## قدم ۶ — اجرای فقط یک بخش از تست‌ها

</div>

~~~
python -m pytest tests/test_booking.py
python -m pytest -m search
python -m pytest -k login
~~~

<div dir="rtl" lang="fa">

---

## قدم ۷ — تمرین‌ها (خودت انجام بده)

1. **یک تست را عمداً خراب کن:** در <span dir="ltr">tests/test_search.py</span> عدد <span dir="ltr">2</span> را در تست فیلتر شهر به <span dir="ltr">3</span> تغییر بده و اجرا کن. ببین گزارش HTML و نمودار چطور شکست را نشان می‌دهند. بعد برگردان.
2. **یک تست جدید بنویس:** مثلاً بررسی کن که همه ویلاها قیمت بیشتر از صفر دارند.
3. **تست منفی اضافه کن:** مثلاً رزرو با تعداد مهمان منفی باید 400 برگرداند.
4. اسم تست‌ها را بخوان: هر اسم یک جمله است که می‌گوید تست چه چیزی را بررسی می‌کند. این همان «خوانایی تست» است که در مصاحبه هم مهم است.

---

## قدم ۸ — کمک گرفتن از هوش مصنوعی

تو طراح تست هستی؛ هوش مصنوعی فقط کمک می‌کند کد را سریع‌تر بنویسی. خودت تصمیم می‌گیری چه چیزی باید تست شود.

</div>

~~~
I am a QA engineer (ISTQB certified, Cypress and Postman experience) learning pytest.
Explain conftest.py and tests/test_booking.py line by line, and map each idea to the Postman equivalent.
[paste the files]
~~~

~~~
Add a pytest test that checks every villa returned by GET /api/villas has price_per_night > 0.
Use the existing "api" fixture and mark it with @pytest.mark.search.
[paste tests/test_search.py]
~~~

~~~
I ran "python run_tests.py" on Windows and got this error. Explain it and tell me how to fix it.
[paste the full error]
~~~

<div dir="rtl" lang="fa">

---

## قدم ۹ — گذاشتن پروژه روی GitHub خودت

1. اگر حساب GitHub نداری، در <span dir="ltr">https://github.com/signup</span> رایگان بساز.
2. روی **+** بالای صفحه ← **New repository**. اسم: <span dir="ltr">qa-api-tests</span>. گزینه **Public** را انتخاب کن (برای دیده‌شدن لازم است). روی **Create repository** بزن.
3. در صفحه مخزن روی **uploading an existing file** کلیک کن.
4. همه فایل‌های پوشه <span dir="ltr">qa-automation</span> را بکش و داخل صفحه رها کن (پوشه <span dir="ltr">.venv</span> را نفرست). برای فرستادن پوشه <span dir="ltr">tests</span> و <span dir="ltr">output</span>، خود پوشه را بکش.
5. پایین صفحه **Commit changes** را بزن.

راه حرفه‌ای‌تر با Git (اختیاری): Git را از <span dir="ltr">https://git-scm.com/download/win</span> نصب کن، بعد داخل پوشه پروژه:

</div>

~~~
git init
git add .
git commit -m "Add API test automation project"
git branch -M main
git remote add origin https://github.com/USERNAME/qa-api-tests.git
git push -u origin main
~~~

<div dir="rtl" lang="fa">

(<span dir="ltr">USERNAME</span> را با نام کاربری خودت عوض کن.)

بعد می‌توانی لینک این مخزن و نمودار <span dir="ltr">test_summary_chart.png</span> را در وب‌سایت شخصی‌ات (قالب GitHub Pages) در بخش پروژه‌ها بگذاری.

---

## مشکلات رایج

| مشکل | راه‌حل |
|---|---|
| <span dir="ltr">'python' is not recognized</span> | Python را دوباره نصب کن و تیک PATH را بزن |
| <span dir="ltr">No module named pytest</span> یا <span dir="ltr">requests</span> | <span dir="ltr">pip install -r requirements.txt</span> |
| <span dir="ltr">pytest: error: unrecognized arguments: --html</span> | بسته <span dir="ltr">pytest-html</span> نصب نشده: <span dir="ltr">pip install pytest-html</span> |
| خطای پورت یا فایروال ویندوز | API فقط روی خود کامپیوتر (<span dir="ltr">127.0.0.1</span>) کار می‌کند؛ اگر فایروال پرسید، اجازه دسترسی در شبکه خصوصی کافی است |

</div>
