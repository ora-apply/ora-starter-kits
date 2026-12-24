# Starter Kits

Hi! These are a few small starter projects I put together so you can practise real
skills on your own laptop and end up with something you can show on a personal
website. Nothing here needs a powerful computer, a paid account, or a big download.
Everything was tested on a normal Windows laptop.

| Folder | What it is | Start with |
|---|---|---|
| [microbiology-amr/](microbiology-amr/) | A real public *E. coli* antibiotic-resistance dataset (61 isolates x 17 antibiotics, MIC values plus S/I/R results) with Python and base-R scripts that make summary tables and 3 charts | `WINDOWS_SETUP_FA.md` |
| [qa-automation/](qa-automation/) | A small practice booking API that runs on your own laptop, plus a pytest test suite (39 tests) that writes an HTML report and a pass/fail chart. Works offline too | `WINDOWS_SETUP_FA.md` |
| [profile-designs/](profile-designs/) | Three different single-page profile designs (About + LinkedIn) plus a Windows checker that tells you if your page is ready | `validator/STEP_BY_STEP_VALIDATION_FA.md` |
| [github-pages-template/](github-pages-template/) | A clean, simple personal portfolio + CV website template you can publish for free on GitHub Pages (`USERNAME.github.io`) | `GITHUB_PAGES_GUIDE_FA.md` |

## A few things worth knowing

- **It all runs on Windows.** Each kit has a `.bat` file you can double-click, and a
  step-by-step guide in Farsi (`WINDOWS_SETUP_FA.md` / `GITHUB_PAGES_GUIDE_FA.md`) that
  walks you through installing Python, running the script, and fixing the usual errors.
- **The data is real and public.** The AMR numbers come from Hu et al. (2025), open
  access under CC BY, downloaded from BV-BRC. The raw files are included so you can
  check where every number came from (see `microbiology-amr/DATA_SOURCE.md`).
- **Please change things.** The point isn't to run the script once and stop. Try a
  different antibiotic, add a chart, break a test on purpose and see what happens.
  Then write down in your own words what you noticed. Small, honest observations
  make the nicest portfolio projects.

A suggested order: run the mini-project -> save your charts -> put them (and a short
note about what you found) into the website template -> publish it on GitHub Pages.

## Profile designs (single page with About + LinkedIn)

[profile-designs/](profile-designs/) has three different-looking single-page profile
designs. Each is just `index.html` + `style.css`, with your name, a short line about
your field, an About section and a LinkedIn link, ready to grow into a CV and projects
later. Pick the one that feels most like you, fill in the placeholders, and rewrite the
About part in your own words.

The same folder has a small checker, [profile-designs/validator/](profile-designs/validator/),
that you can double-click on Windows (`check_my_page.bat`). It tells you with a PASS / FIX
list whether your page is ready, and what to fix if it isn't. The Farsi guide is
`profile-designs/validator/STEP_BY_STEP_VALIDATION_FA.md`.

---

<div dir="rtl" lang="fa">

سلام! این‌ها سه پروژه‌ی کوچک برای تمرین هستند. همه روی یک لپ‌تاپ معمولی ویندوزی اجرا می‌شوند،
از داده‌های واقعی و عمومی و کم‌حجم استفاده می‌کنند، و هر کدام یک راهنمای قدم‌به‌قدم به فارسی دارند
تا خودت آن را اجرا کنی و بعد کم‌کم تغییرش بدهی. لازم نیست همه‌چیز را از اول بلد باشی؛
قدم به قدم جلو برو و اگر خطایی دیدی، نترس، متن خطا معمولاً خودش می‌گوید مشکل کجاست.

</div>
