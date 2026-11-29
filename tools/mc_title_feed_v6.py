"""Zusatzfeed v6 (29.11.2026): einheitliche Varianten-Titel nach der Amazon-Logik.

python tools/mc_title_feed_v6.py ALT_v5.csv NEU_DE.csv NEU_AT.txt AENDERUNGEN.csv [--cache produkte.json]

Muster (max. 150 Zeichen, das Wichtige in den ersten 70):
  {Marke} {Qualität} {Produktwort} {Maß} cm {farbfamilie} | {Dessin} {Farbname} | {Set-Angabe} | {Material} | Modell {Artikelnr}

Umfang:
  schritt1  Varianten ohne Zeile im alten Feed. Biber-Familie -> Logik aus mc_title_feed.py inkl. custom_label_0,
            Spannbettlaken -> Logik aus mc_laken_titles.py (Label vom Geschwister), sonst neues Muster.
  schritt2  vorhandene Bettwäsche-Zeilen ohne custom_label_0, Qualität nicht Biber/Flanell/Fleece/Nicki.
  schritt4  Kopfkissenbezug (auch Doppelpack), Auflage, Inlett, Wohndecke, Decke.
Unverändert bleiben: alle Zeilen mit custom_label_0, Fleece/Nicki/Flanell, bestehende Laken-, Betttuch-,
Bademantel-, Handtuch-, Hoodie- und Waschhandschuh-Zeilen. Gutscheine bekommen keine Zeile.
Keine Herkunftsaussagen, keine Werbewörter. Schreibt nichts in Shopify oder das Merchant Center.
"""
from __future__ import annotations

import csv
import html
import io
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
GEO = HERE.parents[1] / "biberna-geo" / "umsetzung"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(GEO))

import mc_title_feed as v3  # noqa: E402  (Biber-Familie, unveränderte Logik)

MAX_LEN = 150
FAMILY_COLLECTIONS = v3.COLLECTIONS
STEP4_TYPES = {"Kopfkissenbezug", "Kopfkissenbezug doppelpack", "Auflage", "Inlett", "Wohndecke", "Decke"}
DESSIN_GRUPPEN = {"Uni", "Streifen", "Karo", "Blumen", "Blätter", "Paisley", "Tiere", "Früchte", "Sterne", "Leo"}
BRANDS = ["biberna Sleep & Protect", "Sleep & Protect", "Daniel Hechter", "Hechter Paris", "SID MAURER",
          "Sid Maurer", "Castell", "biberna"]
QUAL_NORM = [  # (Muster im Shop-Titel, Schreibweise im Feed) – spezifisch vor allgemein
    (r"^Polycotton Renforce$", "Polycotton-Renforcé"), (r"^Baumwoll Renforce$", "Renforcé"), (r"^Renforce$", "Renforcé"),
    (r"^Poly-Cotton Seersucker$", "Polycotton-Seersucker"), (r"^Mi[kc]rofaser Seersucker$", "Mikrofaser Seersucker"),
    (r"^Baumwoll Seersucker$", "Seersucker"), (r"^Baumwoll Satin$", "Baumwoll-Satin"), (r"^Baumwoll Linon$", "Linon"),
    (r"^Mi[kc]rofaser Satin$", "Mikrofaser Satin"), (r"^Microfaser$", "Mikrofaser"), (r"^Pique$", "Piqué"),
]
# Laken-Typen wie in mc_laken_titles.py (dort wird beim Import ein Token-Modul geladen, deshalb hier gespiegelt)
LAKEN_TYPES = [
    (r"Feinjersey Kinder", "Kinder Jersey", "Feinjersey"), (r"Jersey-Elastic-Boxspring", "Boxspring Jersey", "Jersey-Elastic-Boxspring"),
    (r"Jersey-Elastic-Topper", "Topper Jersey", "Jersey-Elastic-Topper"), (r"Jersey-Elastic", "Jersey Elastic", "Jersey-Elastic"),
    (r"Jersey-Stretch", "Jersey Stretch", "Jersey-Stretch"), (r"Feinjersey", "Jersey", "Feinjersey"), (r"Jersey", "Jersey", "Jersey"),
    (r"Feinbiber-Stretch", "Biber Stretch", "Feinbiber-Stretch"), (r"Feinbiber", "Biber", "Feinbiber"),
    (r"Melange-Flanell", "Biber Flanell", "Melange-Flanell"), (r"Frottee", "Frottee", "Frottee-Stretch"),
    (r"Stretchmolton", "Molton Stretch", "Stretchmolton"),
]


