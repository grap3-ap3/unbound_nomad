"""Give every <img> in the built HTML loading=, width= and height=.

Only missing attributes are added; existing ones and the image files are left alone.
"""
import logging
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

from PIL import Image
from pelican import signals

log = logging.getLogger(__name__)
TAG = re.compile(r"""<img\b(?:[^>"']|"[^"]*"|'[^']*')*>""", re.I)
ATTR = re.compile(r"""([^\s=/<>"']+)(?:\s*=\s*("[^"]*"|'[^']*'|[^\s>]+))?""")
HOSTS = {"", "unboundnomad.com", "www.unboundnomad.com"}


def image_size(path):
    with Image.open(path) as im:
        w, h = im.size
        if im.getexif().get(274) in (5, 6, 7, 8):  # rotated by EXIF orientation
            w, h = h, w
    return w, h


def fix_page(page, root):
    def fix(m):
        tag = m.group(0)
        attrs = {k.lower(): (v or "").strip("\"'") for k, v in ATTR.findall(tag[4:])}
        add = []
        if "loading" not in attrs:
            add.append('loading="lazy"')
        if "width" not in attrs or "height" not in attrs:
            url = urlsplit(attrs.get("src", ""))
            rel = unquote(url.path)
            file = root / rel.lstrip("/") if rel.startswith("/") or url.netloc else page.parent / rel
            try:
                if url.netloc not in HOSTS:
                    raise ValueError("remote image")
                w, h = image_size(file)
                if "width" in attrs:
                    h, w = round(int(attrs["width"]) * h / w), None
                elif "height" in attrs:
                    w, h = round(int(attrs["height"]) * w / h), None
                if w is not None:
                    add.append('width="%d"' % w)
                if h is not None:
                    add.append('height="%d"' % h)
            except (OSError, ValueError) as e:
                log.warning("img_attrs: no size for %s in %s (%s)", attrs.get("src"), page.name, e)
        if not add:
            return tag
        end = "/>" if tag.endswith("/>") else ">"
        return tag[:-len(end)].rstrip() + " " + " ".join(add) + (" />" if end == "/>" else ">")

    old = page.read_bytes().decode("utf-8")
    new = TAG.sub(fix, old)
    if new != old:
        page.write_bytes(new.encode("utf-8"))


def run(pelican):
    root = Path(pelican.output_path)
    for page in root.rglob("*.html"):
        fix_page(page, root)


def register():
    signals.finalized.connect(run)
