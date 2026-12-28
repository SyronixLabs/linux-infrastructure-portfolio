"""Offline illustratie van LAB-03 met één synthetisch meldingspaar."""

import json
from pathlib import Path

ERASE_LINE = "\x1b[2K"
FIXTURE = Path(__file__).with_name("meldingen.txt")


def parse_event(line, *, clean):
    """Accepteer alleen het afgesproken, vereenvoudigde regelformaat."""
    if clean:
        line = line.removeprefix(ERASE_LINE)
    event = json.loads(line)
    if not isinstance(event, dict):
        raise ValueError("JSON-object verwacht")
    if event.get("status") not in ("firing", "resolved"):
        raise ValueError("Onbekende of ontbrekende status")
    key = event.get("fingerprint")
    if not isinstance(key, str) or not key or key.strip() != key:
        raise ValueError("Ongeldige fingerprint")
    return event


def verify_pair(lines, *, clean=True):
    """Eén storing, gevolgd door één herstel met dezelfde identificatie."""
    if len(lines) != 2:
        raise ValueError("Precies twee meldingen verwacht")
    first, last = (parse_event(line, clean=clean) for line in lines)
    if (first["status"], last["status"]) != ("firing", "resolved"):
        raise ValueError("Verwacht eerst firing en daarna resolved")
    if first["fingerprint"] != last["fingerprint"]:
        raise ValueError("Herstel hoort bij een andere melding")
    return first["fingerprint"]


def main():
    # Bewaar de tekst leesbaar in Git. Voeg het echte stuurteken alleen in geheugen toe.
    lines = [ERASE_LINE + line for line in FIXTURE.read_text(encoding="utf-8").splitlines()]
    try:
        verify_pair(lines, clean=False)
    except json.JSONDecodeError as error:
        print(f"Voor correctie  | JSON geweigerd op positie {error.pos}")
    else:
        raise SystemExit("De verwachte leesfout bleef uit")
    key = verify_pair(lines)
    print(f"Na correctie    | firing -> resolved | {key}")


if __name__ == "__main__":
    main()
