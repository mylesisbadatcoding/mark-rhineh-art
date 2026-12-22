#!/usr/bin/env python3
"""Convert every PDF or photo in scans/ to a web JPEG in images/ and add new ones to paintings.json.
Accepts: .pdf (page 1), .jpg .jpeg .png .tif .tiff .webp, and .heic .heif (iPhone photos).
Needs poppler (pdftoppm), Pillow, and pillow-heif (for HEIC). Run by the 'Convert scans' GitHub Action."""
import glob, json, os, re, subprocess, tempfile
from PIL import Image, ImageOps

try:
    import pillow_heif
    pillow_heif.register_heif_opener()
except Exception:
    pillow_heif = None

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JSON = os.path.join(ROOT, "paintings.json")
EXTS = {".pdf", ".jpg", ".jpeg", ".png", ".tif", ".tiff", ".webp", ".heic", ".heif"}

def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def load(path):
    ext = os.path.splitext(path)[1].lower()
    if ext == ".pdf":
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(["pdftoppm", "-jpeg", "-r", "200", "-f", "1", "-l", "1", "-singlefile", path,
                            os.path.join(tmp, "p")], check=True)
            return Image.open(os.path.join(tmp, "p.jpg")).convert("RGB")
    if ext in (".heic", ".heif") and pillow_heif is None:
        raise RuntimeError("HEIC support (pillow-heif) is not installed")
    img = Image.open(path)
    img = ImageOps.exif_transpose(img)          # phone photos: apply rotation
    return img.convert("RGB")

def main():
    os.makedirs(os.path.join(ROOT, "images"), exist_ok=True)
    data = json.load(open(JSON)) if os.path.exists(JSON) else []
    have = {p["image"] for p in data}
    claimed = {}                                  # slug -> source file, to catch name clashes
    files = sorted(f for f in glob.glob(os.path.join(ROOT, "scans", "*"))
                   if os.path.splitext(f)[1].lower() in EXTS)
    for src in files:
        name = os.path.basename(src)
        title = os.path.splitext(name)[0].replace("_", " ").strip()
        rel = f"images/{slug(title)}.jpg"
        if rel in claimed:
            print(f"SKIPPED {name}: same name as {claimed[rel]} (rename one of them)")
            continue
        claimed[rel] = name
        out = os.path.join(ROOT, rel)
        if os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(src):
            continue  # already converted
        try:
            img = load(src)
        except Exception as e:
            print(f"SKIPPED {name}: could not read it ({e}). Re-upload it.")
            continue
        img.thumbnail((2000, 2000))
        img.save(out, "JPEG", quality=85, optimize=True)
        print("converted", name, "->", rel, img.size)
        if rel not in have:
            data.append({"title": title, "year": "", "medium": "Oil on canvas", "size": "", "image": rel})
    json.dump(data, open(JSON, "w"), indent=2, ensure_ascii=False)

if __name__ == "__main__":
    main()
