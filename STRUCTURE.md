# Project Structure

```
wa_tg_parser/
├── main.py                 # Application entry point (20 lines)
├── design.ui              # PyQt6 UI design file
├── icon.ico               # Application icon
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── LICENSE               # MIT License
├── .gitignore            # Git ignore rules
├── example_domains.txt   # Example input file
│
└── src/                  # Source code modules
    ├── __init__.py       # Package initialization
    ├── gui.py            # Main window and UI logic (~450 lines)
    ├── worker.py         # Async processing worker (~130 lines)
    ├── parser.py         # HTML parsing (~60 lines)
    ├── extractors.py     # Contact extraction (~60 lines)
    ├── validators.py     # Phone number validation (~100 lines)
    ├── patterns.py       # Regex patterns (~60 lines)
    └── styles.py         # UI styling (~120 lines)
```

## Module Breakdown

### `main.py` (Entry Point)
- Minimal entry point
- Initializes PyQt application
- Creates and shows main window
- **20 lines**

### `src/gui.py` (Main Window)
- `MainWindow` class - main application window
- Input methods (file upload, paste)
- Settings management (user-agent, proxy, threads)
- Domain loading from TXT/CSV/XLSX
- Processing control (start/stop)
- Results display and export
- Logs management
- **~450 lines**

### `src/worker.py` (Async Worker)
- `WorkerSignals` class - Qt signals for communication
- `AsyncWorker` class - async domain processing
- Connection pooling with aiohttp
- Progress tracking
- **~130 lines**

### `src/parser.py` (HTML Parser)
- `parse_html()` - main HTML parsing function
- Strategic search priority:
  1. Links (most reliable)
  2. Scripts
  3. Social sections
  4. Full text (fallback)
- **~60 lines**

### `src/extractors.py` (Extractors)
- `extract_whatsapp_number()` - WhatsApp extraction
- `extract_telegram_username()` - Telegram extraction
- Context-aware extraction (only near relevant keywords)
- Blacklist filtering
- **~60 lines**

### `src/validators.py` (Validators)
- `clean_phone_number()` - phone cleaning
- `is_valid_phone_number()` - strict validation
- `format_number()` - country code formatting
- Checks for:
  - Invalid country codes
  - Repeating patterns
  - Suspicious sequences
- **~100 lines**

### `src/patterns.py` (Patterns)
- WhatsApp regex patterns
- Telegram regex patterns
- Phone number patterns
- Pre-compiled for performance
- Telegram blacklist
- **~60 lines**

### `src/styles.py` (Styling)
- Modern QSS stylesheet
- Adaptive light/dark theme support
- Button, table, input styling
- **~120 lines**

## Total Lines of Code
- **Old monolithic main.py**: 970 lines
- **New modular structure**: ~1000 lines (split into 8 files)
- **Main entry point**: 20 lines (95% reduction)

## Benefits

### 1. **Separation of Concerns**
- Each module has single responsibility
- Easy to understand and maintain
- Clear dependencies

### 2. **Testability**
- Each module can be tested independently
- Mock dependencies easily
- Unit tests for each component

### 3. **Reusability**
- Validators can be reused in other projects
- Extractors are independent
- Parser logic is portable

### 4. **Maintainability**
- Find code quickly by function
- Modify one aspect without touching others
- Clear file structure

### 5. **Scalability**
- Easy to add new extractors (Instagram, Facebook)
- Easy to add new validators
- Easy to extend UI

## Import Structure

```python
main.py
  └── src.gui.MainWindow
       ├── src.worker.AsyncWorker
       │    └── src.parser.parse_html
       │         └── src.extractors.*
       │              ├── src.patterns.*
       │              └── src.validators.*
       └── src.styles.MODERN_STYLE
```

## Clean Code Principles Applied

1. **Single Responsibility**: Each module does one thing
2. **DRY (Don't Repeat Yourself)**: Shared logic in separate modules
3. **Clear Naming**: Functions/classes describe what they do
4. **Proper Structure**: Logical file organization
5. **Type Hints**: Better IDE support and documentation
6. **Docstrings**: Every module and function documented
