#!/usr/bin/env python3
"""Download 10 public-domain landscape oil paintings from The Met Open Access API
into images/ and write paintings.json. Placeholders only: replace with Mark's work later.
Run by the 'Fetch placeholder paintings' GitHub Action (needs internet + Pillow)."""
import io, json, os, time, urllib.parse, urllib.request

API = "https://collectionapi.metmuseum.org/public/collection/v1"
UA = {"User-Agent": "mark-rhinehart-placeholder-fetch/1.0"}
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WANT = 10
MAX_PER_ARTIST = 2
QUERIES = ["Hudson River landscape", "Constable landscape", "Corot landscape", "Bierstadt landscape",
           "Thomas Cole landscape", "Inness landscape", "Monet landscape", "Sisley landscape",
           "Church landscape", "Cropsey landscape", "Durand landscape"]

def get(url, raw=False):
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                data = r.read()
            return data if raw else json.loads(data)
        except Exception as e:
            if attempt == 2:
                raise
            time.sleep(2)

def slug(s):
    return "".join(c if c.isalnum() else "-" for c in s.lower()).strip("-")[:60]

def main():
    from PIL import Image
    os.makedirs(os.path.join(ROOT, "images"), exist_ok=True)
    out, per_artist, seen = [], {}, set()
    for q in QUERIES:
        if len(out) >= WANT:
            break
        params = urllib.parse.urlencode({"hasImages": "true", "isPublicDomain": "true", "medium": "Paintings", "q": q})
        try:
            ids = get(f"{API}/search?{params}").get("objectIDs") or []
        except Exception as e:
            print("search failed", q, e); continue
        for oid in ids[:60]:
            if len(out) >= WANT:
                break
            if oid in seen:
                continue
            seen.add(oid)
            try:
                o = get(f"{API}/objects/{oid}")
            except Exception:
                continue
            artist = (o.get("artistDisplayName") or "").strip()
            medium = (o.get("medium") or "")
            if not (o.get("isPublicDomain") and o.get("primaryImage") and artist):
                continue
            if o.get("classification") != "Paintings" or "oil on canvas" not in medium.lower():
                continue
            if "landscape" not in (o.get("title") or "").lower() and "view" not in (o.get("title") or "").lower():
                continue
            if per_artist.get(artist, 0) >= MAX_PER_ARTIST:
                continue
            try:
                img = Image.open(io.BytesIO(get(o["primaryImage"], raw=True))).convert("RGB")
            except Exception as e:
                print("image failed", oid, e); continue
            img.thumbnail((1800, 1800))
            name = f"{len(out)+1:02d}-{slug(o['title'])}.jpg"
            img.save(os.path.join(ROOT, "images", name), "JPEG", quality=82, optimize=True)
            per_artist[artist] = per_artist.get(artist, 0) + 1
            out.append({"title": o["title"], "year": o.get("objectDate", ""), "medium": "Oil on canvas",
                        "size": "", "image": f"images/{name}",
                        "credit": f"PLACEHOLDER: {artist}, The Metropolitan Museum of Art (Open Access, public domain), object {oid}"})
            print("saved", name)
            time.sleep(0.3)
    with open(os.path.join(ROOT, "paintings.json"), "w") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    print(f"wrote {len(out)} paintings")
    if len(out) < WANT:
        raise SystemExit(f"only found {len(out)} of {WANT}")

if __name__ == "__main__":
    main()
