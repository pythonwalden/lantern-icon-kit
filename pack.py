from pathlib import Path
from io import BytesIO
from zipfile import ZipFile, ZIP_DEFLATED
from PIL import Image
import json, sys, re, xml.etree.ElementTree as ET


def pack(config, target):
    config = Path(config)
    settings = json.loads(config.read_text(encoding="utf8"))
    root = ET.Element("HwTheme")
    for tag in ["title", "author", "version"]:
        ET.SubElement(root, tag).text = str(settings[tag])
    images = {}
    for entry in settings["icons"]:
        file = (config.parent / entry["file"]).resolve()
        if not file.is_relative_to(config.parent.resolve()):
            raise ValueError("Image must be local")
        data = file.read_bytes()
        with Image.open(BytesIO(data)) as image:
            if (
                image.format != "PNG"
                or image.width != image.height
                or image.width > 2048
            ):
                raise ValueError("Expected square PNG up to 2048 px")
            image.load()
        for name in entry["targets"]:
            if not re.fullmatch(r"[a-zA-Z_]\w*(?:\.[a-zA-Z_$][\w$]*)+", name):
                raise ValueError("Invalid Android target")
            if name in images:
                raise ValueError("Duplicate target " + name)
            images[name] = data
    if not images:
        raise ValueError("No icons")
    icons = BytesIO()
    with ZipFile(icons, "w", ZIP_DEFLATED) as z:
        for name, data in sorted(images.items()):
            z.writestr(name + ".png", data)
    with ZipFile(target, "x", ZIP_DEFLATED) as z:
        z.writestr(
            "description.xml", ET.tostring(root, encoding="utf-8", xml_declaration=True)
        )
        z.writestr("icons", icons.getvalue())
    return len(images)


if __name__ == "__main__":
    print(pack(*sys.argv[1:]), "targets")
