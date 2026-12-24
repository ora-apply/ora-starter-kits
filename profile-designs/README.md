# Profile designs: three single-page starters

Three different looks for a personal page. Each one is a single page with your name,
a short line about your field, an **About** section and a **LinkedIn** link. Later you
can add a CV and projects underneath; there is already a small "coming soon" line
where they will go.

| Folder | Style |
|---|---|
| [design-1-editorial/](design-1-editorial/) | Warm ivory paper, forest-green text, a calm serif heading. Feels like a personal note. |
| [design-2-nordic/](design-2-nordic/) | Crisp white with a pale blue-grey top band, bold sans-serif name, LinkedIn button on the right. Clean and academic. |
| [design-3-studio/](design-3-studio/) | Warm stone background, charcoal text, terracotta details and a small monospace label. Modern and a bit engineering-minded. |

Each folder has just two files, `index.html` and `style.css`. No build tools, works
offline, and works on GitHub Pages as it is. Open `index.html` in your browser to see it.

## How to use one

1. Pick the design you like.
2. In your `USERNAME.github.io` repository, replace `index.html` with the one from that
   folder and upload `style.css` next to it.
3. Replace the placeholders with your own details: `YOUR_NAME`, `your-linkedin-handle`,
   `YOUR_LINKEDIN_URL`, `USERNAME.github.io` and `you@example.com`.
4. Rewrite the About paragraph in your own words (2-3 sentences is enough).
5. Check your page with the validator below.

Every page also has Open Graph tags and a small `schema.org` `Person` block in the
`<head>`, so search engines and AI tools can read who the page belongs to once you
fill in your details.

## Check your page yourself

[validator/](validator/) has a small checker that needs only Python 3:

- `validate_page.py` - the checker
- `check_my_page.bat` - double-click it on Windows and choose step 1, 2 or 3
- [validator/STEP_BY_STEP_VALIDATION_FA.md](validator/STEP_BY_STEP_VALIDATION_FA.md) - step-by-step guide in Farsi

It prints a PASS / FIX list and tells you exactly what to change.
