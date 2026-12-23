<div dir="rtl" lang="fa">

# راهنمای نصب و اجرا روی ویندوز — پروژه کوچک میکروبیولوژی / مقاومت آنتی‌بیوتیکی

این راهنما قدم‌به‌قدم است. لازم نیست برنامه‌نویس باشی؛ فقط دستورها را **دقیقاً کپی و اجرا** کن.
اگر جایی خطا دیدی، متن خطا را برای یک دستیار هوش مصنوعی (مثل ChatGPT) بفرست و بپرس «این خطا یعنی چه و چطور درستش کنم؟».

---

## قدم ۱ — نصب Python

1. برو به <span dir="ltr">https://www.python.org/downloads/</span> و روی دکمه زرد **Download Python** بزن.
2. فایل دانلودشده را باز کن.
3. **خیلی مهم:** در صفحه اول نصب، حتماً تیک گزینه <span dir="ltr">**Add python.exe to PATH**</span> را بزن (پایین پنجره).
4. روی **Install Now** بزن و صبر کن تا تمام شود.

برای مطمئن شدن از نصب:
- کلیدهای <span dir="ltr">Windows + R</span> را بزن، بنویس <span dir="ltr">cmd</span> و Enter بزن. یک پنجره سیاه (Command Prompt) باز می‌شود.
- بنویس:

</div>

~~~
python --version
~~~

<div dir="rtl" lang="fa">

اگر چیزی مثل <span dir="ltr">Python 3.12.4</span> دیدی، نصب درست انجام شده. اگر پیام <span dir="ltr">'python' is not recognized</span> دیدی، Python را پاک کن و دوباره نصب کن و این بار تیک PATH را بزن.

---

## قدم ۲ — (اختیاری ولی پیشنهادی) نصب VS Code

VS Code یک ویرایشگر رایگان است که کد را رنگی و خوانا نشان می‌دهد و تغییر دادن کد در آن راحت است.

1. از <span dir="ltr">https://code.visualstudio.com/</span> دانلود و نصب کن.
2. در VS Code از منوی <span dir="ltr">Extensions</span> افزونه **Python** (شرکت Microsoft) را نصب کن.
3. برای باز کردن پوشه پروژه: <span dir="ltr">File → Open Folder</span> و پوشه <span dir="ltr">microbiology-amr</span> را انتخاب کن.
4. ترمینال داخل VS Code: <span dir="ltr">Terminal → New Terminal</span>. دستورها را همین‌جا هم می‌توانی بنویسی.

---

## قدم ۳ — رفتن به پوشه پروژه

پوشه <span dir="ltr">microbiology-amr</span> را در یک جای ساده نگه دار، مثلاً:

</div>

~~~
C:\projects\microbiology-amr
~~~

<div dir="rtl" lang="fa">

در Command Prompt یا PowerShell بنویس (آدرس را با جای پوشه خودت عوض کن):

</div>

~~~
cd C:\projects\microbiology-amr
~~~

<div dir="rtl" lang="fa">

💡 راه ساده‌تر: پوشه را در File Explorer باز کن، روی نوار آدرس بالای پنجره کلیک کن، بنویس <span dir="ltr">cmd</span> و Enter بزن. پنجره Command Prompt مستقیم داخل همان پوشه باز می‌شود.

---

## قدم ۴ — ساخت محیط جدا (پیشنهادی) و نصب بسته‌ها

محیط جدا (<span dir="ltr">venv</span>) یعنی بسته‌های این پروژه جدا از بقیه کامپیوتر نصب می‌شوند و چیزی خراب نمی‌شود.

</div>

~~~
python -m venv .venv
.venvScriptsactivate
~~~

<div dir="rtl" lang="fa">

بعد از فعال شدن، اول خط دستور <span dir="ltr">(.venv)</span> دیده می‌شود.

اگر در PowerShell خطای قرمز درباره <span dir="ltr">running scripts is disabled</span> دیدی، این دستور را یک بار اجرا کن و بعد دوباره <span dir="ltr">.venvScriptsactivate</span> را بزن:

</div>

~~~
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
~~~

<div dir="rtl" lang="fa">

حالا بسته‌های لازم را نصب کن (فقط بار اول لازم است):

</div>

~~~
pip install -r requirements.txt
~~~

<div dir="rtl" lang="fa">

---

## قدم ۵ — اجرای اسکریپت

</div>

~~~
python analyze_amr.py
~~~

<div dir="rtl" lang="fa">

یا ساده‌تر: در File Explorer روی فایل <span dir="ltr">**run_python.bat**</span> دوبار کلیک کن (اگر محیط جدا نساخته باشی هم کار می‌کند، به شرطی که بسته‌ها نصب شده باشند).

چه چیزی باید ببینی؟
- در پنجره، جدول خلاصه: تعداد جدایه‌ها (۶۱)، تعداد آنتی‌بیوتیک‌ها (۱۷)، درصد مقاومت هر آنتی‌بیوتیک، و تعداد جدایه‌های چندمقاومتی (MDR).
- در پوشه <span dir="ltr">output</span> سه نمودار PNG و دو جدول CSV ساخته می‌شود:
  - <span dir="ltr">fig1_resistance_by_antibiotic.png</span> — درصد حساس / بینابینی / مقاوم برای هر آنتی‌بیوتیک
  - <span dir="ltr">fig2_mic_distribution.png</span> — توزیع MIC برای چهار آنتی‌بیوتیک
  - <span dir="ltr">fig3_multidrug_resistance.png</span> — مقاومت چندگانه (MDR)

