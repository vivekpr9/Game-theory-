"""Split a PDF into smaller PDFs of N pages each.

Usage: python3 split_pdf.py [input.pdf] [output_dir] [pages_per_file]
Defaults: my_handwritten_notes.pdf, split_notes, 5
"""
import sys
from pathlib import Path

from pypdf import PdfReader, PdfWriter


def split_pdf(src: Path, out_dir: Path, chunk: int = 5) -> list[Path]:
    reader = PdfReader(src)
    total = len(reader.pages)
    out_dir.mkdir(parents=True, exist_ok=True)
    width = len(str(total))
    outputs = []
    for start in range(0, total, chunk):
        end = min(start + chunk, total)
        writer = PdfWriter()
        for i in range(start, end):
            writer.add_page(reader.pages[i])
        out = out_dir / f"{src.stem}_p{start + 1:0{width}d}-{end:0{width}d}.pdf"
        with open(out, "wb") as f:
            writer.write(f)
        outputs.append(out)
    return outputs


if __name__ == "__main__":
    src = Path(sys.argv[1] if len(sys.argv) > 1 else "my_handwritten_notes.pdf")
    out_dir = Path(sys.argv[2] if len(sys.argv) > 2 else "split_notes")
    chunk = int(sys.argv[3]) if len(sys.argv) > 3 else 5
    if not src.exists():
        sys.exit(f"Not found: {src}")
    files = split_pdf(src, out_dir, chunk)
    print(f"Wrote {len(files)} files to {out_dir}/")
    for p in files:
        print(" ", p.name)
