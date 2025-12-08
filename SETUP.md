# Ideafy-Ai CLI - Setup Instructions

## Prerequisites

Your system needs the following packages installed:

```bash
sudo apt install python3-venv python3-pip
```

## Installation

Once prerequisites are installed, run:

```bash
./setup.sh
```

This will:
1. Remove the old broken virtual environment
2. Create a fresh virtual environment
3. Install all dependencies (`rich`, `google-generativeai`)
4. Install the Ideafy-Ai CLI tool

## Quick Start

### 1. Set your Google API Key

```bash
./run_ideafy.sh --set-api-key 'YOUR_API_KEY'
```

### 2. List available patterns

```bash
./run_ideafy.sh --list-patterns
```

### 3. Run a pattern

```bash
./run_ideafy.sh summarize "Your text here"
```

### 4. Interactive mode

```bash
./run_ideafy.sh
```

This launches an interactive menu where you can select patterns and input text.

## What's New (v0.2.0)

- ✨ **Rich Terminal UI**: Beautiful, colored output using the `rich` library
- 🎯 **Interactive Mode**: Run without arguments for a guided experience
- 📦 **Modular Structure**: Organized codebase with `core` and `ui` modules
- 🐛 **Bug Fixes**: Better error handling and configuration management
- 🧹 **Cleanup**: Removed junk files and legacy code
