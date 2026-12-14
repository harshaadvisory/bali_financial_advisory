"""Kirim semua URL di sitemap.xml ke IndexNow (Bing, Yandex, Seznam, Naver).

ChatGPT Search memakai indeks Bing, jadi jalankan ini setiap kali ada
perubahan besar, SETELAH perubahan tayang di main:

    python _tools/indexnow.py

Folder _tools tidak ikut dipublikasikan oleh GitHub Pages (Jekyll
mengabaikan folder berawalan garis bawah). File kunci <KEY>.txt di root
harus tetap ada dan bisa diakses publik.
"""
import json
import pathlib
import re
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
HOST = "balifinancialadvisory.com"
KEY = "188a819b9d24dbd747ca139696ec9bdc"


def main():
    urls = re.findall(r"<loc>(.*?)</loc>", (ROOT / "sitemap.xml").read_text(encoding="utf-8"))
    body = json.dumps({"host": HOST, "key": KEY, "keyLocation": f"https://{HOST}/{KEY}.txt",
                       "urlList": urls}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    with urllib.request.urlopen(req, timeout=30) as r:
        print(r.status, f"{len(urls)} URL dikirim")


if __name__ == "__main__":
    main()
