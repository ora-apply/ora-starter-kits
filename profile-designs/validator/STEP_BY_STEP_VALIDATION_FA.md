<div dir="rtl" lang="fa">

# راهنمای قدم‌به‌قدم: چطور صفحه‌ات را خودت بررسی کنی ✅

این ابزار کوچک به تو می‌گوید صفحه‌ات آماده است یا هنوز چیزی برای درست کردن دارد.
لازم نیست چیزی نصب کنی (فقط <span dir="ltr">Python 3</span> که قبلاً نصب کرده‌ای).
خروجی یک فهرست است: کنار هر مورد یا <span dir="ltr">**PASS**</span> (سبز، یعنی درست است) نوشته شده یا <span dir="ltr">**FIX**</span> (قرمز، یعنی باید درستش کنی).
زیر هر <span dir="ltr">FIX</span> دقیقاً نوشته شده چه چیزی را عوض کنی.

---

## قدم ۱ — گرفتن فایل‌ها

1. صفحه‌ی مخزن کیت‌های تمرینی را در GitHub باز کن (همان جایی که این راهنما در آن است).
2. روی دکمه سبز **Code** بزن و بعد **Download ZIP** را انتخاب کن.
3. روی فایل ZIP راست‌کلیک کن و **Extract All...** را بزن. یک پوشه‌ی جدید ساخته می‌شود.
4. داخل آن پوشه <span dir="ltr">profile-designs</span> را باز کن. سه طرح می‌بینی:
   - <span dir="ltr">design-1-editorial</span> (کاغذی، گرم، با تیتر سریف)
   - <span dir="ltr">design-2-nordic</span> (سفید و آبی، مرتب و دانشگاهی)
   - <span dir="ltr">design-3-studio</span> (سنگی، زغالی با رنگ آجری)
5. طرحی را که دوست داری انتخاب کن و دو فایل داخلش (<span dir="ltr">index.html</span> و <span dir="ltr">style.css</span>) را در کامپیوترت نگه دار.

---

## قدم ۲ — بررسی صفحه خالی با اسمت (مرحله اول)

اگر صفحه خالی‌ات را روی <span dir="ltr">https://USERNAME.github.io</span> ساخته‌ای:

1. دو فایل <span dir="ltr">validate_page.py</span> و <span dir="ltr">check_my_page.bat</span> را از پوشه <span dir="ltr">profile-designs/validator</span> در یک پوشه دلخواه کپی کن.
2. روی <span dir="ltr">check_my_page.bat</span> دوبار کلیک کن.
3. عدد <span dir="ltr">1</span> را بنویس و Enter بزن.
4. نام کاربری GitHub خودت را بنویس و Enter بزن.
5. اگر دیدی <span dir="ltr">All checks passed</span> یعنی صفحه آنلاین است و اسمت در آن هست.

اگر پیام <span dir="ltr">HTTP 404</span> دیدی: یکی دو دقیقه صبر کن و دوباره امتحان کن (GitHub کمی طول می‌کشد تا صفحه را منتشر کند). بعد مطمئن شو اسم مخزن دقیقاً <span dir="ltr">USERNAME.github.io</span> است و مخزن Public است.

---

## قدم ۳ — گذاشتن طرح در مخزن صفحه‌ات

1. وارد مخزن <span dir="ltr">USERNAME.github.io</span> خودت در GitHub شو.
2. فایل <span dir="ltr">index.html</span> قدیمی را باز کن، روی مداد (**Edit**) بزن، همه محتوا را پاک کن و محتوای <span dir="ltr">index.html</span> طرح جدید را جای آن بچسبان. بعد **Commit changes**.
3. برای <span dir="ltr">style.css</span>: **Add file → Upload files** را بزن، فایل را بکش و رها کن و **Commit changes**.

---

## قدم ۳٫۵ — اضافه کردن عکس خودت (<span dir="ltr">photo.jpg</span>) 📷

هر سه طرح یک جای مخصوص برای عکس تو دارند. عکس صفحه را گرم‌تر و شخصی‌تر می‌کند.

**انتخاب عکس:**
- یک عکس واضح و دوستانه از خودت انتخاب کن که صورتت خوب دیده شود.
- نور خوب مهم است: کنار پنجره یا در نور روز عکس بگیر. لازم نیست عکس آتلیه‌ای باشد؛ یک عکس طبیعی و تمیز عالی است.
- پس‌زمینه ساده بهتر است (مثلاً یک دیوار ساده).
- اگر می‌توانی، عکس را مربعی یا عمودی (پرتره) برش بزن تا صورتت وسط باشد. صفحه خودش عکس را مرتب روی صورت برش می‌زند.

