#!/usr/bin/env python3
"""Merge multiple PDF files into a single PDF file."""

from __future__ import annotations

import argparse
import os
import sys
from typing import Iterable

from pypdf import PdfWriter


def collect_pdfs_from_folder(folder_path: str) -> list[str]:
    """Collect top-level PDF files from a folder in sorted order."""
    normalized_dir = os.path.abspath(folder_path)

    if not os.path.exists(normalized_dir):
        raise FileNotFoundError(f"Input folder not found: {folder_path}")
    if not os.path.isdir(normalized_dir):
        raise ValueError(f"Input folder path is not a directory: {folder_path}")

    pdf_paths = [
        os.path.join(normalized_dir, name)
        for name in os.listdir(normalized_dir)
        if name.lower().endswith(".pdf") and os.path.isfile(os.path.join(normalized_dir, name))
    ]
    pdf_paths.sort(key=lambda p: os.path.basename(p).lower())

    if len(pdf_paths) < 2:
        raise ValueError(
            f"Folder must contain at least 2 PDF files: {normalized_dir}"
        )

    return pdf_paths


def validate_inputs(input_files: Iterable[str]) -> list[str]:
    """Validate input files and return normalized paths."""
    normalized: list[str] = []

    for path in input_files:
        normalized_path = os.path.abspath(path)
        if not os.path.exists(normalized_path):
            raise FileNotFoundError(f"Input file not found: {path}")
        if not os.path.isfile(normalized_path):
            raise ValueError(f"Input path is not a file: {path}")
        if not normalized_path.lower().endswith(".pdf"):
            raise ValueError(f"Input file is not a PDF: {path}")
        normalized.append(normalized_path)

    if len(normalized) < 2:
        raise ValueError("Provide at least 2 PDF files to merge.")

    return normalized


def merge_pdfs(input_files: list[str], output_file: str) -> None:
    """Merge PDFs in order into output_file."""
    writer = PdfWriter()
    for path in input_files:
        writer.append(path)
    with open(output_file, "wb") as f:
        writer.write(f)
    writer.close()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Merge multiple PDF files into one output PDF."
    )
    parser.add_argument(
        "inputs",
        nargs="*",
        help="Input PDF files in merge order.",
    )
    parser.add_argument(
        "--input-dir",
        help="Folder containing PDFs to merge in filename order.",
    )
    parser.add_argument(
        "-o",
        "--output",
        required=True,
        help="Output merged PDF file path.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    try:
        if args.input_dir:
            if args.inputs:
                raise ValueError(
                    "Use either input PDF files or --input-dir, not both."
                )
            input_files = collect_pdfs_from_folder(args.input_dir)
        else:
            input_files = validate_inputs(args.inputs)

        output_file = os.path.abspath(args.output)
        output_dir = os.path.dirname(output_file) or "."
        os.makedirs(output_dir, exist_ok=True)

        merge_pdfs(input_files, output_file)
        print(f"Merged {len(input_files)} PDFs into: {output_file}")
        return 0
    except Exception as exc:  # Keep CLI errors user-friendly.
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
