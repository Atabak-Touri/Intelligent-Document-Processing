from presidio_analyzer import AnalyzerEngine
from .detection_models import (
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

    return resolve_detection_overlaps(detection_results)


def resolve_detection_overlaps(
    detections: list[DetectionResult],
) -> list[DetectionResult]:

    filtered_detections = []

    emails = [
        item for item in detections
        if item.entity_type == "EMAIL_ADDRESS"
    ]

    specific_entities = [
        item for item in detections
        if item.entity_type in {"PROJECT_CODE", "EMAIL_ADDRESS"}
    ]

    for detection in detections:

        # Rule 1: Suppress URL fragments inside email addresses.
        if detection.entity_type == "URL":
            is_inside_email = any(
                email.start <= detection.start
                and detection.end <= email.end
                for email in emails
            )

            if is_inside_email:
                continue

        # Rule 2: Suppress generic ORGANIZATION detections
        # when a more specific entity has exactly the same span.
        if detection.entity_type == "ORGANIZATION":
            has_specific_match = any(
                item.start == detection.start
                and item.end == detection.end
                for item in specific_entities
            )

            if has_specific_match:
                continue

        filtered_detections.append(detection)

    return filtered_detections
