<div dir="rtl" lang="fa">

# راهنمای ساخت وب‌سایت شخصی رایگان با GitHub Pages (ویندوز)

با GitHub Pages می‌توانی **رایگان** یک وب‌سایت شخصی به آدرس <span dir="ltr">https://USERNAME.github.io</span> داشته باشی.
این قالب شامل معرفی، رزومه (هم داخل صفحه و هم فایل PDF قابل دانلود)، پروژه‌های کوچک و نمودارها، و اطلاعات تماس است.
همچنین کد صفحه طوری نوشته شده که **موتورهای جستجو و دستیارهای هوش مصنوعی** بتوانند نام، رشته، تحصیلات و مهارت‌های تو را درست بخوانند.

فایل‌های قالب:
- <span dir="ltr">index.html</span> — محتوای صفحه
- <span dir="ltr">style.css</span> — ظاهر و رنگ‌ها
- <span dir="ltr">assets/</span> — عکس پروفایل، فایل CV، و تصاویر پروژه‌ها

---

## قدم ۱ — ساخت حساب رایگان GitHub

1. برو به <span dir="ltr">https://github.com/signup</span>.
2. ایمیل، رمز و یک **نام کاربری (username)** انتخاب کن.
   نام کاربری در آدرس سایت می‌آید، پس ساده و حرفه‌ای انتخاب کن، مثلاً <span dir="ltr">sara-ahmadi</span> یا <span dir="ltr">niloofar-r</span>.
3. ایمیل را تأیید کن.

از این به بعد هر جا <span dir="ltr">USERNAME</span> دیدی، نام کاربری خودت را بگذار.

---

## قدم ۲ — ساخت مخزن سایت

1. وارد GitHub شو، روی علامت **+** بالا سمت راست بزن و **New repository** را انتخاب کن.
2. در قسمت **Repository name** دقیقاً بنویس:

</div>

~~~
USERNAME.github.io
~~~

<div dir="rtl" lang="fa">

   (مثلاً اگر نام کاربری تو <span dir="ltr">sara-ahmadi</span> است، اسم مخزن می‌شود <span dir="ltr">sara-ahmadi.github.io</span>)

3. گزینه **Public** را انتخاب کن.
4. تیک **Add a README file** را بزن.
5. روی **Create repository** بزن.

---

## قدم ۳ — ویرایش قالب با اطلاعات خودت

فایل <span dir="ltr">index.html</span> را با **VS Code** یا حتی **Notepad** باز کن و این‌ها را عوض کن:

| چه چیزی | کجا |
|---|---|
| <span dir="ltr">Your Name</span> | همه‌جا با نام خودت عوض کن (با Ctrl+H در VS Code می‌توانی یکجا عوض کنی) |
| <span dir="ltr">USERNAME</span> | همه‌جا با نام کاربری GitHub خودت |
| متن معرفی و «About me» | بخش‌های بالای صفحه |
| تحصیلات، تجربه، مهارت‌ها | بخش <span dir="ltr">Curriculum Vitae</span> |
| ایمیل و لینک‌ها | بخش Contact و اطلاعات بالای فایل |
| بلوک <span dir="ltr">application/ld+json</span> (بالای فایل) | نام، ایمیل، دانشگاه، مهارت‌ها و لینک‌ها را مثل متن صفحه به‌روز کن |

فایل‌ها:
- رزومه PDF خودت را در پوشه <span dir="ltr">assets</span> با نام <span dir="ltr">CV_Your_Name.pdf</span> بگذار (جای فایل نمونه)، یا اگر اسم دیگری گذاشتی، لینک‌ها را در <span dir="ltr">index.html</span> عوض کن.
- عکس خودت را با نام <span dir="ltr">profile.jpg</span> در <span dir="ltr">assets</span> بگذار و در <span dir="ltr">index.html</span> خط عکس را از <span dir="ltr">assets/profile.svg</span> به <span dir="ltr">assets/profile.jpg</span> تغییر بده.
- نمودارهای پروژه خودت را در <span dir="ltr">assets/projects/</span> بگذار و اسم فایل‌ها را در بخش Projects عوض کن.
  - مریم و مانیا: نمودارهای پروژه AMR (<span dir="ltr">fig1…fig3</span>)
  - نگار: نمودار <span dir="ltr">test_summary_chart.png</span> و تصویر گزارش HTML پروژه تست

💡 قبل از آپلود، روی <span dir="ltr">index.html</span> دوبار کلیک کن تا در مرورگر باز شود و ببینی درست است.