def farb_zuordnung() -> dict:
    """Farbname -> Familie, aus biberna-geo/umsetzung/farbfamilien_2026_11_21.py gelesen (ohne das Modul auszuführen)."""
    src = (GEO / "farbfamilien_2026_11_21.py").read_text(encoding="utf-8")
    block = re.search(r"FAMILIE = (\{.*?\n\})", src, re.S).group(1)
    familie = eval(block, {"__builtins__": {}})  # reines Literal aus der eigenen Datei
    return {f.lower(): fam for fam, farben in familie.items() for f in farben}


def fetch() -> dict:
    import shopify_api as sa
    shop, tok, _ = sa.connect()
    q = """query($c:String){ products(first:40, after:$c, query:"status:active"){ pageInfo{hasNextPage endCursor}
     nodes{ legacyResourceId title handle productType vendor tags descriptionHtml
      variants(first:130){nodes{ legacyResourceId title sku selectedOptions{name value} }} } } }"""
    out, c = [], None
    while True:
        d = sa.gql(shop, tok, q, {"c": c})
        d = d.get("data", d)["products"]
        out += d["nodes"]
        if not d["pageInfo"]["hasNextPage"]:
            break
        c = d["pageInfo"]["endCursor"]
    fam = set()
    cq = """query($h:String!,$c:String){collectionByHandle(handle:$h){products(first:250,after:$c){
      pageInfo{hasNextPage endCursor} nodes{legacyResourceId}}}}"""
    for h in FAMILY_COLLECTIONS:
        c = None
        while True:
            d = sa.gql(shop, tok, cq, {"h": h, "c": c})
            d = d.get("data", d)["collectionByHandle"]["products"]
            fam |= {n["legacyResourceId"] for n in d["nodes"]}
            if not d["pageInfo"]["hasNextPage"]:
                break
            c = d["pageInfo"]["endCursor"]
    return {"products": out, "biber_family": sorted(fam)}


def tags(p: dict, key: str) -> list[str]:
    return [t.split(":", 1)[1].strip() for t in p["tags"] if t.startswith(key + ":")]


def opt(v: dict, name: str) -> str:
    return next((o["value"] for o in v["selectedOptions"] if o["name"] == name), "")


def brand_of(title: str) -> tuple[str, str]:
    for b in BRANDS:
        if title.startswith(b + " "):
            return b, title[len(b):].strip()
    return "", title


def strip_nr(title: str) -> str:
    return re.sub(r"\s*\(\d{6,7}\)\s*$", "", title).strip()


def parse_size(value: str) -> dict:
    """'1x 135x200 cm + 1x 80x80 cm' -> Hauptmaß, Anzahl, Zusatzteile; '1x 90x190 cm - 100x200 cm' -> Spanne."""
    val = value.strip()
    if "+" not in val and re.search(r"\d\s*cm\s*-\s*\d", val):
        sizes = re.findall(r"\d{2,3}x\d{2,3}", val)
        n = int((re.match(r"(\d+)x\s", val) or [0, 1])[1])
        return {"mass": "-".join(sizes[:2]), "n": n, "extra": [], "w": int(sizes[0].split("x")[0]), "h": int(sizes[0].split("x")[1])}
    parts = [x.strip() for x in val.split("+")]
    parsed = []
    for part in parts:
        m = re.match(r"(?:(\d+)x\s+)?(\d{2,3}(?:-\d{2,3})?x\d{2,3})", part)
        if not m:
            return {"mass": re.sub(r"^\d+x\s+", "", val).replace(" cm", ""), "n": 1, "extra": [], "w": 999, "h": 999}
        parsed.append((int(m.group(1) or 1), m.group(2)))
    n, mass = parsed[0]
    w, h = (int(x.split("-")[-1]) for x in mass.split("x"))
    return {"mass": mass, "n": n, "extra": parsed[1:], "w": w, "h": h}


