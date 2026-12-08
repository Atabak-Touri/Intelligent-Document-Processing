import sys
from pathlib import Path

# Allow importing from src/ without installing the package yet
PROJECT_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from document_processing.pdf_extractor import extract_pdf


def main() -> None:
    input_pdf = PROJECT_ROOT / "data" / "input" / "Invoice_INV-2026-001.pdf"
    output_dir = PROJECT_ROOT / "data" / "output"
    output_dir.mkdir(parents=True, exist_ok=True)

    # 1. Call the extraction function
    extraction = extract_pdf(str(input_pdf))

    # 2. Print filename, metadata, and page count
    print(f"Filename: {input_pdf.name}")
    print("Metadata:")
    for key, value in extraction["metadata"].items():
        print(f"  {key}: {value}")
    print(f"Page count: {extraction['page_count']}\n")

    # 3. Print each page and build output text
    output_lines = ["Metadata:"]
    output_lines.extend(
        f"{key}: {value}" for key, value in extraction["metadata"].items()
    )
    output_lines.append(f"Page count: {extraction['page_count']}")
    output_lines.append("")

    for page in extraction["pages"]:
        page_num = page["page_number"]
        text = page["text"]
        header = f"--- Page {page_num} ---"
        print(header)
        print(text)

        output_lines.append(header)
        output_lines.append(text)

    if extraction["pages_without_text"]:
        print(f"Pages without extractable text: {extraction['pages_without_text']}")

    # 4. Save extracted content to data/output/<filename>.txt
    output_txt = output_dir / f"{input_pdf.stem}.txt"
    output_txt.write_text("\n".join(output_lines), encoding="utf-8")
    print(f"\nSaved extracted text to: {output_txt}")


if __name__ == "__main__":
    main()