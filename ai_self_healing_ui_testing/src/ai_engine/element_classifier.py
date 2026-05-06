from typing import Dict


def classify_element(element: Dict) -> str:
    tag = element.get("tag", "").lower()
    role = element.get("role", "").lower()
    input_type = element.get("type", "").lower()
    text = (element.get("text") or "").lower()

    if tag == "button" or role == "button" or input_type in {"button", "submit"}:
        return "button"
    if tag == "input":
        if input_type in {"checkbox"}:
            return "checkbox"
        if input_type in {"radio"}:
            return "radio"
        return "input_field"
    if tag == "textarea":
        return "text_area"
    if tag == "select":
        return "dropdown"
    if tag == "a" or role == "link":
        return "link"
    if "login" in text or "submit" in text:
        return "action_element"
    return "interactive_element"
