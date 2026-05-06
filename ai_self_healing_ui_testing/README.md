# AI Self-Healing UI Testing MVP

This is a minimum working prototype for:

**AI-Driven Web Element Discovery and Self-Healing Test Case Generation for Automated UI Testing**

## Features
- Extract DOM elements from a webpage
- Classify interactive elements
- Generate multiple locators
- Rank locators by stability score
- Store element metadata
- Self-heal failed locators by comparing old metadata with new DOM
- Generate simple Gherkin test scenarios

## Install

```bash
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows

pip install -r requirements.txt
playwright install
```

## Run

```bash
python src/main.py --url "https://example.com"
```

## Output
- `data/dom_snapshot.json`
- `data/locator_repository.json`
- `reports/generated_test_cases.feature`
