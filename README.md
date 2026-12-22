# Mark Rhinehart — landscape paintings

One-page portfolio hosted on GitHub Pages at www.markrhinehart.com.
No build step and no server: everything is static files.

## Files
- `index.html` — the whole site (HTML, CSS, JS), including the inquiry popup.
- `paintings.json` — the list of paintings shown on the page. **This is where titles, years, sizes live.**
- `scans/` — drop scanned PDFs or photos here.
- `images/` — web JPEGs (made automatically from the files in `scans/`).
- `CNAME` — tells GitHub Pages the custom domain. Don't delete it.
- `.github/workflows/convert-scans.yml` and `scripts/convert_scans.py` — the automatic PDF-to-JPEG conversion.

## Add a painting (PDF or photo)
1. Upload the file to the `scans/` folder (GitHub: Add file > Upload files). Name it after the painting, e.g. `Autumn Creek.pdf` or `Autumn Creek.jpg`. Accepted: PDF (page 1 is used), JPG, PNG, TIFF, WebP, and HEIC/HEIF (iPhone photos). Phone photos are rotated upright automatically.
2. The "Convert scans" Action runs by itself (about a minute). It makes a JPEG in `images/` and adds an entry to `paintings.json`.
3. Open `paintings.json` and fill in year, medium and size for the new entry.

If a file is empty or damaged, the Action skips it and says so in its log. Re-upload it.
Two files with the same name but different types (`dupe.jpg` and `dupe.png`) clash: only the first is converted. Rename one.

## Change a painting's name, year or size
Edit `paintings.json`: change `"title"`, `"year"`, `"medium"` or `"size"` for that painting. That is the only place the page reads them from.
Do not rename the PDF or the JPEG. Renaming the PDF makes the Action add a second entry, and the page uses the `"image"` path, not the picture's file name.
The order of entries in `paintings.json` is the order on the page.

## Remove a painting
Delete its entry in `paintings.json`. Optionally delete its JPEG in `images/` and its PDF in `scans/`.

## How the inquiry form works
- Every painting has "Inquire · Original" and "Inquire · Print" buttons. They open a popup with the painting and type filled in, plus name, email and message fields.
- Sending posts to the Web3Forms service, which emails the inquiry to the address the access key was created with. The visitor's email is included so Mark can reply to it. No mail account is needed on the site.
- The free Web3Forms plan allows 250 inquiries a month. The form has a hidden spam trap.
- If sending fails, the popup shows a link that opens a prefilled email instead (`mailto:`).
- The access key (`WEB3FORMS_KEY`) and fallback address (`EMAIL_USER`, `EMAIL_HOST`) are at the top of the `<script>` in `index.html`. The key is public by design.

### Change where inquiries go
1. Go to web3forms.com and create a new access key using the new email address.
2. Replace `WEB3FORMS_KEY` in `index.html` with the new key.
3. Optionally update `EMAIL_USER` / `EMAIL_HOST` for the fallback link and footer.

## Domain and HTTPS
- DNS is managed at Squarespace. Expected records: four A records for GitHub Pages (185.199.108.153, .109.153, .110.153, .111.153) on `@`, and a `www` CNAME to `mylesisbadatcoding.github.io`.
- Repo → Settings → Pages holds the custom domain and the "Enforce HTTPS" checkbox. Keep the `CNAME` file in the repo root.

## Limits
- GitHub Pages: site under 1 GB, single files under 100 MB, 100 GB a month bandwidth (soft limit).
- The site must stay a portfolio. GitHub does not allow Pages for running a store, so sales happen by email.
