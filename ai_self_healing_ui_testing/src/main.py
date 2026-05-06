import argparse
import json
from pathlib import Path

from dom_extractor.dom_parser import extract_dom_elements
from ai_engine.element_classifier import classify_element
from locator_engine.locator_generator import generate_locators
from locator_engine.locator_ranker import rank_locators
from locator_engine.locator_repository import save_repository
from test_generator.gherkin_generator import generate_gherkin


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", required=True, help="Target web application URL")
    args = parser.parse_args()

    Path("data").mkdir(exist_ok=True)
    Path("reports").mkdir(exist_ok=True)

    print(f"Extracting DOM from: {args.url}")
    elements = extract_dom_elements(args.url)

    enriched = []
    for element in elements:
        element_type = classify_element(element)
        locators = generate_locators(element)
        ranked_locators = rank_locators(element, locators)

        enriched.append({
            **element,
            "element_type": element_type,
            "locators": ranked_locators
        })

    with open("data/dom_snapshot.json", "w", encoding="utf-8") as f:
        json.dump(enriched, f, indent=2)

    save_repository(enriched, "data/locator_repository.json")

    feature_text = generate_gherkin(enriched)
    with open("reports/generated_test_cases.feature", "w", encoding="utf-8") as f:
        f.write(feature_text)

    print("Done.")
    print("DOM snapshot: data/dom_snapshot.json")
    print("Locator repository: data/locator_repository.json")
    print("Generated test cases: reports/generated_test_cases.feature")


if __name__ == "__main__":
    main()
