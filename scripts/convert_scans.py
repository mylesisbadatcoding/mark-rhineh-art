#!/usr/bin/env python3
"""Convert every PDF in scans/ to a web JPEG in images/ and add new ones to paintings.json.
Needs poppler (pdftoppm) and Pillow. Run automatically by the 'Convert scans' GitHub Action."""
import glob, json, os, re, subprocess, tempfile
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JSON = os.path.join(ROOT, "paintings.json")

def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def main():
    os.makedirs(os.path.join(ROOT, "images"), exist_ok=True)
    data = json.load(open(JSON)) if os.path.exists(JSON) else []
    have = {p["image"] for p in data}
    for pdf in sorted(glob.glob(os.path.join(ROOT, "scans", "*.pdf"))):
        title = os.path.splitext(os.path.basename(pdf))[0].replace("_", " ").strip()
        rel = f"images/{slug(title)}.jpg"
        out = os.path.join(ROOT, rel)
        if os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(pdf):
            continue  # already converted
        try:
            with tempfile.TemporaryDirectory() as tmp:
                subprocess.run(["pdftoppm", "-jpeg", "-r", "200", "-f", "1", "-l", "1", "-singlefile", pdf,
                                os.path.join(tmp, "p")], check=True)
                img = Image.open(os.path.join(tmp, "p.jpg")).convert("RGB")
        except Exception as e:
            print(f"SKIPPED {os.path.basename(pdf)}: not a readable PDF ({e}). Re-upload it.")
            continue
        img.thumbnail((2000, 2000))
        img.save(out, "JPEG", quality=85, optimize=True)
        print("converted", os.path.basename(pdf), "->", rel, img.size)
        if rel not in have:
            data.append({"title": title, "year": "", "medium": "Oil on canvas", "size": "", "image": rel})
    json.dump(data, open(JSON, "w"), indent=2, ensure_ascii=False)

if __name__ == "__main__":
    main()
