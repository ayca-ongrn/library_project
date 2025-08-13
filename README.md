# Library Project (OOP + FastAPI)

Terminalde çalışan basit bir kütüphane uygulaması (OOP) ve bunun üzerine kurulu bir FastAPI servisi.

## Özellikler
- Kitap ekle/sil/listele (JSON persistans)
- ISBN ile Open Library'den otomatik veri çekme
- FastAPI ile REST API (GET/POST/DELETE)

## Kurulum
```bash
git clone <repo-url>
cd library_project
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
