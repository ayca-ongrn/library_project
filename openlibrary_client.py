import requests

BASE = "https://openlibrary.org"

def _resolve_author_names(author_refs):
    """authors alanındaki /authors/... referanslarını isimlere çevirir."""
    names = []
    if not isinstance(author_refs, list):
        return names
    for ref in author_refs:
        # ref örn: {"key": "/authors/OL23919A"}
        key = ref.get("key")
        if not key:
            continue
        try:
            r = requests.get(f"{BASE}{key}.json", timeout=10)
            if r.status_code == 200:
                name = r.json().get("name")
                if name:
                    names.append(name)
        except requests.RequestException:
            continue
    return names

def fetch_by_isbn(isbn: str):
    """
    Open Library'den ISBN ile kitap verisi çeker.
    dönen sözlük: {"title": ..., "author": ..., "isbn": ...}
    bulunamazsa None döner.
    """
    try:
        r = requests.get(f"{BASE}/isbn/{isbn}.json", timeout=10)
    except requests.RequestException:
        return None

    if r.status_code != 200:
        return None

    data = r.json()
    title = data.get("title")
    author_names = _resolve_author_names(data.get("authors", []))
    author = " / ".join(author_names) if author_names else "Bilinmiyor"

    if not title:
        return None

    return {"title": title, "author": author, "isbn": isbn}