def set_text(extra: list[tuple[int, str]]) -> str:
    if not extra:
        return ""
    if all(n == 1 for n, _ in extra):
        if len(extra) == 1:
            return f"mit Kissenbezug {extra[0][1]} cm"
        return "mit Kissenbezügen " + " und ".join(s for _, s in extra) + " cm"
    if len({n for n, _ in extra}) == 1:
        je = "je " if len(extra) > 1 else ""
        return f"mit {je}{extra[0][0]} Kissenbezügen " + " und ".join(s for _, s in extra) + " cm"
    return "mit " + " und ".join(f"{n} Kissenbezügen {s} cm" if n > 1 else f"Kissenbezug {s} cm" for n, s in extra)


def material(p: dict) -> str:
    if re.search(r"wasserdicht|wasserundurchl", p["title"], re.I):
        return ""                                   # beschichtete Artikel: keine Materialaussage im Titel
    if "Material: 100 % Baumwolle" in p["tags"]:
        return "100 % Baumwolle"
    m = re.search(r"Material\s*(?:</[^>]+>\s*)*(?:<[^>]+>\s*)*([^<]{3,90})<", p["descriptionHtml"] or "")
    if not m:
        return ""
    t = html.unescape(m.group(1)).strip()
    t = re.sub(r",?\s*\d+\s*g/m²", "", t)
    t = re.sub(r"(\d)\s*%", r"\1 %", t).replace(" / ", ", ")
    t = re.sub(r"\s{2,}", " ", t).strip(" ,;")
    if "%" not in t and "lyocell" not in t.lower():
        return ""                                   # nicht sicher lesbar -> weglassen
    if re.search(r"made in|germany|deutschland|premium", t, re.I) or len(t) > 50:
        return ""
    return t


def family_of(colour: str, zu: dict) -> str:
    fam = zu.get(colour.lower(), "")
    return {"Violett": "lila"}.get(fam, fam.lower())


def same_colour(colour: str, fam: str) -> bool:
    n = lambda s: s.lower().replace("ss", "ß")
    return bool(fam) and n(colour) == n(fam)


def artnr(v: dict, p: dict) -> str:
    m = re.match(r"(\d{6,7})", v.get("sku") or "") or re.search(r"\((\d{6,7})\)\s*$", p["title"])
    return m.group(1).zfill(7) if m else ""


def join(sections: list[str]) -> str:
    return re.sub(r"\s{2,}", " ", " | ".join(s.strip() for s in sections if s and s.strip())).strip()


def fit(head: str, sec2: str, pack: str, mat: str, nr: str) -> str:
    modell = f"Modell {nr}" if nr else ""
    kurz = re.sub(r"\s*\([^)]*\)", "", mat)            # "100 % Polyester (Mikrofaser)" -> "100 % Polyester"
    for parts in ([head, sec2, pack, mat, modell], [head, sec2, pack, kurz, modell], [head, sec2, pack, modell],
                  [head, sec2, kurz, modell], [head, sec2, modell], [head, modell]):
        t = join(parts)
        if len(t) <= MAX_LEN:
            return t
    return join([head])[:MAX_LEN]


def bedding_title(p: dict, v: dict, zu: dict, stats: Counter) -> str | None:
    brand, rest = brand_of(strip_nr(p["title"]))
    m = re.match(r"^(.*?)[\s-]*(Kinderbettwäsche|Weihnachtsbettwäsche|Bettwäsche)\b\s*(.*)$", rest)
    if not m:
        stats["bettwäsche_titel_nicht_lesbar"] += 1
        return None
    qual, wort, tail = m.group(1).strip(), m.group(2), m.group(3).strip()
    for pat, new in QUAL_NORM:
        if re.match(pat, qual):
            qual = new
            break
    qual = re.sub(r"(?<![\w-])Renforce(?![\w-])", "Renforcé", qual)
    if not qual:
        qual = (tags(p, "Qualität") or [""])[0]
    wort = "Kinderbettwäsche" if wort == "Kinderbettwäsche" else "Bettwäsche"
    name = tail.split("–")[0].strip() if not tail.startswith("–") else ""
    if not name:
        name = next((d for d in tags(p, "Dessin") if d in DESSIN_GRUPPEN), "")
        stats["dessin_aus_tag" if name else "ohne_dessin"] += 1
    else:
        stats["dessin_aus_titel"] += 1
    s = parse_size(opt(v, "Größe"))
    if s["w"] < 100 and s["h"] <= 100:
        wort = "Kissenbezug"
    colour = opt(v, "Farbe")
    fam = family_of(colour, zu)
    if not fam:
        stats["ohne_farbfamilie"] += 1
    mat = material(p)
    if not mat:
        stats["ohne_material"] += 1
    head = f"{brand} {qual} {wort} {s['mass']} cm {fam}"
    sec2 = f"{name} {'' if same_colour(colour, fam) else colour}"
    pack = set_text(s["extra"]) if wort != "Kissenbezug" else ""
    if s["n"] > 1:
        pack = join([f"{s['n']}er-Pack", pack])
    return fit(head, sec2, pack, mat, artnr(v, p))


