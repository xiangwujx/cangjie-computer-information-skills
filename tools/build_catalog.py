# -*- coding: utf-8 -*-
"""扫描两门学科源稿目录，生成 tools/catalog.json 并追加 README 两卷规模总表（新库首建）。"""
import os, json, re, io
from pypinyin import lazy_pinyin

ROOT = r"C:\cj\cs"
SRCROOT = r"E:\吴翔\书籍\哲学书\名著简牍"
SUBJECTS = [
    ("计算机科学与软件工程", "计算机科学与软件工程卷"),
    ("信息科学与数据科学", "信息科学与数据科学卷"),
]
START = 1
TAG = re.compile(r"[\s]*(SY|LY|FY|WY|TS|JG|Y|J|y|@)$")


def scan(sub):
    src = os.path.join(SRCROOT, sub)
    bases = {}
    for fn in os.listdir(src):
        stem, ext = os.path.splitext(fn)
        if ext.lower() not in (".md", ".docx"):
            continue
        bases.setdefault(stem, {})[ext.lower()] = fn
    items = []
    for stem, exts in bases.items():
        fn = exts.get(".md") or exts.get(".docx")
        label = stem.strip()
        for _ in range(2):
            label = TAG.sub("", label).strip()
        m = re.match(r"^(.*?)《(.+?)》$", label)
        if m:
            author, title = m.group(1).strip(), m.group(2).strip()
        else:
            author, title = "", label
        items.append({"label": label, "author": author, "title": title, "src": fn})
    uniq = {}
    for it in items:
        key = (it["author"], it["title"])
        old = uniq.get(key)
        if old is None or (old["src"].lower().endswith(".docx") and it["src"].lower().endswith(".md")):
            uniq[key] = it
    return list(uniq.values())


catalog = []
i = START
per_volume = []
for sub, volume in SUBJECTS:
    items = sorted(scan(sub), key=lambda it: it["label"])
    vol = []
    for it in items:
        py = "".join(lazy_pinyin(it["title"])).lower()[:60]
        py = re.sub(r"[^a-z0-9\-]", "", py)
        py = re.sub(r"-{2,}", "-", py).strip("-") or "book"
        c = {"idx": "p%03d" % i,
             "dir": "p%03d-%s" % (i, py),
             "volume": volume,
             "subject": sub,
             "label": it["label"],
             "author": it["author"] or "（待补）",
             "title": it["title"],
             "src": it["src"]}
        catalog.append(c)
        vol.append(c)
        i += 1
    per_volume.append((volume, vol))

cp = os.path.join(ROOT, "tools", "catalog.json")
io.open(cp, "w", encoding="utf-8", newline="\n").write(
    json.dumps(catalog, ensure_ascii=False, indent=1))

rp = os.path.join(ROOT, "README.md")
txt = io.open(rp, encoding="utf-8").read()
if "计算机科学与软件工程卷（" not in txt:
    for volume, vol in per_volume:
        rows = ["", "## %s（%d 册）" % (volume, len(vol)), "",
                "以「名著简牍·%s」解析稿为底本（同名 .md/.docx 取 .md），按一册一书蒸馏；卡片格式沿用 RIA++，目录与规模见下表。"
                % volume.replace("卷", ""), "",
                "| # | 书目 | 状态 | 目录 |", "|---|---|---|---|"]
        for c in vol:
            rows.append("| %s | %s | 待蒸馏 | `books/%s/` |" % (c["idx"][1:], c["label"], c["dir"]))
        rows.append("")
        txt = txt.rstrip("\n") + "\n" + "\n".join(rows) + "\n"
    io.open(rp, "w", encoding="utf-8", newline="\n").write(txt)

print("books=%d start=%d" % (len(catalog), START))
for volume, vol in per_volume:
    print("%s: %d" % (volume, len(vol)))
for c in catalog:
    print(c["idx"], c["dir"], "|", c["label"], "|", c["src"])
