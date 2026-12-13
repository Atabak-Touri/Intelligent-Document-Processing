# from presidio_config import create_analyzer

# analyzer = create_analyzer()

# en_text = "My name is John Doe."
# de_text = "Mein Name ist Max Mustermann."

# english_results = analyzer.analyze(text=en_text, language='en')
# german_results = analyzer.analyze(text=de_text, language='de')

# print("English Results:", english_results)
# print("German Results:", german_results)

from presidio_config import create_analyzer

analyzer = create_analyzer()

text = "Rechnungsnummer: INV-2026-001"

results = analyzer.analyze(
    text=text,
    language="de",
)

for result in results:
    print(
        result.entity_type,
        text[result.start:result.end],
        result.score,
    )