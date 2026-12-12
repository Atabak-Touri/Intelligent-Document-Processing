import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import pymupdf

from document_processing import pdf_extractor


class PdfExtractorTests(unittest.TestCase):
    def test_extract_pdf_returns_metadata_and_page_text(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            pdf_path = Path(temporary_directory) / "invoice.pdf"
            with pymupdf.open() as document:
                for text in ("First page", "Second page"):
                    page = document.new_page()
                    page.insert_text((72, 72), text)
                document.save(str(pdf_path))

            result = pdf_extractor.extract_pdf(str(pdf_path))

        self.assertIsInstance(result["metadata"], dict)
        self.assertEqual(result["page_count"], 2)
        self.assertEqual(
            [page["page_number"] for page in result["pages"]],
            [1, 2],
        )
        self.assertEqual(
            [page["text"].strip() for page in result["pages"]],
            ["First page", "Second page"],
        )

    def test_extraction_error_propagates_and_document_closes(self) -> None:
        class FailingDocument:
            closed = False

            def __enter__(self):
                return self

            def __exit__(self, _exc_type, _exc_value, _traceback):
                del _exc_type, _exc_value, _traceback
                self.closed = True

            def __len__(self):
                return 1

            def __getitem__(self, _index):
                del _index
                raise RuntimeError("page extraction failed")

        document = FailingDocument()
        with patch.object(pymupdf, "open", return_value=document):
            with self.assertRaisesRegex(RuntimeError, "page extraction failed"):
                pdf_extractor.extract_pdf("unused.pdf")

        self.assertTrue(document.closed)

    def test_invalid_path_raises_instead_of_returning_empty_result(self) -> None:
        with self.assertRaises(pymupdf.FileNotFoundError):
            pdf_extractor.extract_pdf("does-not-exist.pdf")


if __name__ == "__main__":
    unittest.main()
