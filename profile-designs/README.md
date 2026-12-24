# Profile designs: three single-page starters

Three different looks for a personal page. Each one is a single page with your **photo**,
your name, a short line about your field, an **About** section, a **LinkedIn** link and a
**CV** link. Later you can add projects underneath; there is already a small "coming soon" line
where they will go.

| Folder | Style |
|---|---|
| [design-1-editorial/](design-1-editorial/) | Warm ivory paper, forest-green text, a calm serif heading and a soft round photo beside your name. Feels like a personal note. |
| [design-2-nordic/](design-2-nordic/) | Crisp white with a pale blue-grey top band, a softly-rounded square photo, bold sans-serif name, LinkedIn button on the right. Clean and academic. |
| [design-3-studio/](design-3-studio/) | Warm stone background, charcoal text, terracotta details, a small monospace label and a structured portrait with a charcoal edge. Modern and a bit engineering-minded. |

Each folder has just two files, `index.html` and `style.css`. You add two more files yourself: your photo, named `photo.jpg`, and your CV, named `cv.pdf`. No build tools, works
offline, and works on GitHub Pages as it is. Open `index.html` in your browser to see it.

## How to use one

1. Pick the design you like.
2. In your `USERNAME.github.io` repository, replace `index.html` with the one from that
   folder and upload `style.css` next to it.
3. Add your photo: pick a clear, friendly, well-lit picture of yourself (a square or
   portrait crop works best), rename it to exactly `photo.jpg`, and put it in the same
   folder as `index.html` and `style.css`. On GitHub use **Add file -> Upload files**.
   The page crops it nicely around your face. If the photo is missing, the spot shows a
   soft background colour instead of looking broken.
4. Replace the placeholders with your own details: `YOUR_NAME`, `your-linkedin-handle`,
   `YOUR_LINKEDIN_URL`, `USERNAME.github.io` and `you@example.com`.
5. Rewrite the About paragraph in your own words (2-3 sentences is enough).
6. Add your CV: save it as a PDF named exactly `cv.pdf` and put it in the same folder as
   `index.html`, `style.css` and `photo.jpg` (GitHub: **Add file -> Upload files**).
   The **CV** button on the page opens it in a new tab. Use a public-safe version of your CV:
   leave out your home address, phone number and birth date. Keep it under 10 MB.
7. Check your page with the validator below.

Every page also has Open Graph tags and a small `schema.org` `Person` block in the
`<head>`, so search engines and AI tools can read who the page belongs to once you
fill in your details.

## Check your page yourself

[validator/](validator/) has a small checker that needs only Python 3:

- `validate_page.py` - the checker
- `check_my_page.bat` - double-click it on Windows and choose step 1, 2 or 3
- [validator/STEP_BY_STEP_VALIDATION_FA.md](validator/STEP_BY_STEP_VALIDATION_FA.md) - step-by-step guide in Farsi

It prints a PASS / FIX list and tells you exactly what to change.
