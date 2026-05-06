from typing import Dict, List


def _score_locator(element: Dict, locator: Dict) -> float:
    strategy = locator["strategy"]
    value = locator["value"]
    score = 0.0

    # Stability weight
    if strategy == "id":
        score += 0.40
    elif strategy == "name":
        score += 0.30
    elif strategy == "css":
        score += 0.22
    elif strategy == "xpath":
        score += 0.15

    # Semantic/context weight
    if element.get("aria_label") and element["aria_label"] in value:
        score += 0.25
    if element.get("placeholder") and element["placeholder"] in value:
        score += 0.20
    if element.get("text") and element["text"] in value:
        score += 0.20

    # Readability / fragility penalty
    if len(value) < 80:
        score += 0.10
    if "/html" in value or value.count("/") > 8:
        score -= 0.20
    if "nth-child" in value:
        score -= 0.15

    return round(max(score, 0.0), 3)


def rank_locators(element: Dict, locators: List[Dict]) -> List[Dict]:
    ranked = []
    for locator in locators:
        ranked.append({
            **locator,
            "confidence_score": _score_locator(element, locator)
        })
    return sorted(ranked, key=lambda x: x["confidence_score"], reverse=True)