**تغییر اسم عکس:**
1. روی فایل عکس راست‌کلیک کن و **Rename** را بزن.
2. اسمش را دقیقاً <span dir="ltr">photo.jpg</span> بگذار (با حروف کوچک).
3. اگر پیغام آمد که پسوند عوض می‌شود، **Yes** را بزن.
4. مواظب باش اسم <span dir="ltr">photo.jpg.jpg</span> یا <span dir="ltr">Photo.JPG</span> نشود. اگر پسوند فایل‌ها را نمی‌بینی، در File Explorer از منوی **View → Show → File name extensions** آن را روشن کن.

**گذاشتن عکس کنار فایل‌های صفحه:**
- روی کامپیوتر: <span dir="ltr">photo.jpg</span> را در همان پوشه‌ای بگذار که <span dir="ltr">index.html</span> و <span dir="ltr">style.css</span> هستند.
- روی GitHub: وارد مخزن <span dir="ltr">USERNAME.github.io</span> خودت شو، **Add file → Upload files** را بزن، <span dir="ltr">photo.jpg</span> را بکش و رها کن و **Commit changes** را بزن.
- حجم عکس بهتر است کمتر از ۵ مگابایت باشد. اگر بزرگ‌تر بود، آن را در برنامه Photos ویندوز باز کن، روی سه‌نقطه (**...**) و بعد **Resize** بزن و اندازه کوچک‌تری انتخاب کن.

اگر عکس هنوز اضافه نشده باشد، جایش یک رنگ ملایم دیده می‌شود و صفحه خراب به نظر نمی‌رسد. ولی برای اینکه بررسی‌کننده قبول کند، باید <span dir="ltr">photo.jpg</span> را اضافه کنی.

---

## قدم ۴ — پر کردن جاهای خالی با اطلاعات خودت

فایل <span dir="ltr">index.html</span> را در GitHub با مداد باز کن و این‌ها را پیدا و عوض کن (با <span dir="ltr">Ctrl + F</span> راحت پیدا می‌شوند):

| چیزی که می‌بینی | چه بنویسی |
|---|---|
| <span dir="ltr">YOUR_NAME</span> | اسم خودت (در چند جای فایل تکرار شده) |
| <span dir="ltr">your-linkedin-handle</span> | قسمت آخر آدرس LinkedIn خودت |
| <span dir="ltr">YOUR_LINKEDIN_URL</span> | آدرس کامل LinkedIn خودت |
| <span dir="ltr">USERNAME.github.io</span> | آدرس صفحه خودت |
| <span dir="ltr">you@example.com</span> | ایمیل خودت (یا کل لینک ایمیل را پاک کن) |
| <span dir="ltr">Write one short line about what you do.</span> | یک جمله کوتاه درباره خودت |

بعد بخش **About** را با ۲ تا ۳ جمله با کلمات خودت بنویس. لازم نیست عالی باشد؛ طبیعی و صادقانه بهتر است.
جمله کوتاه زیر اسمت را هم عوض کن تا درباره رشته و علاقه خودت باشد.

---

## قدم ۵ — بررسی صفحه با About و LinkedIn (مرحله دوم)

1. فایل <span dir="ltr">index.html</span> و <span dir="ltr">style.css</span> ویرایش‌شده و <span dir="ltr">photo.jpg</span> را از GitHub دانلود کن (یا همان نسخه‌ای را که روی کامپیوترت داری بردار) و هر سه را همراه <span dir="ltr">cv.pdf</span> در یک پوشه بگذار.
2. <span dir="ltr">validate_page.py</span> و <span dir="ltr">check_my_page.bat</span> را **در همان پوشه** کنار <span dir="ltr">index.html</span> کپی کن.
3. روی <span dir="ltr">check_my_page.bat</span> دوبار کلیک کن.
4. عدد <span dir="ltr">2</span> را بزن تا فایل‌های روی کامپیوترت بررسی شوند، یا عدد <span dir="ltr">3</span> را بزن تا هم فایل‌ها و هم صفحه آنلاین بررسی شوند (بعد نام کاربری GitHub را هم می‌پرسد).
5. بررسی‌کننده حالا عکس را هم چک می‌کند: اینکه <span dir="ltr">index.html</span> به <span dir="ltr">photo.jpg</span> اشاره کند، خود <span dir="ltr">photo.jpg</span> در پوشه باشد (و در گزینه ۳ روی صفحه آنلاین هم باز شود)، خالی نباشد و حجمش کمتر از ۵ مگابایت باشد. اگر <span dir="ltr">photo.jpg</span> پیدا نشد یا خیلی بزرگ بود، زیر <span dir="ltr">FIX</span> نوشته چه کار کنی.
6. بررسی‌کننده <span dir="ltr">CV</span> را هم چک می‌کند (توضیحش در بخش بعدی آمده). اگر <span dir="ltr">cv.pdf</span> هنوز آماده نیست، اول بخش بعدی را انجام بده.
6. هر <span dir="ltr">FIX</span> را درست کن، ذخیره کن، و دوباره بررسی کن تا آخر فهرست بنویسد:

</div>

