import pypdf
import sys
import os

def convert_pdf_to_markdown(pdf_path, output_md_path):
    if not os.path.exists(pdf_path):
        print(f"Error: The file '{pdf_path}' was not found.")
        return

    print(f"Converting '{pdf_path}' to Markdown...")

    try:
        reader = pypdf.PdfReader(pdf_path)
        pages_md = []
        for index, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""
            pages_md.append(f"## Page {index}\n\n{text.strip()}")

        with open(output_md_path, "w", encoding="utf-8") as f:
            f.write("\n\n---\n\n".join(pages_md))

        print(f"Success! Markdown saved to '{output_md_path}'")

    except Exception as e:
        print(f"An error occurred during conversion: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python dcmm.py <input.pdf> [output.md]")
        sys.exit(1)

    input_pdf = sys.argv[1]
    output_md = sys.argv[2] if len(sys.argv) >= 3 else os.path.splitext(input_pdf)[0] + ".md"
    convert_pdf_to_markdown(input_pdf, output_md)