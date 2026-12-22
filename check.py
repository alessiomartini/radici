"""Controlla il contenuto. Uso: python check.py

- italiano (fonte): YAML valido, id unici, prerequisiti esistenti, file elencati in app.js;
- ogni altra lingua in content/<xx>/: stessi file, stessi id nello stesso ordine, stessi kind e prereq,
  stesso numero di soluzioni/uses/connessioni e la stessa matematica ($...$) nello stesso ordine.
"""
import re
from pathlib import Path

import yaml

root = Path(__file__).parent
listed = re.findall(r'"([\w-]+\.yaml)"', (root / "app.js").read_text(encoding="utf-8"))
langs = sorted(p.name for p in (root / "content").iterdir() if p.is_dir())
assert "it" in langs, "manca content/it/"


def load(lang):
    files = sorted(p.name for p in (root / "content" / lang).glob("*.yaml"))
    assert files == sorted(listed), f"{lang}: file {files} diversi da CONTENT in app.js {listed}"
    return [i for f in listed for i in yaml.safe_load((root / "content" / lang / f).read_text(encoding="utf-8"))]


MATH = re.compile(r"\$\$.*?\$\$|\$.*?\$", re.S)


def texts(i):
    """Tutto il testo mostrato di una carta, nell'ordine."""
    out = [i["title"], i["prompt"], i["answer"]]
    for s in i.get("solutions", []):
        out += [s["label"], s["steps"]] + [u["result"] for u in s.get("uses", [])]
    out += [i.get("structures", ""), i.get("applications", "")] + [c["note"] for c in i.get("connections", [])]
    return "\n".join(str(x) for x in out)


def math(i):
    """Le formule, senza ciò che si traduce: parole in \\text{...}, virgola decimale, rot/curl."""
    return [re.sub(r"\\text\{[^}]*\}", r"\\text{}", m).replace("{,}", ".").replace(r"\mathrm{rot}", r"\mathrm{curl}") for m in MATH.findall(texts(i))]


def shape(i):
    return (i["id"], i["kind"], i.get("prereq", []), [len(s.get("uses", [])) for s in i.get("solutions", [])],
            len(i.get("connections", [])), [k in i for k in ("structures", "applications", "source")])


items = load("it")
ids = [i["id"] for i in items]
assert len(ids) == len(set(ids)), f"id duplicati: {[i for i in ids if ids.count(i) > 1]}"
missing = {p for i in items for p in i.get("prereq", []) if p not in ids}
assert not missing, f"prerequisiti inesistenti: {missing}"
for i in items:
    assert i["kind"] in {"definizione", "proposizione", "formula", "teorema", "derivazione", "esercizio"}, i["id"]
    assert i.get("prompt") and i.get("answer"), i["id"]

for lang in langs:
    if lang == "it":
        continue
    other = load(lang)
    assert [i["id"] for i in other] == ids, f"{lang}: id o ordine diversi dall'italiano"
    for a, b in zip(items, other):
        assert shape(a) == shape(b), f"{lang}/{a['id']}: struttura diversa {shape(a)} != {shape(b)}"
        ma, mb = math(a), math(b)
        assert ma == mb, f"{lang}/{a['id']}: matematica diversa: {[x for x in ma if x not in mb] or [x for x in mb if x not in ma]}"

print(f"ok: {len(items)} carte, lingue {', '.join(langs)}")
