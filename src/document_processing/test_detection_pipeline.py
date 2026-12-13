from presidio_config import create_analyzer
from detection_pipeline import detect_sensitive_information


analyzer = create_analyzer()

test_cases = [
    {
        "language": "en",
        "text": (
            "John Smith is working on PROJECT-ORION-27. "
            "Invoice number: INV-2026-001. "
            "Contact: john.smith@example.com."
        ),
    },
    {
        "language": "de",
        "text": (
            "Max Mustermann arbeitet am Projekt PROJECT-ALPHA-03. "
            "Rechnungsnummer: INV-2026-002. "
            "Kontakt: max@example.de."
        ),
    },
]


for case in test_cases:

    results = detect_sensitive_information(
        analyzer=analyzer,
        text=case["text"],
        language=case["language"],
    )

    print(f"\nLanguage: {case['language']}")

    for result in results:
        print(result.model_dump())