import os
import time
import requests

BIRDS = [
    "Asian Koel", "House Sparrow", "Common Myna", "Indian Peafowl",
    "Rose-ringed Parakeet", "Red-vented Bulbul", "Oriental Magpie-robin",
    "White-throated Kingfisher", "Spotted Owlet", "Common Tailorbird",
]
API = "https://commons.wikimedia.org/w/api.php"
HEADERS = {"User-Agent": "bird-sound-dataset-downloader/1.0 (student project)"}
OK_EXT = (".ogg", ".oga", ".wav", ".mp3", ".flac")
MAX_FILES = 8
MAX_BYTES = 8_000_000

for bird in BIRDS:
    folder = os.path.join("dataset", bird.replace(" ", "_"))
    os.makedirs(folder, exist_ok=True)
    for old in os.listdir(folder):
        if not old.lower().endswith(OK_EXT):
            os.remove(os.path.join(folder, old))
    params = {
        "action": "query", "format": "json",
        "generator": "search", "gsrnamespace": 6, "gsrlimit": 30,
        "gsrsearch": f'"{bird}" filetype:audio',
        "prop": "imageinfo", "iiprop": "url|size",
    }
    count = 0
    try:
        data = requests.get(API, params=params, headers=HEADERS, timeout=30).json()
        pages = data.get("query", {}).get("pages", {}).values()
        for p in pages:
            if count >= MAX_FILES:
                break
            info = p.get("imageinfo", [{}])[0]
            url = info.get("url", "")
            clean_url = url.split("?")[0]
            ext = os.path.splitext(clean_url)[1].lower()
            if ext not in OK_EXT or info.get("size", 0) > MAX_BYTES:
                continue
            time.sleep(1)
            r = requests.get(clean_url, headers=HEADERS, timeout=60)
            if r.status_code != 200 or len(r.content) < 20000:
                print("  skipped, status", r.status_code, "size", len(r.content))
                continue
            with open(os.path.join(folder, f"{count + 1}{ext}"), "wb") as f:
                f.write(r.content)
            count += 1
    except Exception as e:
        print("Problem with", bird, e)
    print(f"{bird}: {count} files")