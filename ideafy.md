```
```
  ___   ____    _____   ______   ______   __   __ 
 / _ \\ |  _ \\  | ____| |  ____| |  ____|  \\ \\ / / 
| | | || |_) | | |__   | |__    | |__      \\  V /  
| | | ||  _ <  |___ \  |  __|   |  __|      > <   
| |_| || |_) |  ___) | | |____  | |____    / . \  
 \___/ |____/  |____/  |______| |______|  /_/ \_\ 
```

# Welcome to Ideafy CLI

This document is the official guide for Ideafy CLI. This tool is designed to help you use AI to augment your capabilities through a collection of reusable prompts called "patterns".

For a quick start, see the [QUICK_START.md](QUICK_START.md) file.

## Purpose

The main purpose of this tool is to provide a simple and powerful command-line interface for interacting with large language models. It is designed to be highly customizable, allowing you to create your own "patterns" and "strategies" to tailor the AI's response to your specific needs.

## Directory Structure

```
/
└── ideafy_cli/
    ├── ideafy.md
    ├── QUICK_START.md
    ├── COMMAND_REFERENCE.md
    ├── ideafy_cli.py
    ├── CAPABILITIES.md
    ├── STRATEGIES.md
    ├── logo.txt
    ├── patterns/
    │   └── ...
    ├── strategies/
    │   └── ...
    └── summaries/
```

## How it Works

The `ideafy_cli.py` script is the core of this project. It takes a pattern name and some input text, and then uses the Google Gemini API to generate a response based on the pattern.

You can also use a "strategy" to guide the AI's response. See the [Available Strategies](#available-strategies) section for more information.

## Available Patterns

For a full list of available patterns and their descriptions, please see the [CAPABILITIES.md](CAPABILITIES.md) file.

## Available Strategies

For a full list of available strategies and their descriptions, please see the [STRATEGIES.md](STRATEGIES.md) file.

## Setup

### 1. Create and Activate a Virtual Environment

It's recommended to use a virtual environment to manage project dependencies.

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install the Google Generative AI Library

With your virtual environment activated, install the `google-generativeai` library:

```bash
pip install google-generativeai
```

### 3. Set Your Google API Key

You need to set your Google API key as an environment variable named `GOOGLE_API_KEY`. You can get a key from the Google AI Studio.

```bash
export GOOGLE_API_KEY="your-api-key-here"
```

**Note:** You should replace `"your-api-key-here"` with your actual Google API key.

## How to Use

First, navigate into the `ideafy_cli` directory and activate your virtual environment:

```bash
cd ideafy_cli
source ../.venv/bin/activate
```

Then, you can use the `ideafy_cli.py` script from your terminal. For a quick reference on command-line usage, see the [COMMAND_REFERENCE.md](COMMAND_REFERENCE.md) file.

## Contributing

You can easily extend the functionality of this tool by adding your own patterns and strategies.

### Adding a New Pattern

1.  Create a new directory in the `patterns` directory with the name of your pattern.
2.  Inside the new directory, create a `system.md` file.
3.  Write your system prompt in the `system.md` file. This prompt should define the role and instructions for the AI.

### Adding a New Strategy

1.  Create a new JSON file in the `strategies` directory with the name of your strategy.
2.  The JSON file should have the following structure:
    ```json
    {
        "description": "A brief description of your strategy.",
        "prompt": "The prompt that will be prepended to the user's input to guide the AI's response."
    }
    ```

```