def other_title(p: dict, v: dict, zu: dict, stats: Counter) -> str:
    core = strip_nr(p["title"]).split(" – ")[0].strip()
    core = re.sub(r"\s+\d{2,3}x\d{2,3}\s*cm$", "", core)
    s = parse_size(opt(v, "Größe"))
    colour = opt(v, "Farbe")
    name, setinfo = "", ""
    km = re.match(r"^(.*?)\s*(?:Doppelpack\s+)?(?:Kopfkissenbezug|Kissenbezug)\s*(.*)$", core)
    if p["productType"].startswith("Kopfkissenbezug") and km:
        # Mix-&-Match-Artikel führen unter dem Typ Kopfkissenbezug auch Bezüge in Deckenmaß
        wort = "Bettwäsche" if s["w"] >= 100 else "Kissenbezug"
        core, name = f"{km.group(1)} {wort}", km.group(2).strip()
        setinfo = set_text(s["extra"]) if wort == "Bettwäsche" else ""
    fam = family_of(colour, zu)
    if not fam:
        stats["ohne_farbfamilie"] += 1
    mat = material(p)
    if not mat:
        stats["ohne_material"] += 1
    mass = f"{s['mass']} cm" if re.search(r"\d", s["mass"]) else s["mass"]
    head = f"{core} {mass} {fam}"
    sec2 = f"{name} {'' if same_colour(colour, fam) else colour}"
    pack = join([f"{s['n']}er-Pack" if s["n"] > 1 else "", setinfo])
    return fit(head, sec2, pack, mat, artnr(v, p))


def laken_title(p: dict, v: dict) -> str | None:
    hit = next(((k, q) for pat, k, q in LAKEN_TYPES if re.search(pat, p["title"])), None)
    if not hit:
        return None
    kind, quality = hit
    text = re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", p["descriptionHtml"] or ""))
    m = re.search(r"(?:Matratzenhöhen?|Höhe|Steghöhe)\s*(?:von\s*)?bis(?:\s*zu)?\s*(\d{1,2})\s*cm", text) or \
        re.search(r"bis\s*(\d{1,2})\s*cm\s*(?:Matratzenhöhe|Höhe|Steghöhe)", text)
    steg = f" – bis {m.group(1)} cm Steghöhe" if m else ""
    t = p["title"]
    brand = "Sleep & Protect" if t.startswith("Sleep & Protect") else "Castell" if t.startswith("Castell") else "biberna"
    return f"{kind} Spannbettlaken {parse_size(opt(v, 'Größe'))['mass']} cm {opt(v, 'Farbe')}{steg} – {brand} {quality}"[:MAX_LEN]


def plain_title(p: dict, v: dict) -> str:
    """Stil der bestehenden Altzeilen: '<Shop-Titel-Kern> <Farbe> <Maß> cm' (Betttuch, Handtuch-Sets usw.)."""
    core = strip_nr(p["title"]).split(" – ")[0].strip()
    val = opt(v, "Größe")
    if "+" in val:
        teile = sum(int(n) for n in re.findall(r"(\d+)x\s", val))
        return f"{core} {opt(v, 'Farbe')} Set {teile}-teilig"
    return f"{core} {opt(v, 'Farbe')} {parse_size(val)['mass']} cm"


def family_title(p: dict, v: dict) -> tuple[str, str] | None:
    """Adapter auf mc_title_feed.build_title (erwartet das öffentliche Katalogformat)."""
    quals = tags(p, "Qualität")
    if "flanell" in p["title"].lower():
        quals = sorted(quals, key=lambda q: "flanell" not in q.lower())
    shim = {"title": p["title"], "product_type": p["productType"],
            "tags": [t for t in p["tags"] if not t.startswith("Qualität:")] + [f"Qualität: {q}" for q in quals]}
    title = v3.build_title(shim, {"option1": opt(v, "Farbe"), "option2": opt(v, "Größe")})
    if not title:
        return None
    return title, ("biber" if title.startswith("Biber ") else "flanell")


