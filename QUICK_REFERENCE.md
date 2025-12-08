# Ideafy-Ai Quick Reference 🚀

## Installation & Setup

```bash
# 1. Install dependencies
sudo apt install python3-venv python3-pip

# 2. Run setup
./setup.sh

# 3. Set API key
source .venv/bin/activate  # Activate virtual environment
ideafy --set-api-key 'YOUR_API_KEY'
```

## Two Ways to Use

### Method 1: Activate Virtual Environment (Recommended)
```bash
source .venv/bin/activate  # Do this once per terminal session
ideafy --list-patterns     # Now use 'ideafy' directly!
ideafy summarize "text"
```

### Method 2: Use Run Script (No activation needed)
```bash
./run_ideafy.sh --list-patterns  # Works from project directory
./run_ideafy.sh summarize "text"
```

**💡 Tip**: Add `source /home/athifu/Documents/Ideafy-Ai/.venv/bin/activate` to your `~/.bashrc` to auto-activate on terminal startup!
## Common Commands

### Discovery
```bash
ideafy --list-patterns          # List all patterns
ideafy --search "keyword"       # Search patterns
ideafy --help-pattern NAME      # Pattern details
```

### Execute Patterns
```bash
ideafy PATTERN "your text"                    # Run pattern
ideafy PATTERN "text" --strategy cot          # Use strategy
ideafy PATTERN "text" --save                  # Save output
ideafy PATTERN "text" --format json           # JSON output
```

### History & Favorites
```bash
ideafy --history                # View history
ideafy --favorites              # View favorites
ideafy --stats                  # Usage statistics  
ideafy --quick 3                # Re-run 3rd recent command
ideafy --add-favorite PATTERN   # Add to favorites
```

## Output Options

| Format | Description | Example |
|--------|-------------|---------|
| `markdown` | Rich formatted (default) | `ideafy summarize "..."` |
| `json` | Structured JSON | `ideafy summarize "..." --format json` |
| `plain` | Clean plaintext | `ideafy summarize "..." --format plain` |
| `clipboard` | Copy to clipboard | `ideafy summarize "..." --format clipboard` |

## Save Organization

Outputs are automatically organized:
```
~/ideafy_outputs/
├── analysis/          # analyze_*, review_*
├── summaries/         # summarize_*
├── creation/          # create_*, write_*
├── extraction/        # extract_*
├── code/              # *_code, coding_*
└── other/             # everything else
```

Each saved file includes:
- Timestamp in filename
- Metadata JSON file with execution details

## Popular Patterns

### Content Analysis
```bash
ideafy create_summary "long article..."
ideafy analyze_paper "research paper..."
ideafy extract_wisdom "educational content..."
```

### Coding
```bash
ideafy review_code "your code..."
ideafy explain_code "complex code..."
ideafy create_coding_project "app idea..."
```

### Writing
```bash
ideafy write_essay "topic..."
ideafy improve_writing "draft..."
ideafy create_newsletter_entry "blog idea..."
```

## Tips & Tricks

1. **Use --search when unsure**: `ideafy --search "summarize"`
2. **Save everything**: Add `--save` to keep outputs organized
3. **Check stats**: See your most-used patterns with `--stats`
4. **Quick re-run**: Use `--quick N` to repeat commands
5. **Star favorites**: Mark patterns you use often

## Getting Help

```bash
ideafy --help                   # Full help
ideafy --list-patterns          # Browse all patterns  
ideafy --help-pattern summarize # Pattern-specific help
```

---

**Made with ❤️ to augment human capabilities with AI**
