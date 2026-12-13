from presidio_analyzer import Pattern, PatternRecognizer


def create_project_code_recognizers() -> list[PatternRecognizer]:

    project_pattern = Pattern(
        name="project_code",
        regex=r"\bPROJECT-[A-Z]+-\d{2}\b",
        score=0.85,
    )

    english_recognizer = PatternRecognizer(
        supported_entity="PROJECT_CODE",
        patterns=[project_pattern],
        supported_language="en",
        context=["project", "project code", "internal project"],
    )

    german_recognizer = PatternRecognizer(
        supported_entity="PROJECT_CODE",
        patterns=[project_pattern],
        supported_language="de",
        context=["projekt", "projektcode", "internes projekt"],
    )

    return [english_recognizer, german_recognizer]