def size_col(v: dict) -> str:
    val = opt(v, "Größe")
    s = parse_size(val)
    return f"{s['mass']} cm" if re.search(r"\d", s["mass"]) else val


def main() -> None:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    old_path, out_de, out_at, out_chg = (Path(a) for a in args[:4])
    cache = sys.argv[sys.argv.index("--cache") + 1] if "--cache" in sys.argv else None
    data = json.load(open(cache, encoding="utf-8")) if cache else fetch()
    prods, fam_ids = data["products"], set(data["biber_family"])
    zu = farb_zuordnung()

    rows = list(csv.reader(io.open(old_path, encoding="utf-8-sig", newline="")))
    header, body = rows[0], [list(r) for r in rows[1:]]
    by_id = {r[0]: r for r in body}
    stats, groups, changes, new_labels = Counter(), Counter(), [], []
    active = 0
    for p in prods:
        if p["productType"] == "Gutschein":
            continue
        is_bed = "Kategorie: Bettwäsche" in p["tags"]
        qual = " ".join(tags(p, "Qualität")).lower() + " " + p["title"].lower()
        winter = bool(re.search(r"fleece|nicki|flanell|biber(?!na)", qual))
        sibling_label = next((r[3] for k, r in by_id.items() if k.startswith(f"shopify_ZZ_{p['legacyResourceId']}_")), "")
        for v in p["variants"]["nodes"]:
            active += 1
            fid = f"shopify_ZZ_{p['legacyResourceId']}_{v['legacyResourceId']}"
            row = by_id.get(fid)
            title = label = group = None
            if row is None:
                group, label = "schritt1", ""
                if p["productType"] == "Spannbetttuch":
                    title, label = laken_title(p, v), sibling_label
                elif p["legacyResourceId"] in fam_ids and (ft := family_title(p, v)):
                    title, label = ft
                elif p["productType"] in STEP4_TYPES:
                    title = other_title(p, v, zu, stats)
                elif is_bed and not winter:
                    title = bedding_title(p, v, zu, stats)
                elif is_bed:
                    title = bedding_title(p, v, zu, stats)      # Fleece/Nicki ohne Altzeile: schlichtes Muster
                title = title or plain_title(p, v)
                by_id[fid] = [fid, title, size_col(v), label]
                body.append(by_id[fid])
                changes.append([fid, "", title, group])
                if label:
                    new_labels.append((p["title"], opt(v, "Farbe"), opt(v, "Größe"), label))
            else:
                if row[3]:
                    continue                                     # custom_label_0 gesetzt -> unberührt
                if is_bed and not winter:
                    group, title = "schritt2", bedding_title(p, v, zu, stats)
                elif p["productType"] in STEP4_TYPES:
                    group, title = "schritt4", other_title(p, v, zu, stats)
                if title and title != row[1]:
                    changes.append([fid, row[1], title, group])
                    row[1] = title
            if group:
                groups[group] += 1

    for path, enc in ((out_de, "utf-8"), (out_at, "utf-8-sig")):
        with io.open(path, "w", encoding=enc, newline="") as f:
            csv.writer(f).writerows([header] + body)
    out_chg.parent.mkdir(exist_ok=True)
    with io.open(out_chg, "w", encoding="utf-8-sig", newline="") as f:
        csv.writer(f).writerows([["id", "titel_alt", "titel_neu", "gruppe"]] + changes)

    lens = [len(r[1]) for r in body]
    print(f"Varianten aktiv ohne Gutschein: {active} | Zeilen v6: {len(body)} | verwaiste Altzeilen: {len(body) - active}")
    print("im Umfang je Gruppe:", dict(groups), "| tatsächlich geändert/neu:", dict(Counter(c[3] for c in changes)))
    print("Titel > 150:", sum(n > MAX_LEN for n in lens), "| leer:", sum(not r[1] for r in body),
          "| doppelte IDs:", len(body) - len({r[0] for r in body}))
    print("Datenlücken:", dict(stats))
    print("neue custom_label_0:", dict(Counter(x[3] for x in new_labels)))
    for x in sorted(set((a, d) for a, _, _, d in new_labels)):
        print("   ", x)


if __name__ == "__main__":
    main()
