import sys
from pathlib import Path

project_root = Path(__file__).resolve().parents[2]
for import_root in (project_root / "src", project_root):
    if (import_root / "document_processing").is_dir():
        sys.path.insert(0, str(import_root))
        break

from document_processing.detection_models import DataCategory, DetectionResult
from document_processing.detection_pipeline import resolve_detection_overlaps


def create_detection(
    entity_type: str,
    category: DataCategory,
    value: str,
    start: int,
    end: int,
) -> DetectionResult:
    """Create a DetectionResult for testing."""
    return DetectionResult(
        entity_type=entity_type,
        category=category,
        value=value,
        start=start,
        end=end,
        score=0.9,
        source="test",
        language="en",
    )


def test_url_inside_email_is_removed():
    email = create_detection(
        entity_type="EMAIL_ADDRESS",
        category=DataCategory.PERSONAL_DATA,
        value="john.smith@example.com",
        start=10,
        end=32,
    )

    url = create_detection(
        entity_type="URL",
        category=DataCategory.REVIEW_REQUIRED,
        value="example.com",
        start=20,
        end=32,
    )

    result = resolve_detection_overlaps([email, url])

    assert len(result) == 1
    assert result[0].entity_type == "EMAIL_ADDRESS"


def test_duplicate_organization_is_removed():
    project_code = create_detection(
        entity_type="PROJECT_CODE",
        category=DataCategory.BUSINESS_CONFIDENTIAL,
        value="PROJECT-ORION-27",
        start=10,
        end=26,
    )

    organization = create_detection(
        entity_type="ORGANIZATION",
        category=DataCategory.REVIEW_REQUIRED,
        value="PROJECT-ORION-27",
        start=10,
        end=26,
    )

    result = resolve_detection_overlaps([project_code, organization])

    assert len(result) == 1
    assert result[0].entity_type == "PROJECT_CODE"


def test_independent_detections_are_preserved():
    person = create_detection(
        entity_type="PERSON",
        category=DataCategory.PERSONAL_DATA,
        value="John Smith",
        start=0,
        end=10,
    )

    invoice = create_detection(
        entity_type="INVOICE_NUMBER",
        category=DataCategory.BUSINESS_CONFIDENTIAL,
        value="INV-2026-001",
        start=20,
        end=32,
    )

    result = resolve_detection_overlaps([person, invoice])

    assert len(result) == 2
    assert {item.entity_type for item in result} == {
        "PERSON",
        "INVOICE_NUMBER",
    }
