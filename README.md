# Ideafy-Ai CLI 🚀

A powerful, professional command-line tool that augments your capabilities using 237 AI patterns powered by Google Gemini.

Transform your ideas into reality with AI-powered patterns for analysis, content creation, coding, and more.

## Features ✨

- 🎯 **237 AI Patterns**: From summarization to code generation, security analysis to creative writing
- 💬 **Interactive Mode**: Guided experience for easy pattern selection
- 🎨 **Beautiful Terminal UI**: Powered by Rich for gorgeous, colorful output
- 📋 **Multiple Strategies**: Chain-of-Thought, Self-Refine, Tree-of-Thought, and more
- 💾 **Save Output**: Automatically save AI responses to files
- 🔄 **Streaming Responses**: Real-time output as the AI generates content
- 🔐 **Secure API Key Storage**: Safe configuration file management

## Installation

### Prerequisites

```bash
sudo apt install python3-venv python3-pip
```

### Setup

```bash
./setup.sh
```

This will:
1. Create a fresh virtual environment
2. Install all dependencies (`rich`, `google-generativeai`)
3. Set up the Ideafy-Ai CLI tool

## Quick Start

### 1. Set Your API Key

Get a free API key from [Google AI Studio](https://makersuite.google.com/app/apikey):

```bash
./run_ideafy.sh --set-api-key 'YOUR_API_KEY'
```

### 2. List Available Patterns

```bash
./run_ideafy.sh --list-patterns
```

This displays all 237 patterns with descriptions in a beautiful table.

### 3. Run a Pattern

```bash
./run_ideafy.sh summarize "Your text here..."
```

### 4. Interactive Mode

```bash
./run_ideafy.sh
```

Launches an interactive menu for easy pattern selection.

## Usage Examples

### Content Analysis

```bash
# Summarize an article
./run_ideafy.sh create_summary "Long article text..."

# Analyze a research paper
./run_ideafy.sh analyze_paper "Research paper content..."

# Extract key insights
./run_ideafy.sh extract_wisdom "Educational content..."
```

### Coding

```bash
# Review code
./run_ideafy.sh review_code "Your code here..."

# Explain code
./run_ideafy.sh explain_code "Complex code snippet..."

# Generate a coding project
./run_ideafy.sh create_coding_project "Project description..."
```

### Content Creation

```bash
# Write an essay
./run_ideafy.sh write_essay "Essay topic and requirements..."

# Create a blog post
./run_ideafy.sh create_newsletter_entry "Blog post idea..."

# Generate social media content
./run_ideafy.sh tweet "Topic to tweet about..."
```

### Security & Analysis

```bash
# Analyze security logs
./run_ideafy.sh analyze_logs "System logs..."

# Threat analysis
./run_ideafy.sh analyze_threat_report "Threat intelligence data..."

# Review security incidents
./run_ideafy.sh analyze_incident "Incident details..."
```

## Advanced Usage

### Using Strategies

Strategies enhance AI reasoning for better results:

```bash
# Chain-of-Thought for complex analysis
./run_ideafy.sh analyze_paper "Paper text..." --strategy cot

# Self-Refine for polished writing
./run_ideafy.sh write_essay "Topic..." --strategy self-refine

# Tree-of-Thought for creative problems
./run_ideafy.sh create_solution "Problem..." --strategy tot
```

See [STRATEGIES.md](STRATEGIES.md) for all available strategies.

### Saving Output

```bash
./run_ideafy.sh summarize "Text..." --save
```

Output saved to `summaries/` directory.

### Selecting AI Models

```bash
./run_ideafy.sh summarize "Text..." --model gemini-pro
```

### Getting Pattern Details

```bash
./run_ideafy.sh --help-pattern summarize
```

Shows the full system prompt and instructions for a pattern.

## Project Structure

```
Ideafy-Ai/
├── README.md              # This file
├── SETUP.md               # Detailed setup instructions
├── STRATEGIES.md          # Strategy documentation
├── LICENSE                # MIT License
├── pyproject.toml         # Python package config
├── setup.sh               # Installation script
├── run_ideafy.sh          # Run script
├── src/
│   └── ideafy_cli/
│       ├── main.py        # Entry point
│       ├── core/          # Core logic
│       │   ├── config.py       # Configuration
│       │   ├── pattern_manager.py  # Pattern handling
│       │   └── ai.py              # Gemini API client
│       ├── ui/            # User interface
│       │   └── display.py      # Terminal UI
│       ├── patterns/      # 237 AI patterns
│       └── strategies/    # Prompting strategies
└── tests/                 # Unit tests
```

## Contributing

This is a personal AI augmentation tool. Feel free to fork and customize for your needs!

## License

MIT License - See [LICENSE](LICENSE) file for details.

## Credits

Inspired by the Fabric project. Powered by Google Gemini AI.

---

**Made with ❤️ to augment human capabilities with AI**
