# Merge PDFs

A simple Python utility to merge multiple PDF files into a single PDF.

## Features

- **Merge multiple PDFs**: Combine PDFs in a specific order or from a folder in filename order
- **Flexible input**: Specify individual PDF files or an entire directory
- **Easy to use**: Simple command-line interface

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/merge_pdfs.git
cd merge_pdfs
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Merge specific PDF files in order:
```bash
python merge_pdfs.py file1.pdf file2.pdf file3.pdf -o merged.pdf
```

### Merge all PDFs from a folder (sorted by filename):
```bash
python merge_pdfs.py --input-dir ./pdfs -o merged.pdf
```

### Command-line options:
- `inputs`: Input PDF files to merge (in the specified order)
- `--input-dir`: Path to a folder containing PDFs to merge (uses filename order)
- `-o, --output`: (Required) Path to the output merged PDF file

## Requirements

- Python 3.7+
- pypdf >= 5.0.0

## Examples

**Example 1**: Merge PDFs in a specific order
```bash
python merge_pdfs.py report1.pdf report2.pdf report3.pdf -o final_report.pdf
```

**Example 2**: Merge all PDFs from a directory
```bash
python merge_pdfs.py --input-dir ./documents -o combined.pdf
```

## Error Handling

The tool validates all inputs and provides helpful error messages for:
- Missing files
- Non-PDF files
- Fewer than 2 PDFs to merge
- Invalid input parameters

## License

MIT License

## Contributing

Feel free to open issues and submit pull requests for any improvements.
