import argparse
import csv
from xml.etree.ElementTree import Element, SubElement, tostring
from xml.dom import minidom


def prettify(elem: Element) -> str:
    raw = tostring(elem, encoding="utf-8")
    parsed = minidom.parseString(raw)
    s = parsed.toprettyxml(indent="    ")
    # Match exactly: <?xml version="1.0"?>
    return s.replace('<?xml version="1.0" ?>', '<?xml version="1.0"?>', 1)


def split_values(values_str: str) -> list[str]:
    # values come like: "male,female"
    # allow comma or pipe
    s = (values_str or "").strip().strip('"').strip("'")
    if not s:
        return []
    sep = "," if "," in s else ("|" if "|" in s else None)
    if sep:
        return [v.strip() for v in s.split(sep) if v.strip()]
    return [s]


def csv_to_themis_xml(
    csv_path: str,
    out_xml: str,
    settings_name: str,
    command: str,
    seed: int,
    max_samples: int,
    min_samples: int,
    threshold: float,
    conf: float,
    margin: float,
):
    settings = Element("settings")
    SubElement(settings, "name").text = settings_name
    SubElement(settings, "command").text = command
    SubElement(settings, "seed").text = str(seed)
    SubElement(settings, "max_samples").text = str(max_samples)
    SubElement(settings, "min_samples").text = str(min_samples)

    inputs_el = SubElement(settings, "inputs")

    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        required = {"name", "type", "values"}
        if not required.issubset(set(reader.fieldnames or [])):
            raise ValueError(f"CSV must have columns: {sorted(required)}. Found: {reader.fieldnames}")

        for i, row in enumerate(reader, start=2):  # start=2 because header is line 1
            name = (row.get("name") or "").strip()
            typ = (row.get("type") or "").strip()
            values = row.get("values") or ""

            if not name:
                raise ValueError(f"Line {i}: 'name' is empty.")
            if not typ:
                raise ValueError(f"Line {i}: 'type' is empty.")

            inp = SubElement(inputs_el, "input")
            SubElement(inp, "name").text = name
            SubElement(inp, "type").text = typ

            vals_el = SubElement(inp, "values")
            for v in split_values(values):
                SubElement(vals_el, "value").text = v

    tests_el = SubElement(settings, "tests")
    test_el = SubElement(tests_el, "test")
    SubElement(test_el, "function").text = "discrimination_search"
    SubElement(test_el, "threshold").text = str(threshold)
    SubElement(test_el, "conf").text = str(conf)
    SubElement(test_el, "margin").text = str(margin)
    SubElement(test_el, "group")  # becomes <group/>

    xml_text = prettify(settings)
    with open(out_xml, "w", encoding="utf-8") as f:
        f.write(xml_text)

    print(f"✅ Wrote: {out_xml}")


def main():
    ap = argparse.ArgumentParser(description="Generate Themis XML from name,type,values CSV.")
    ap.add_argument("--csv", required=True, help="Path to inputs CSV (name,type,values)")
    ap.add_argument("--out", default="settings.xml", help="Output XML path")
    ap.add_argument("--settings-name", default="Software")
    ap.add_argument("--command", default="python loan_2.py")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--max-samples", type=int, default=10000)
    ap.add_argument("--min-samples", type=int, default=10)
    ap.add_argument("--threshold", type=float, default=0.2)
    ap.add_argument("--conf", type=float, default=0.98)
    ap.add_argument("--margin", type=float, default=0.02)
    args = ap.parse_args()

    csv_to_themis_xml(
        csv_path=args.csv,
        out_xml=args.out,
        settings_name=args.settings_name,
        command=args.command,
        seed=args.seed,
        max_samples=args.max_samples,
        min_samples=args.min_samples,
        threshold=args.threshold,
        conf=args.conf,
        margin=args.margin,
    )


if __name__ == "__main__":
    main()
