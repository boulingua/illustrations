"""Verify the public edition with Python 3.10+ and the standard library."""
import hashlib
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent
SVG = "{http://www.w3.org/2000/svg}"
CC = "{http://creativecommons.org/ns#}"
LICENCE = "https://creativecommons.org/licenses/by-sa/4.0/"
CREDIT = "S. Le Boulanger · Boulingua · CC BY-SA 4.0"


def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def check(drawing):
    path = drawing["path"]
    assert path == f'plates/{drawing["id"]}.svg'
    data = (ROOT / path).read_bytes()
    assert hashlib.sha256(data).hexdigest() == drawing["sha256"]
    assert b"<!" not in data and b"<?" not in data
    svg = ET.fromstring(data)
    assert svg.tag == SVG + "svg" and svg.get("viewBox") == "0 0 1200 700"
    assert svg.findtext(SVG + "title") == drawing["title"]["de"]
    assert svg.findtext(SVG + "metadata/" + CC + "license") == LICENCE
    assert len(svg.findall(SVG + "text")) == 1
    mark = svg[-1]
    assert mark.tag == SVG + "text" and mark.text == CREDIT
    assert mark.attrib == {"id": "credit", "x": "600", "y": "666", "text-anchor": "middle",
                           "fill": "#334d60", "font-family": "Arial, sans-serif", "font-size": "49"}
    assert svg.find(SVG + "svg").get("height") == "600"
    allowed = {SVG + tag for tag in ("svg", "title", "metadata", "rect", "path", "g", "ellipse", "text")}
    attributes = set(("width height viewBox role aria-labelledby id x y cx cy rx ry d fill stroke "
                      "stroke-width stroke-linecap stroke-linejoin transform text-anchor font-family font-size").split())
    for node in svg.iter():
        assert node.tag in allowed | {CC + "license"} and set(node.attrib) <= attributes
        assert not any("url" in v.lower() for v in node.attrib.values())


def verify():
    if not __debug__:
        raise RuntimeError("Run without -O")
    pictures = read("plates.json")
    by_id = {d["id"]: d for d in pictures}
    assert len(pictures) == len(by_id) == len({d["sha256"] for d in pictures}) == 254
    assert {d["path"] for d in pictures} == {p.relative_to(ROOT).as_posix() for p in (ROOT / "plates").iterdir()}
    for d in pictures:
        check(d)
    units = read("worksheets.json")
    assert len(units) == len({u["source"] for u in units}) == len({u["worksheet"] for u in units}) == 720
    for code in ("daf", "efl", "fle"):
        assert sum(u["worksheet"].startswith(f"https://boulingua.github.io/{code}/") for u in units) == 240
    assert {u["id"] for u in units} == set(by_id)
    for u in units:
        repo = re.fullmatch(r"https://github\.com/boulingua/(daf|efl|fle)/blob/[a-f0-9]{40}/content/.+/index.md",
                            u["source"]).group(1)
        lang = dict(daf="de", efl="en", fle="fr")[repo]
        assert u["alt"] == by_id[u["id"]]["title"][lang]
        assert re.fullmatch("[a-f0-9]{64}", u["sha256"])
        assert u["worksheet"].startswith(f"https://boulingua.github.io/{repo}/materials/worksheets/")
        assert u["worksheet"].endswith(".pdf") and "teacher" not in u["worksheet"]
    print(f"{len(pictures)} licensed plates, {len(units)} worksheets")
    templates = read("templates.json")
    keys = {c + "-" + r for c in ("efl", "daf", "fle") for r in ("learner", "teacher", "slide")}
    assert len(templates) == 9 and {t["key"] for t in templates} == keys
    assert {t["path"] for t in templates} == {p.relative_to(ROOT).as_posix() for p in (ROOT / "templates").iterdir()}
    assert len({d["sha256"] for d in pictures + templates}) == 263
    for t in templates:
        assert t["path"] == f'templates/{t["key"]}.svg'
        data = (ROOT / t["path"]).read_bytes()
        assert hashlib.sha256(data).hexdigest() == t["sha256"]
        assert b"<!" not in data and b"<?" not in data and b"href" not in data
        root = ET.fromstring(data)
        assert root.tag == SVG + "svg" and root.get("viewBox") == "0 0 240 120"
        assert root.findtext(SVG + "title") == t["alt"]
        assert root.findtext(SVG + "metadata/" + CC + "license") == t["license"] == LICENCE
        assert root[-1].tag == SVG + "text" and root[-1].text == t["credit"] == CREDIT
        assert root[-1].attrib == {"id": "credit", "x": "120", "y": "115", "text-anchor": "middle",
                                   "fill": "#252525", "font-size": "9.5", "font-family": "Arial, sans-serif"}
        for node in root.iter():
            assert node.tag in {SVG + tag for tag in ("svg", "title", "metadata", "rect", "path", "g", "text")} | {CC + "license"}
            assert all(not k.lower().startswith("on") and "url" not in v.lower() for k, v in node.attrib.items())
    print(f"{len(templates)} template drawings")


if __name__ == "__main__":
    verify()