~~~
All checks passed. Nice work!
~~~


---

## قدم ۵٫۵ — اضافه کردن <span dir="ltr">CV</span> خودت (<span dir="ltr">cv.pdf</span>) 📄

هر سه طرح یک دکمه **<span dir="ltr">CV</span>** کنار دکمه LinkedIn و ایمیل دارند. وقتی کسی روی آن کلیک کند، فایل <span dir="ltr">cv.pdf</span> تو در یک تب جدید باز می‌شود.

**آماده کردن فایل:**
1. یک نسخه از <span dir="ltr">CV</span> خودت را که برای سایت عمومی مناسب است بردار (نسخه‌ای که برایت فرستاده شده، یا نسخه‌ای که خودت ویرایش کرده‌ای).
2. ⚠️ **مهم — حریم خصوصی:** چون این فایل روی اینترنت برای همه قابل دیدن است، **هرگز آدرس خانه یا شماره تلفن شخصی‌ات را در <span dir="ltr">CV</span> سایت نگذار.** تاریخ تولد را هم بهتر است نگذاری. اسم، ایمیل، LinkedIn، شهر، تحصیلات، تجربه و مهارت‌ها کافی است.
3. در Word فایل را باز کن و از **File → Save As** (یا **Export**) نوع فایل را **PDF** انتخاب کن.
4. اسم فایل را دقیقاً <span dir="ltr">cv.pdf</span> بگذار (با حروف کوچک، نه <span dir="ltr">CV.PDF</span> و نه <span dir="ltr">cv.pdf.pdf</span>).
5. حجم فایل باید کمتر از ۱۰ مگابایت باشد.

**گذاشتن <span dir="ltr">cv.pdf</span> در پوشه‌ی <span dir="ltr">USERNAME.github.io</span>:**
- روی کامپیوتر: <span dir="ltr">cv.pdf</span> را در همان پوشه‌ای بگذار که <span dir="ltr">index.html</span>، <span dir="ltr">style.css</span> و <span dir="ltr">photo.jpg</span> هستند.
- روی GitHub: وارد مخزن <span dir="ltr">USERNAME.github.io</span> خودت شو، **Add file → Upload files** را بزن، <span dir="ltr">cv.pdf</span> را بکش و رها کن و **Commit changes** را بزن. حالا در همان پوشه باید <span dir="ltr">index.html</span>، <span dir="ltr">style.css</span>، <span dir="ltr">photo.jpg</span> و <span dir="ltr">cv.pdf</span> را کنار هم ببینی.
- یکی دو دقیقه صبر کن، بعد صفحه را باز کن و روی دکمه **<span dir="ltr">CV</span>** کلیک کن. باید <span dir="ltr">CV</span> تو باز شود.

**بررسی:**
بررسی‌کننده در گزینه ۲ (فایل‌های روی کامپیوتر) و گزینه ۳ (صفحه آنلاین) این‌ها را چک می‌کند:
- اینکه <span dir="ltr">index.html</span> به <span dir="ltr">cv.pdf</span> لینک دارد،
- اینکه <span dir="ltr">cv.pdf</span> در پوشه هست (و در گزینه ۳ روی صفحه آنلاین با <span dir="ltr">HTTP 200</span> باز می‌شود)،
- اینکه فایل خالی نیست، واقعاً <span dir="ltr">PDF</span> است، و حجمش کمتر از ۱۰ مگابایت است.

اگر <span dir="ltr">FIX</span> دیدی، زیرش نوشته چه کار کنی. اگر بعداً <span dir="ltr">CV</span> را ویرایش کردی، دوباره آن را به صورت <span dir="ltr">PDF</span> با همان اسم <span dir="ltr">cv.pdf</span> ذخیره کن و فایل قبلی را جایگزین کن.

<div dir="rtl" lang="fa">

---

## اگر پنجره سیاه یک لحظه باز شد و بسته شد

یعنی <span dir="ltr">Python</span> پیدا نشده. از راهنمای نصب Python در پوشه <span dir="ltr">microbiology-amr</span> کمک بگیر و مطمئن شو موقع نصب تیک <span dir="ltr">Add python.exe to PATH</span> را زده‌ای.

## (اختیاری) اجرا از Command Prompt

اگر دوست داری خودت دستور بنویسی، در پوشه صفحه کلید <span dir="ltr">Shift</span> را نگه دار، راست‌کلیک کن و **Open in Terminal** را بزن. بعد:

</div>

~~~
python validate_page.py --step 2
python validate_page.py --step 2 --url https://USERNAME.github.io
python validate_page.py --step 1 --url https://USERNAME.github.io
~~~

<div dir="rtl" lang="fa">

وقتی همه‌چیز <span dir="ltr">PASS</span> شد، لینک صفحه‌ات را برای بقیه بفرست. قدم بعدی اضافه کردن پروژه‌ها و نمونه کد است. 🌱

</div>
