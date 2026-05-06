from difflib import SequenceMatcher
from typing import Dict, List, Optional
from locator_engine.locator_generator import generate_locators
from locator_engine.locator_ranker import rank_locators


def _similarity(a: str, b: str) -> float:
    return SequenceMatcher(None, a or "", b or "").ratio()


def element_similarity(old: Dict, new: Dict) -> float:
    score = 0.0

    if old.get("tag") == new.get("tag"):
        score += 0.20
    if old.get("element_type") == new.get("element_type"):
        score += 0.20

    score += 0.20 * _similarity(old.get("text", ""), new.get("text", ""))
    score += 0.15 * _similarity(old.get("aria_label", ""), new.get("aria_label", ""))
    score += 0.15 * _similarity(old.get("placeholder", ""), new.get("placeholder", ""))
    score += 0.10 * _similarity(old.get("class", ""), new.get("class", ""))

    return round(score, 3)


def heal_locator(failed_element: Dict, current_dom_elements: List[Dict]) -> Optional[Dict]:
    candidates = []
    for new_element in current_dom_elements:
        sim = element_similarity(failed_element, new_element)
        if sim >= 0.45:
            locators = rank_locators(new_element, generate_locators(new_element))
            candidates.append({
                "matched_element": new_element,
                "similarity_score": sim,
                "healed_locator": locators[0] if locators else None
            })

    if not candidates:
        return None

    candidates.sort(key=lambda x: x["similarity_score"], reverse=True)
    return candidates[0]
