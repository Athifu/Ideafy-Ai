# Ideafy CLI

A simple command-line interface to process Ideafy-style patterns using the Google Gemini API.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository_url>
    cd ideafy_cli
    ```

2.  **Create a virtual environment and install the package:**
    ```bash
    python -m venv .venv
    source .venv/bin/activate
    pip install -e .
    ```

## Running the CLI

To run the Ideafy CLI, use the `run_ideafy.sh` script from the root of the project directory. This script ensures that the tool is run within the correct virtual environment.

```bash
./run_ideafy.sh <command>
```

## Usage

### 1. Set your Google API Key

You can set your Google API key in two ways:

*   **As an environment variable:**
    ```bash
    export GOOGLE_API_KEY='YOUR_API_KEY'
    ```

*   **Using the `--set-api-key` command:**
    ```bash
    ./run_ideafy.sh --set-api-key 'YOUR_API_KEY'
    ```
    This will save your API key to a configuration file at `~/.ideafy_cli.ini`.

### 2. List available patterns

To see a list of all available patterns, use the `--list-patterns` command:

```bash
./run_ideafy.sh --list-patterns
```

### 3. Run a pattern

To run a pattern, provide the pattern name and the input text:

```bash
./run_ideafy.sh <pattern_name> "Your input text here"
```

**Example:**

```bash
./run_ideafy.sh summarize "This is a long text that needs to be summarized. It has several sentences and is a good candidate for a summarization task."
```

### 4. Select a model

You can specify which Gemini model to use with the `--model` flag (default is `gemini-pro-latest`):

```bash
./run_ideafy.sh summarize "This is a long text..." --model gemini-pro
```

### 5. Save the output

To save the output to a file, use the `--save` flag. The output will be saved to a file in the `summaries` directory.

```bash
./run_ideafy.sh summarize "This is a long text..." --save
```
