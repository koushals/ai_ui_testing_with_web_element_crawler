from typing import Dict, List


def _escape(value: str) -> str:
    return value.replace('"', '\\"').strip()


def generate_locators(element: Dict) -> List[Dict]:
    locators = []

    if element.get("id"):
        locators.append({"strategy": "id", "value": element["id"]})

    if element.get("name"):
        locators.append({"strategy": "name", "value": element["name"]})

    if element.get("aria_label"):
        locators.append({"strategy": "css", "value": f'[aria-label="{_escape(element["aria_label"])}"]'})

    if element.get("placeholder"):
        locators.append({"strategy": "css", "value": f'[placeholder="{_escape(element["placeholder"])}"]'})

    if element.get("text") and element.get("tag") in {"button", "a"}:
        text = _escape(element["text"])
        locators.append({"strategy": "xpath", "value": f'//{element["tag"]}[normalize-space()="{text}"]'})

    if element.get("css_path"):
        locators.append({"strategy": "css", "value": element["css_path"]})

    if element.get("xpath"):
        locators.append({"strategy": "xpath", "value": element["xpath"]})

    return locators
