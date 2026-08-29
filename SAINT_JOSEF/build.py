# -*- coding: utf-8 -*-
"""Складання index.html із модулів у parts/.

   Порядок частин важливий: head → css → розмітка → графіка → застосунок.
   Після склеювання число молитов у мета-теґах підставляється з самих даних,
   щоб заголовок ніколи не розходився з тим, що лежить у data/.
"""
import io, os, re, json

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)

PARTS = ["01-head.html", "02-css.html", "03-body.html", "05-webgl.html", "06-app.html"]

def build():
    out = []
    for name in PARTS:
        path = os.path.join("parts", name)
        if not os.path.exists(path):
            raise SystemExit("Немає частини: " + path)
        out.append(io.open(path, encoding="utf-8").read())
    s = "".join(out)

    n = count_prayers()
    if n:
        s = re.sub(r"1\d{3} молитов",  "%d молитов" % n, s)
        s = re.sub(r"1\d{3} текстів",  "%d текстів" % n, s)

    with io.open("index.html", "w", encoding="utf-8") as f:
        f.write(s)

    report(s, n)

def count_prayers():
    path = os.path.join("data", "index.js")
    if not os.path.exists(path):
        print("! data/index.js не знайдено — число молитов у метаданих лишаю як є")
        return 0
    src = io.open(path, encoding="utf-8").read()
    m = re.search(r"items:(\[.*\])\};", src, re.S)
    return len(json.loads(m.group(1))) if m else 0

def report(s, n):
    print("index.html: %.0f КБ" % (len(s.encode("utf-8")) / 1024))
    if n:
        print("молитов у метаданих: %d" % n)
    if os.path.isdir("data"):
        files = os.listdir("data")
        total = sum(os.path.getsize(os.path.join("data", f)) for f in files)
        print("data/: %.2f МБ у %d файлах" % (total / 1048576, len(files)))

if __name__ == "__main__":
    build()
