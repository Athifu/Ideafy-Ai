# Changelog

## [3.0.0] - 2025-12-08

### 🚀 Major Features

#### Favorites & History System
- **NEW**: `--history` - View your command history with timestamps and success status
- **NEW**: `--favorites` - Manage favorite patterns for quick access
- **NEW**: `--add-favorite PATTERN` - Add patterns to your favorites list
- **NEW**: `--remove-favorite PATTERN` - Remove patterns from favorites
- **NEW**: `--quick N` - Instantly re-run the Nth most recent command
- **NEW**: `--stats` - View usage statistics and most-used patterns
- Automatic tracking of all pattern executions in SQLite database (`~/.ideafy_cli/history.db`)

#### Pattern Search & Discovery
- **NEW**: `--search QUERY` - Search patterns by name or description with intelligent ranking
- Fuzzy matching for finding the right pattern quickly
- Beautiful search results table with descriptions

#### Advanced Output Formatting
- **NEW**: `--format` option with multiple formats:
  - `markdown` (default) - Rich formatted output
  - `json` - Structured JSON output for programmatic use
  - `plain` - Clean plaintext without formatting
  - `clipboard` - Automatically copy output to clipboard (requires `pyperclip`)

### 🎨 UI Improvements
- Enhanced tables for history, favorites, and search results
- Status icons (✓/✗) for command success/failure in history
- Emoji indicators for better visual scanning (⭐ for favorites, 🔍 for search, 📊 for stats)
- Improved help messages with usage hints

### 🐛 Bug Fixes
- Improved error handling for failed API calls
- Better tracking of execution success/failure

### 📚 Documentation
- Updated README.md with all new features
- Added comprehensive examples for v3.0.0 features

---

## [2.0.0] - 2025-12-08

### 🏗️ Major Refactoring
- Restructured codebase into modular architecture
  - `core/` - Configuration, pattern management, AI client
  - `ui/` - Display and user interface
- Removed 50% of root files (18 → 9) for cleaner project structure

### ✨ New Features
- **NEW**: `--help-pattern PATTERN` - Show detailed pattern information
- **NEW**: `--list-patterns` with beautiful table display and descriptions
- Rich terminal UI with colors, tables, and formatted output
- Interactive mode for guided pattern selection
- Intelligent pattern description extraction from system prompts

### 🧹 Cleanup
- Removed broken virtual environment
- Removed foreign language files (Go, Nix configs)
- Removed outdated documentation (CAPABILITIES.md, CHANGELOG.md, COMMAND_REFERENCE.md)
- Created comprehensive SETUP.md, README.md, and enhanced STRATEGIES.md
- Added `.gitignore` to prevent future clutter

### 📖 Documentation
- Complete rewrite of README.md with examples
- Enhanced STRATEGIES.md with detailed descriptions
- New SETUP.md for clear installation instructions

---

## [0.1.0] - Initial Release

### Features
- Basic pattern execution
- Google Gemini API integration
- Pattern and strategy support
- Configuration file for API key storage
- Streaming output for real-time responses
