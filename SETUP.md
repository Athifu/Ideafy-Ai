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

## Usage - Two Methods

### Method 1: Activate Virtual Environment (Recommended)

This gives you the shortest command:

```bash
# Activate once per terminal session
source .venv/bin/activate

# Now use the short 'ideafy' command
ideafy --set-api-key 'YOUR_API_KEY'
ideafy --list-patterns
ideafy summarize "Your text here"
```

**💡 Pro Tip**: Add this to `~/.bashrc` to auto-activate:
```bash
echo "source /home/athifu/Documents/Ideafy-Ai/.venv/bin/activate" >> ~/.bashrc
```

### Method 2: Use Run Script (No activation needed)

Always works from the project directory:

```bash
./run_ideafy.sh --set-api-key 'YOUR_API_KEY'
./run_ideafy.sh --list-patterns
./run_ideafy.sh summarize "Your text here"
```

## What's New (v3.0.0)

- ✨ **Rich Terminal UI**: Beautiful, colored output using the `rich` library
- 🎯 **Interactive Mode**: Run without arguments for a guided experience
- 📦 **Modular Structure**: Organized codebase with `core` and `ui` modules
- 🐛 **Bug Fixes**: Better error handling and configuration management
- 🧹 **Cleanup**: Removed junk files and legacy code

This launches an interactive menu where you can select patterns and input text.

## What's New (v0.2.0)

- ✨ **Rich Terminal UI**: Beautiful, colored output using the `rich` library
- 🎯 **Interactive Mode**: Run without arguments for a guided experience
- 📦 **Modular Structure**: Organized codebase with `core` and `ui` modules
- 🐛 **Bug Fixes**: Better error handling and configuration management
- 🧹 **Cleanup**: Removed junk files and legacy code
