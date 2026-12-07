"""Check installed toner cartridges against a compatibility list,
from two CSVs.

Usage: python3 main.py sample-printers.csv sample-cartridges.csv
sample-printers.csv holds: printer, model, installed_cartridge.
sample-cartridges.csv holds: cartridge, compatible_models (models
separated by ";"), type. Cartridge and model names are matched
case-insensitively. An installed cartridge is COMPATIBLE when the
printer model is in its compatible list, INCOMPATIBLE when the
cartridge is known but the model is not listed, and UNKNOWN CARTRIDGE
when the cartridge is not in the list at all. Incompatible and
unknown cartridges come first, then compatible printers.
"""
import argparse
import csv


def load_cartridges(path):
    cartridges = {}
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            models = {m.strip().lower()
                      for m in row["compatible_models"].split(";")
                      if m.strip()}
            cartridges[row["cartridge"].strip().lower()] = {
                "name": row["cartridge"].strip(),
                "models": models,
                "type": row["type"].strip(),
            }
    return cartridges


def load_printers(path):
    printers = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            printers.append({
                "printer": row["printer"].strip(),
                "model": row["model"].strip(),
                "cartridge": row["installed_cartridge"].strip(),
            })
    return printers


def check(printer, cartridges):
    entry = cartridges.get(printer["cartridge"].lower())
    if entry is None:
        return ("UNKNOWN CARTRIDGE",
                f"cartridge {printer['cartridge']} is not in the "
                "compatibility list")
    if printer["model"].lower() in entry["models"]:
        return ("COMPATIBLE",
                f"{entry['name']} ({entry['type']}) fits "
                f"{printer['model']}")
    return ("INCOMPATIBLE",
            f"{entry['name']} does not list {printer['model']} as "
            "compatible")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("printers", help="printers CSV file")
    parser.add_argument("cartridges", help="cartridges CSV file")
    args = parser.parse_args(argv)
    cartridges = load_cartridges(args.cartridges)
    printers = load_printers(args.printers)
    results = [(p, *check(p, cartridges)) for p in printers]
    order = {"INCOMPATIBLE": 0, "UNKNOWN CARTRIDGE": 1, "COMPATIBLE": 2}
    results.sort(key=lambda r: (order[r[1]], r[0]["printer"]))
    print(f"Cartridge compatibility check: {len(results)} printers, "
          f"{len(cartridges)} cartridges listed")
    for printer, label, detail in results:
        print(f"{printer['printer']} ({printer['model']}) "
              f"{printer['cartridge']}: {label} - {detail}")
    counts = {v: sum(1 for _, label, _ in results if label == v)
              for v in order}
    print(f"{counts['INCOMPATIBLE']} incompatible, "
          f"{counts['UNKNOWN CARTRIDGE']} unknown cartridge(s), "
          f"{counts['COMPATIBLE']} compatible.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
