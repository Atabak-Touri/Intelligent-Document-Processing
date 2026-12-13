from presidio_analyzer import Pattern, PatternRecognizer


def create_invoice_recognizers():

    english_recognizer = PatternRecognizer( #what type of info the pattern identifies, in this case invoice number
        supported_entity="INVOICE_NUMBER",
        patterns=[
            Pattern(
                name="invoice_number",
                regex=r"\bINV-\d{4}-\d{3}\b",
                score=0.85,
            )
        ],
        supported_language="en",
        context=["invoice", "invoice number"],
    )

    german_recognizer = PatternRecognizer(
        supported_entity="INVOICE_NUMBER",
        patterns=[
            Pattern(
                name="invoice_number",
                regex=r"\bINV-\d{4}-\d{3}\b",
                score=0.85,
            )
        ],
        supported_language="de",
        context=["rechnung", "rechnungsnummer"],
    )

    return [english_recognizer, german_recognizer]