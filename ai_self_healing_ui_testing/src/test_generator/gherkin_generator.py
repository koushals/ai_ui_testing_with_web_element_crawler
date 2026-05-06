from typing import List, Dict


def generate_gherkin(elements: List[Dict]) -> str:
    lines = [
        "Feature: AI-generated UI test scenarios",
        "",
        "  Scenario: Verify discovered interactive elements are available",
        "    Given the user opens the target web application"
    ]

    for element in elements[:10]:
        label = element.get("text") or element.get("aria_label") or element.get("placeholder") or element.get("id") or element["element_id"]
        element_type = element.get("element_type", "element")
        lines.append(f'    Then the {element_type} "{label}" should be visible')

    lines.append("")
    lines.append("  Scenario: Execute primary user interaction flow")
    lines.append("    Given the user opens the target web application")
    lines.append("    When the user interacts with AI-identified elements")
    lines.append("    Then the application should respond without automation locator failures")

    return "\n".join(lines)