💡 اطلاعات خصوصی مثل شماره تلفن، تاریخ تولد یا آدرس خانه را در سایت نگذار. ایمیل و لینک LinkedIn کافی است.

---

## قدم ۴ — آپلود فایل‌ها (بدون نیاز به دستور)

1. در GitHub وارد مخزن <span dir="ltr">USERNAME.github.io</span> شو.
2. روی **Add file** ← **Upload files** بزن.
3. فایل‌های <span dir="ltr">index.html</span> و <span dir="ltr">style.css</span> و پوشه <span dir="ltr">assets</span> را از File Explorer بکش و داخل صفحه رها کن.
   مهم: <span dir="ltr">index.html</span> باید در **ریشه** مخزن باشد، نه داخل یک پوشه دیگر.
4. پایین صفحه روی **Commit changes** بزن.

---

## قدم ۵ — روشن کردن GitHub Pages

اگر اسم مخزن دقیقاً <span dir="ltr">USERNAME.github.io</span> باشد، GitHub معمولاً سایت را خودش فعال می‌کند. برای بررسی:

1. در مخزن به **Settings** برو.
2. از منوی سمت چپ **Pages** را انتخاب کن.
3. زیر **Build and deployment**، برای Source گزینه **Deploy from a branch**، شاخه **main** و پوشه **/ (root)** را انتخاب و **Save** کن.
4. یکی دو دقیقه صبر کن و صفحه را رفرش کن. بالای صفحه لینک سایت نمایش داده می‌شود:

</div>

~~~
https://USERNAME.github.io
~~~

<div dir="rtl" lang="fa">

اگر صفحه ۴۰۴ دیدی، ۵ تا ۱۰ دقیقه صبر کن و دوباره امتحان کن. اگر هنوز نشد، بررسی کن اسم مخزن دقیقاً درست باشد و <span dir="ltr">index.html</span> در ریشه مخزن باشد.

---

## راه جایگزین: آپلود با Git (اختیاری)

Git را از <span dir="ltr">https://git-scm.com/download/win</span> نصب کن. در File Explorer داخل پوشه قالب، در نوار آدرس بنویس <span dir="ltr">cmd</span> و Enter بزن، بعد:

</div>

~~~
git init
git add .
git commit -m "My portfolio website"
git branch -M main
git remote add origin https://github.com/USERNAME/USERNAME.github.io.git
git push -u origin main
~~~

<div dir="rtl" lang="fa">

برای تغییرات بعدی فقط کافی است:

</div>

~~~
git add .
git commit -m "Update projects"
git push
~~~

<div dir="rtl" lang="fa">

---

## دیده‌شدن توسط گوگل و هوش مصنوعی

- بلوک <span dir="ltr">application/ld+json</span> با نوع <span dir="ltr">Person</span> اطلاعات ساختاریافته درباره تو می‌دهد (نام، رشته، دانشگاه، مهارت‌ها، زبان‌ها، لینک‌ها).
- تگ‌های **Open Graph** باعث می‌شوند وقتی لینک سایت را در LinkedIn یا تلگرام می‌فرستی، عنوان و توضیح درست نمایش داده شود.
- لینک سایتت را در پروفایل LinkedIn، در CV و در امضای ایمیل‌هایت بگذار.
- بعد از چند هفته می‌توانی در گوگل اسم خودت را همراه با <span dir="ltr">github.io</span> جستجو کنی تا ببینی سایت پیدا می‌شود یا نه. برای دیده‌شدن سریع‌تر می‌توانی سایت را در <span dir="ltr">https://search.google.com/search-console</span> ثبت کنی (اختیاری).

---

## کمک گرفتن از هوش مصنوعی برای شخصی‌سازی

</div>

~~~
Here is the index.html of my personal academic website template.
Replace the placeholder content with my real information from my CV (attached),
keep the HTML structure, the Open Graph tags and the JSON-LD Person block,
and update the JSON-LD with the same information. Do not invent anything that is not in my CV.
[paste index.html + your CV text]
~~~

~~~
Change the color scheme of style.css to a deep navy and warm gold palette, keep it readable and professional.
~~~

<div dir="rtl" lang="fa">

قانون: هر چیزی که هوش مصنوعی نوشت را خودت بخوان و با CV واقعی‌ات مقایسه کن؛ هیچ عدد یا سابقه‌ای نباید اضافه یا اشتباه باشد.

</div>
