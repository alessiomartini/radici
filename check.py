"""Controlla il contenuto. Uso: python check.py, oppure python check.py <campo> ... per i soli file indicati (anche non ancora in app.js).

- italiano (fonte): YAML valido, id unici, prerequisiti esistenti, file elencati in app.js;
- ogni altra lingua in content/<xx>/: stessi file, stessi id nello stesso ordine, stessi kind e prereq,
  stesso numero di soluzioni/uses/connessioni e la stessa matematica ($...$) nello stesso ordine.
"""
import re
import sys
from pathlib import Path

import yaml

root = Path(__file__).parent
listed = re.findall(r'"([\w-]+\.yaml)"', (root / "app.js").read_text(encoding="utf-8"))
if sys.argv[1:]:
    listed = [f"{a}.yaml" for a in sys.argv[1:]]
langs = sorted(p.name for p in (root / "content").iterdir() if p.is_dir())
assert "it" in langs, "manca content/it/"


def load(lang):
    files = sorted(p.name for p in (root / "content" / lang).glob("*.yaml"))
    assert sys.argv[1:] or files == sorted(listed), f"{lang}: file {files} diversi da CONTENT in app.js {listed}"
    return [i for f in listed for i in yaml.safe_load((root / "content" / lang / f).read_text(encoding="utf-8"))]


MATH = re.compile(r"\$\$.*?\$\$|\$.*?\$", re.S)


def texts(i):
    """Tutto il testo mostrato di una carta, nell'ordine."""
    out = [i["title"], i["prompt"], i["answer"]]
    for s in i.get("solutions", []):
        out += [s["label"], s["steps"]] + [u["result"] for u in s.get("uses", [])]
    out += [i.get("figure", ""), i.get("figure_answer", ""), i.get("structures", ""), i.get("applications", "")] + [c["note"] for c in i.get("connections", [])]
    return "\n".join(str(x) for x in out)


def math(i):
    """Le formule, senza ciò che si traduce: parole in \\text{...}, virgola decimale, rot/curl."""
    return [re.sub(r"\\text\{[^}]*\}", r"\\text{}", m).replace("{,}", ".").replace(r"\mathrm{rot}", r"\mathrm{curl}") for m in MATH.findall(texts(i))]


def shape(i):
    return (i["id"], i["kind"], i.get("prereq", []), [len(s.get("uses", [])) for s in i.get("solutions", [])],
            len(i.get("connections", [])), [k in i for k in ("structures", "applications", "source", "figure", "figure_answer")])


items = load("it")
ids = [i["id"] for i in items]
known = [i["id"] for p in (root / "content" / "it").glob("*.yaml") for i in yaml.safe_load(p.read_text(encoding="utf-8")) or []]
assert not (dup := {i for i in ids if known.count(i) > 1}), f"id duplicati: {dup}"
missing = {p for i in items for p in i.get("prereq", []) if p not in known}
assert not missing, f"prerequisiti inesistenti: {missing}"
for i in items:
    assert i["kind"] in {"definizione", "proposizione", "formula", "teorema", "derivazione", "esercizio"}, i["id"]
    assert i.get("prompt") and i.get("answer"), i["id"]
    for key, suffix in (("figure", ""), ("figure_answer", "-r")):
        assert (key in i) == (root / "img" / f"{i['id']}{suffix}.svg").exists(), f"{i['id']}: {key} e img/{i['id']}{suffix}.svg non corrispondono"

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
