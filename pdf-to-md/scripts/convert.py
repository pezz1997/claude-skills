"""
PDF -> Markdown converter using Docling (IBM).
High fidelity for tables (TableFormer), images, formulas, headings.

Usage:
    python convert.py <input.pdf> [--out <output_dir>] [--no-ocr] [--images-mode embed|reference]

Output structure (default: alongside the PDF):
    <basename>.md
    <basename>_artifacts/
        image_000001.png
        image_000002.png
        ...
"""

import argparse
import sys
import time
from pathlib import Path

from docling.backend.pypdfium2_backend import PyPdfiumDocumentBackend
from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import PdfPipelineOptions
from docling.document_converter import DocumentConverter, PdfFormatOption
from docling_core.types.doc import ImageRefMode


def build_converter(
    do_ocr: bool,
    generate_picture_images: bool,
    images_scale: float,
    backend: str = "pypdfium2",
) -> DocumentConverter:
    pipeline_options = PdfPipelineOptions()
    pipeline_options.do_ocr = do_ocr                       # OCR for scanned PDFs
    pipeline_options.do_table_structure = True             # TableFormer ML model
    pipeline_options.table_structure_options.do_cell_matching = True
    pipeline_options.generate_picture_images = generate_picture_images
    pipeline_options.images_scale = images_scale           # 1.0 default, raise for higher-res images

    fmt_option = PdfFormatOption(pipeline_options=pipeline_options)
    # pypdfium2 backend is more memory-stable than docling-parse on heavy pages.
    # docling-parse is more accurate on tables but can hit std::bad_alloc on rich layouts.
    if backend == "pypdfium2":
        fmt_option.backend = PyPdfiumDocumentBackend

    return DocumentConverter(format_options={InputFormat.PDF: fmt_option})


def convert(
    input_pdf: Path,
    out_dir: Path | None,
    do_ocr: bool,
    images_mode: str,
    images_scale: float,
    backend: str,
) -> Path:
    if not input_pdf.exists():
        raise FileNotFoundError(f"PDF not found: {input_pdf}")

    out_dir = out_dir or input_pdf.parent
    out_dir.mkdir(parents=True, exist_ok=True)

    md_path = out_dir / f"{input_pdf.stem}.md"

    print(f"[docling] Converting: {input_pdf}")
    print(f"[docling] OCR: {do_ocr} | images mode: {images_mode} | scale: {images_scale}x | backend: {backend}")
    t0 = time.time()

    converter = build_converter(
        do_ocr=do_ocr,
        generate_picture_images=(images_mode != "skip"),
        images_scale=images_scale,
        backend=backend,
    )

    result = converter.convert(str(input_pdf))
    doc = result.document

    ref_mode = {
        "embed": ImageRefMode.EMBEDDED,         # base64 in the .md (single self-contained file)
        "reference": ImageRefMode.REFERENCED,   # PNG files + relative links
        "skip": ImageRefMode.PLACEHOLDER,       # no images written
    }[images_mode]

    doc.save_as_markdown(md_path, image_mode=ref_mode)

    dt = time.time() - t0
    print(f"[docling] Done in {dt:.1f}s -> {md_path}")
    return md_path


def main() -> int:
    parser = argparse.ArgumentParser(description="PDF -> Markdown with Docling")
    parser.add_argument("input_pdf", type=Path, help="Path to the PDF file")
    parser.add_argument("--out", type=Path, default=None, help="Output directory (default: same as PDF)")
    parser.add_argument("--no-ocr", action="store_true", help="Disable OCR (faster, fine for text-based PDFs)")
    parser.add_argument(
        "--images-mode",
        choices=["embed", "reference", "skip"],
        default="reference",
        help="How to handle images: reference (PNG files, default), embed (base64 inline), skip (no images)",
    )
    parser.add_argument(
        "--images-scale",
        type=float,
        default=1.0,
        help="Image render scale (1.0 default, 2.0 = higher-res but ~4x memory). Lower if you hit std::bad_alloc.",
    )
    parser.add_argument(
        "--backend",
        choices=["pypdfium2", "docling-parse"],
        default="pypdfium2",
        help="PDF backend: pypdfium2 (memory-stable, default) or docling-parse (more accurate but can OOM on heavy pages)",
    )
    args = parser.parse_args()

    try:
        convert(
            input_pdf=args.input_pdf,
            out_dir=args.out,
            do_ocr=not args.no_ocr,
            images_mode=args.images_mode,
            images_scale=args.images_scale,
            backend=args.backend,
        )
        return 0
    except Exception as exc:
        print(f"[docling] ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
