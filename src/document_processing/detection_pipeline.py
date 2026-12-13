from presidio_analyzer import AnalyzerEngine
from detection_models import(
    DataCategory,
    DetectionResult,
)
#defining a mapping between the entity types and their corresponding data categories. This mapping will be used to categorize the detected entities based on their type.
ENTITY_CATEGORY_MAP = {
    "PROJECT_CODE": DataCategory.BUSINESS_CONFIDENTIAL,
    "INVOICE_NUMBER": DataCategory.BUSINESS_CONFIDENTIAL,
    "PERSON": DataCategory.PERSONAL_DATA,
    "EMAIL_ADDRESS": DataCategory.PERSONAL_DATA,
    "PHONE_NUMBER": DataCategory.PERSONAL_DATA,
}
#which entities come from my custom recognizers, so that I can filter the results and only keep the ones that are relevant to my use case.
CUSTOM_ENTITIES = {
    "PROJECT_CODE",
    "INVOICE_NUMBER"
}

def detect_sensitive_information(
    analyzer: AnalyzerEngine,
    text: str,
    language: str,
) -> list[DetectionResult]:

    presidio_results = analyzer.analyze(
        text=text,
        language=language,
    )

    detection_results = []

    for result in presidio_results:

        value = text[result.start:result.end]

        category = ENTITY_CATEGORY_MAP.get(
            result.entity_type,
            DataCategory.REVIEW_REQUIRED,
        )

        if result.entity_type in CUSTOM_ENTITIES:
            source = "custom_recognizer"
        else:
            source = "presidio_builtin"

        detection = DetectionResult(
            entity_type=result.entity_type,
            category=category,
            value=value,
            start=result.start,
            end=result.end,
            score=result.score,
            source=source,
            language=language,
        )

        detection_results.append(detection)

    return detection_results

