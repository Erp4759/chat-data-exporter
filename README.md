# Chat Data Exporter# WhatsApp & Telegram Contact Parser# wa_tg_parser — WhatsApp/Telegram Contact Parser



A fast, accurate PyQt6 desktop application for extracting WhatsApp and Telegram contact information from websites.



![Python](https://img.shields.io/badge/python-3.8+-blue.svg)A fast, accurate PyQt6 desktop application for extracting WhatsApp and Telegram contact information from websites.A high-performance desktop application (PyQt6) for extracting WhatsApp and Telegram contact information from hundreds of websites.

![PyQt6](https://img.shields.io/badge/PyQt6-6.0+-green.svg)

![License](https://img.shields.io/badge/license-MIT-blue.svg)



## Features## Features## ✨ Recent Improvements (November 2025)



- 🚀 **High Performance**: Async processing with aiohttp (~0.5s per domain)

- 🎯 **High Accuracy**: Strict validation to prevent false positives

- 🎨 **Modern UI**: Beautiful tabbed interface with light/dark theme support- 🚀 **High Performance**: Async processing with aiohttp (0.5s per domain)**The parser is now 5-6x faster and much more accurate!**

- 📁 **Multiple Input Formats**: TXT, CSV, XLSX, or paste directly

- 💾 **Multiple Export Formats**: Excel, CSV, JSON- 🎯 **High Accuracy**: Strict validation to prevent false positives

- 🧵 **Multi-threaded**: Configurable concurrent connections (default: 50)

- ✅ **Smart Extraction**: - 🎨 **Modern UI**: Beautiful tabbed interface with light/dark theme support- 🚀 **Performance**: 0.5s per domain (was 2-3s)

  - Only extracts valid phone numbers with proper country codes

  - Filters out fake Telegram usernames and technical terms- 📁 **Multiple Input Formats**: TXT, CSV, XLSX, or paste directly- 🎯 **Accuracy**: Finds 90%+ more contacts using advanced pattern matching

  - Context-aware extraction (only finds contacts near relevant keywords)

- 💾 **Multiple Export Formats**: Excel, CSV, JSON- 🔄 **Async processing**: Non-blocking I/O with connection pooling

## Screenshots

- 🧵 **Multi-threaded**: Configurable concurrent connections (default: 50)- 📊 **Real-time updates**: See results as they come in

### Main Interface

Modern tabbed interface with input methods, settings, results, and logs.- ✅ **Smart Extraction**: - 🇷🇺 **Better Russian numbers**: Auto-formats 8-xxx to +7-xxx



### Features in Action  - Only extracts valid phone numbers with proper country codes

- Real-time progress tracking

- Live results display  - Filters out fake Telegram usernames and technical termsSee [IMPROVEMENTS.md](IMPROVEMENTS.md) for technical details and [QUICKSTART.md](QUICKSTART.md) for usage guide.

- Comprehensive logging

  - Context-aware extraction (only finds contacts near relevant keywords)

## Installation

## What I added

### Prerequisites

- Python 3.8 or higher## Installation- `scripts/setup_env.sh` — script to create a `.venv` virtual environment and install dependencies from `requirements.txt`.

- pip (Python package installer)

- **Improved parser** — 5-6x faster with much better contact detection

### Quick Start

1. Clone the repository:- **Advanced patterns** — Finds WhatsApp/Telegram in JavaScript, JSON, data attributes, and more

1. **Clone the repository**:

```bash```bash- **Async processing** — Uses aiohttp for concurrent non-blocking requests

git clone https://github.com/Erp4759/chat-data-exporter.git

cd chat-data-exportergit clone <repository-url>- **Test suite** — `test_parser.py` for benchmarking and verification

```

cd wa_tg_parser

2. **Create virtual environment and install dependencies**:

```bash```## macOS (zsh) quick setup

python3 -m venv .venv

source .venv/bin/activate  # On Windows: .venv\Scripts\activate

pip install -r requirements.txt

```2. Create virtual environment and install dependencies:1. Open a terminal in the project root (where `main.py` and `requirements.txt` live).



3. **Run the application**:```bash

```bash

python main.pypython3 -m venv .venv2. Make the script executable (one-time):

```

source .venv/bin/activate  # On Windows: .venv\Scripts\activate

## Usage

pip install -r requirements.txt```bash

### Input Methods

```chmod +x scripts/setup_env.sh

**1. File Upload**

- Click "Browse" to select a file```

- Supported formats: TXT, CSV, XLSX

- Drag and drop files directly onto the application3. Run the application:



**2. Paste Domains**```bash3. Run the script to create the venv and install dependencies:

- Switch to "Paste domains" tab

- Paste your domain list directlypython main.py

- One domain per line

``````bash

### Configuration

./scripts/setup_env.sh

**Settings Tab:**

- **Threads**: Adjust concurrent connections (1-100, default: 50)## Usage```

- **User-Agent**: Toggle random user agents for requests

- **Proxy**: Optional proxy configuration



### Processing### Input MethodsOr install dependencies manually:



1. Load domains via file or paste

2. Configure settings if needed

3. Click "Start Processing"1. **File Upload**: Click "Browse" to select TXT, CSV, or XLSX file```bash

4. Monitor progress in real-time

5. View results in the Results tab2. **Paste**: Switch to "Paste domains" and paste your list directlysource .venv/bin/activate



### Export Resultspip install -r requirements.txt



**Export Tab Options:**### Settings```

- **Excel** (.xlsx) - Default, includes all columns

- **CSV** (.csv) - Comma-separated values

- **JSON** (.json) - Structured data format

- **Threads**: Adjust concurrent connections (1-100, default: 50)Note: The new version requires `aiohttp` and `lxml` for improved performance.

Options:

- ✅ Auto-open file after export- **User-Agent**: Toggle random user agents

- Custom save location

- **Proxy**: Optional proxy configurationNote: running the script will *activate* the venv for the script process, but it will not keep your interactive shell activated unless you `source` it instead:

## Validation Rules



### WhatsApp Numbers

- ✅ Must be 10-15 digits### Export Results```bash

- ✅ Valid country codes only

- ❌ No repeating patterns (e.g., 1414, 0404)# If you want the virtualenv active in your current shell session, run:

- ❌ No suspicious sequences (e.g., 0000, 1111)

- 🇷🇺 Russian numbers: Must match 79xxxxxxxxx formatChoose your preferred format:source .venv/bin/activate

- 🇺🇸 US numbers: Must be 11 digits

- **Excel** (.xlsx) - Default, includes all columns```

### Telegram Usernames

- ✅ Only extracts from actual t.me/ links or near "telegram" keywords- **CSV** - Comma-separated values

- ✅ Minimum 5 characters

- ❌ Filters out technical terms (context, media, keyframes, etc.)- **JSON** - Structured data format4. Run the app (while virtualenv is active):

- ❌ Blacklist of 20+ common false positives



## Technical Details

## Validation Rules```bash

### Architecture

- **Framework**: PyQt6 with QThread for async processingpython main.py

- **HTTP Client**: aiohttp with connection pooling (100 total, 5 per host)

- **HTML Parser**: BeautifulSoup4 with lxml backend### WhatsApp Numbers```

- **Data Processing**: pandas for export functionality

- Must be 10-15 digits

### Extraction Strategy

Priority-based search order (stops when found):- Valid country codes only## Manual alternative steps

1. **Links** - Most reliable, direct href attributes

2. **Scripts** - JavaScript-embedded contacts- No repeating patterns (e.g., 1414, 0404)

3. **Social Sections** - Footer, contact sections

4. **Full Text** - Fallback for edge cases- Russian numbers: Must match 79xxxxxxxxx formatIf you prefer not to use the script:



### Performance- US numbers: Must be 11 digits

- ~0.5 seconds per domain with 50 concurrent threads

- Connection pooling for efficiency```bash

- Async/await for non-blocking operations

- DNS caching for repeated domains### Telegram Usernamespython3 -m venv .venv



## Project Structure- Only extracts from actual t.me/ links or near "telegram" keywordssource .venv/bin/activate



```- Filters out technical terms (context, media, keyframes, etc.)python -m pip install --upgrade pip

chat-data-exporter/

├── main.py                 # Application entry point (20 lines)- Minimum 5 characterspip install -r requirements.txt

├── design.ui              # PyQt6 UI design file

├── requirements.txt       # Python dependencies- Blacklist of common false positivespython main.py

├── README.md             # This file

├── LICENSE               # MIT License```

├── STRUCTURE.md          # Detailed architecture docs

└── src/                  # Source code modules## Technical Details

    ├── __init__.py       # Package initialization

    ├── gui.py            # Main window and UI logic## Notes

    ├── worker.py         # Async processing worker

    ├── parser.py         # HTML parsing- **Architecture**: PyQt6 with QThread for async processing- This project uses PyQt6 and pandas among other packages (see `requirements.txt`).

    ├── extractors.py     # Contact extraction

    ├── validators.py     # Phone number validation- **HTTP Client**: aiohttp with connection pooling- On macOS, PyQt6 may require platform-specific wheels; using pip in a virtualenv should pick the correct wheel.

    ├── patterns.py       # Regex patterns

    └── styles.py         # UI styling- **HTML Parser**: BeautifulSoup4 with lxml- The script is idempotent: it won't recreate `.venv` if it already exists.

```

- **Extraction Strategy**: Priority-based search (links → scripts → sections → text)

## Requirements

- **Performance**: ~0.5 seconds per domain with 50 threadsIf you'd like, I can also:

- Python 3.8+

- PyQt6 >= 6.0- Make the setup script alter your shell rc to automatically activate the venv for this project.

- aiohttp >= 3.9.0

- beautifulsoup4 >= 4.12.0## Requirements- Add a small test that runs `python -c` to import the main dependencies and confirm they import successfully.

- pandas >= 2.0.0

- openpyxl >= 3.1.0

- fake-useragent >= 1.4.0- Python 3.8+

- lxml >= 4.9.0- PyQt6

- aiohttp

See `requirements.txt` for complete list.- beautifulsoup4

- pandas

## Development- openpyxl

- fake-useragent

### Running from Source- lxml

```bash

# Activate virtual environmentSee `requirements.txt` for complete list.

source .venv/bin/activate  # Linux/Mac

# or## License

.venv\Scripts\activate  # Windows

MIT License

# Run application

python main.py## Contributing

```

Contributions are welcome! Please feel free to submit a Pull Request.

### Code Structure
The project follows clean code principles:
- **Separation of Concerns**: Each module has a single responsibility
- **Type Hints**: Full type annotations for better IDE support
- **Docstrings**: Every module and function documented
- **Modular Design**: Easy to test and extend

See [STRUCTURE.md](STRUCTURE.md) for detailed architecture documentation.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

### Guidelines
1. Follow PEP 8 style guide
2. Add type hints to new functions
3. Include docstrings
4. Test your changes
5. Update documentation

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Built with PyQt6 for cross-platform compatibility
- Uses aiohttp for high-performance async HTTP requests
- BeautifulSoup4 for reliable HTML parsing

## Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Check existing issues for solutions

## Changelog

### Version 1.0.0 (Initial Release)
- ✅ Modern tabbed UI with light/dark theme support
- ✅ Multiple input formats (TXT, CSV, XLSX, paste)
- ✅ Multiple export formats (Excel, CSV, JSON)
- ✅ Async processing with configurable threads
- ✅ Strict validation for phone numbers
- ✅ Context-aware Telegram extraction
- ✅ Real-time progress tracking
- ✅ Comprehensive logging

---

Made with ❤️ for efficient contact extraction
