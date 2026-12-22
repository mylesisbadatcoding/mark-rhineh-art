# Mark Rhinehart — landscape paintings

One-page portfolio hosted on GitHub Pages.

## Files
- `index.html` — the whole site (HTML, CSS, JS). Inquiry email is set at the top of the script.
- `paintings.json` — the list of paintings shown on the page.
- `scans/` — drop scanned PDFs here.
- `images/` — web JPEGs (made automatically from the PDFs).

## Go live
1. Repo → Settings → Pages → Deploy from a branch → `main` / root.
2. Repo → Actions → "Fetch placeholder paintings" → Run workflow (adds 10 public-domain Met paintings as placeholders).

## Add Mark's paintings (scanned PDFs)
1. Upload each PDF to the `scans/` folder (GitHub: Add file > Upload files). Name it after the painting, e.g. `Autumn Creek.pdf`. Page 1 is used.
2. The 'Convert scans' Action runs by itself, makes a web JPEG in `images/` and adds the painting to `paintings.json` (about a minute).
3. Edit `paintings.json` to fill in year, medium and size for each painting.
4. Delete the placeholder images from `images/` and remove their entries from `paintings.json`. Keep `scripts/convert_scans.py` and `.github/workflows/convert-scans.yml`; the other workflow and script (placeholders) can be deleted.

Keep the whole site under 1 GB (GitHub Pages limit).
