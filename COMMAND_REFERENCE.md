# Command Reference for Ideafy CLI

This document provides a quick reference for the command-line usage of the `ideafy_cli.py` tool.

## Basic Command Structure

```bash
python3 ideafy_cli.py <pattern_name> "Your input text here" [options]
```

## Arguments

*   `<pattern_name>`: The name of the pattern you want to use (e.g., `summarize`, `generate_prompt`).
*   `"Your input text here"`: The text you want to process with the selected pattern. Enclose in double quotes if it contains spaces.

## Options

*   `--strategy <strategy_name>`: (Optional) Apply a specific strategy to guide the AI's response.
    *   Example: `--strategy cot`
    *   See [STRATEGIES.md](STRATEGIES.md) for available strategies.
*   `--save`: (Optional) Save the AI's output to a file in the `summaries` directory.
    *   Example: `--save`

## Examples

### 1. Basic Pattern Usage

Use the `summarize` pattern to get a summary of a text:

```bash
python3 ideafy_cli.py summarize "The internet is a global network of computers that use the TCP/IP protocol suite to communicate with each other."
```

### 2. Using a Strategy

Use the `summarize` pattern with the `cot` (Chain of Thought) strategy:

```bash
python3 ideafy_cli.py summarize "Explain the concept of recursion." --strategy cot
```

### 3. Saving Output

Use the `summarize` pattern and save the output to a file:

```bash
python3 ideafy_cli.py summarize "Artificial intelligence is a rapidly evolving field." --save
```

### 4. Combined Usage

Use the `summarize` pattern with a strategy and save the output:

```bash
python3 ideafy_cli.py summarize "Quantum computing is a new type of computing that uses quantum-mechanical phenomena." --strategy standard --save
```