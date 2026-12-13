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

text = "Sehr geehrte Damen und Herren, vielen Dank für Ihren Auftrag vom 4. Dezember 2026. Im Anhang finden Sie die Abrechnung für die erbrachten Beratungsleistungen unter der Rechnungsnummer: INV-2026-001 über einen Gesamtbetrag von 1.480,00 EUR inklusive Mehrwertsteuer. Bitte überweisen Sie den offenen Betrag bis zum 28. Dezember 2026 auf das unten angegebene Geschäftskonto und geben Sie bei der Zahlung unbedingt die vollständige Kennung im Verwendungszweck an."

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