نمودارها را با دوبار کلیک باز کن و نگاه کن. این نمودارها را می‌توانی در وب‌سایت شخصی‌ات (قالب GitHub Pages) بگذاری.

---

## قدم ۶ (اختیاری) — نسخه R

اگر با R راحت‌تری:

1. R را از <span dir="ltr">https://cran.r-project.org/bin/windows/base/</span> نصب کن.
2. RStudio Desktop را از <span dir="ltr">https://posit.co/download/rstudio-desktop/</span> نصب کن.
3. در RStudio فایل <span dir="ltr">analyze_amr.R</span> را باز کن و دکمه **Source** را بزن.
   یا در Command Prompt:

</div>

~~~
Rscript analyze_amr.R
~~~

<div dir="rtl" lang="fa">

نسخه R فقط از خود R استفاده می‌کند و نیازی به نصب بسته اضافه ندارد. خروجی‌های آن با پیشوند <span dir="ltr">R_</span> در پوشه <span dir="ltr">output</span> ذخیره می‌شوند. نتیجه‌ها باید دقیقاً مثل نسخه Python باشند.

---

## قدم ۷ — تمرین‌های کوچک (خودت انجام بده)

هر بار فقط **یک تغییر کوچک** بده، اسکریپت را دوباره اجرا کن و ببین چه عوض شد:

1. در بالای <span dir="ltr">analyze_amr.py</span> لیست <span dir="ltr">MIC_ANTIBIOTICS</span> را عوض کن، مثلاً <span dir="ltr">["colistin", "chloramphenicol", "amikacin", "cefotaxime"]</span>، و دوباره اجرا کن.
2. رنگ‌ها را عوض کن (<span dir="ltr">COL_S</span>، <span dir="ltr">COL_I</span>، <span dir="ltr">COL_R</span>).
3. فایل <span dir="ltr">data/ecoli_amr_mic.csv</span> را با Excel باز کن و ستون‌ها را ببین: هر ردیف = یک جدایه × یک آنتی‌بیوتیک.
4. جدول <span dir="ltr">output/summary_mdr_by_isolate.csv</span> را باز کن و ببین کدام جدایه‌ها بیشترین مقاومت را دارند.

---

## قدم ۸ — چطور از هوش مصنوعی کمک بگیری

اصل کار این است که **تو تصمیم بگیری چه می‌خواهی** و به هوش مصنوعی بگویی چطور انجامش دهد. کد را خودت اجرا کن، نتیجه را خودت بررسی کن، و بفهم هر خط چه کاری می‌کند.

نمونه‌هایی از درخواست (prompt) که می‌توانی کپی کنی:

**فهمیدن کد:**

</div>

~~~
I am a microbiology master's graduate and a beginner in Python.
Explain this script line by line in simple English, and tell me what each chart shows.
[paste the content of analyze_amr.py here]
~~~

<div dir="rtl" lang="fa">

**اضافه کردن یک تحلیل جدید:**

</div>

~~~
Here is my Python script that analyzes E. coli MIC and S/I/R data (columns: isolate, antibiotic, mic_mg_L, interpretation).
Please add a new chart: a heatmap with isolates as rows and antibiotics as columns, colored by S / I / R.
Keep the same colors and style as the other figures, save it as output/fig4_heatmap.png, and explain what you changed.
[paste the script]
~~~

<div dir="rtl" lang="fa">

**تغییر ظاهر نمودار:**

</div>

~~~
In figure 1, please sort antibiotics by antibiotic class instead of by resistance percentage,
and make the figure narrower so it fits a website project card. Show me only the changed lines.
~~~

<div dir="rtl" lang="fa">

**وقتی خطا می‌گیری:**

</div>

~~~
I ran "python analyze_amr.py" on Windows and got this error. What does it mean and how do I fix it?
[paste the full error message]
~~~

<div dir="rtl" lang="fa">

قانون طلایی: هر تغییری که هوش مصنوعی پیشنهاد داد، **خودت اجرا کن** و بررسی کن که عددها منطقی هستند (مثلاً درصدها بین ۰ تا ۱۰۰ باشند و جمع S + I + R برای هر آنتی‌بیوتیک ۶۱ شود).

---

## مشکلات رایج

| مشکل | راه‌حل |
|---|---|
| <span dir="ltr">'python' is not recognized</span> | Python را دوباره نصب کن و تیک <span dir="ltr">Add python.exe to PATH</span> را بزن |
| <span dir="ltr">No module named 'pandas'</span> | <span dir="ltr">pip install -r requirements.txt</span> را اجرا کن |
| <span dir="ltr">Could not find the data file</span> | مطمئن شو داخل پوشه <span dir="ltr">microbiology-amr</span> هستی و پوشه <span dir="ltr">data</span> کنار اسکریپت است |
| حروف فارسی در Command Prompt به‌هم‌ریخته است | طبیعی است؛ روی اجرای کد اثری ندارد |

</div>
