from presidio_analyzer import AnalyzerEngine
analyzer = AnalyzerEngine()

text = """
Herr Max Mustermann
E-Mail: max.mustermann@beispiel.de
Telefon: +49 151 12345678
Adresse: Musterstraße 12, Cham
"""

results = analyzer.analyze(text=text, language='en')
for result in results:
        detected_text = text[result.start:result.end]
        print(f"Entity: {result.entity_type}")
        print(f"Detected text: {detected_text}")
        print(f"Start: {result.start}")
        print(f"End: {result.end}")
        print(f"Score: {result.score}")
        print("-" * 40)
#the recognizer can't detect the invoice number and the company name, so we need to add a custom recognizer for those entities.