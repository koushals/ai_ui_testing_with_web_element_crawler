import json
from typing import List, Dict


def save_repository(elements: List[Dict], path: str) -> None:
    repository = []
    for element in elements:
        best_locator = element["locators"][0] if element.get("locators") else None
        repository.append({
            "element_id": element["element_id"],
            "element_type": element["element_type"],
            "tag": element["tag"],
            "text": element["text"],
            "id": element["id"],
            "name": element["name"],
            "class": element["class"],
            "placeholder": element["placeholder"],
            "aria_label": element["aria_label"],
            "role": element["role"],
            "best_locator": best_locator,
            "all_locators": element["locators"]
        })

    with open(path, "w", encoding="utf-8") as f:
        json.dump(repository, f, indent=2)
