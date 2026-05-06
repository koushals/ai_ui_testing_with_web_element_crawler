from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
from typing import List, Dict


INTERACTIVE_TAGS = {"a", "button", "input", "select", "textarea", "option"}


def _css_path(tag) -> str:
    path = []
    current = tag
    while current and current.name != "[document]":
        selector = current.name
        if current.get("id"):
            selector += f"#{current.get('id')}"
            path.insert(0, selector)
            break
        classes = current.get("class", [])
        if classes:
            selector += "." + ".".join(classes[:2])
        path.insert(0, selector)
        current = current.parent
    return " > ".join(path)


def _xpath(tag) -> str:
    path = []
    current = tag
    while current and current.name != "[document]":
        siblings = [sib for sib in current.parent.find_all(current.name, recursive=False)] if current.parent else []
        index = siblings.index(current) + 1 if current in siblings else 1
        path.insert(0, f"{current.name}[{index}]")
        current = current.parent
    return "/" + "/".join(path)


def extract_dom_elements(url: str) -> List[Dict]:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url, wait_until="domcontentloaded", timeout=60000)
        html = page.content()
        browser.close()

    soup = BeautifulSoup(html, "lxml")
    results = []

    candidates = soup.find_all(True)
    for idx, tag in enumerate(candidates):
        role = tag.get("role", "")
        onclick = tag.get("onclick")
        is_interactive = (
            tag.name in INTERACTIVE_TAGS
            or role in {"button", "link", "checkbox", "radio", "textbox", "combobox"}
            or onclick is not None
        )

        if not is_interactive:
            continue

        text = tag.get_text(" ", strip=True)
        attrs = dict(tag.attrs)

        results.append({
            "element_id": f"el_{idx}",
            "tag": tag.name,
            "text": text[:120],
            "id": tag.get("id", ""),
            "name": tag.get("name", ""),
            "class": " ".join(tag.get("class", [])) if isinstance(tag.get("class"), list) else tag.get("class", ""),
            "type": tag.get("type", ""),
            "placeholder": tag.get("placeholder", ""),
            "aria_label": tag.get("aria-label", ""),
            "role": role,
            "href": tag.get("href", ""),
            "css_path": _css_path(tag),
            "xpath": _xpath(tag),
            "attributes": attrs
        })

    return results
