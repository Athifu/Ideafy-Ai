# Quick Start Guide for Ideafy CLI

This guide provides the essential steps to get started with your personal Ideafy CLI.

## 1. Setup

### Activate Virtual Environment

From the `ideafy_cli` directory, activate the virtual environment:

```bash
source ../.venv/bin/activate
```

### Set Your API Key

Set your Google API key as an environment variable:

```bash
export GOOGLE_API_KEY="your-api-key-here"
```

## 2. Basic Usage

Once your environment is set up, you can run the script with a pattern and your input text.

### Example

```bash
python3 ideafy_cli.py summarize "The internet is a global network of computers that use the TCP/IP protocol suite to communicate with each other."
```

For more detailed information, please see the full documentation in `ideafy.md`.