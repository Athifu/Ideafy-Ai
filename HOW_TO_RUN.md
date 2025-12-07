# How to Run the Ideafy CLI Project

To run the Ideafy CLI project, you can follow these steps:

## 1. Installation (if you haven't already):

Open your terminal and navigate to the directory where you have the project.
Run the following commands:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ideafy_cli/
```

## 2. Set your Google API Key:

You need a valid Google API key to use the tool. You can get one from the Google AI Studio.
You can set your API key in two ways:

*   **As an environment variable (for the current session):**

    ```bash
    export GOOGLE_API_KEY='YOUR_API_KEY'
    ```

*   **Using the '--set-api-key' command (recommended for long-term use):**

    ```bash
    .venv/bin/ideafy --set-api-key 'YOUR_API_KEY'
    ```

**Important:** Replace `'YOUR_API_KEY'` with your actual Google API key.

## 3. Run the tool:

Once the API key is set, you can use the 'ideafy' command to run the tool. Here's an example using the 'summarize' pattern:

```bash
.venv/bin/ideafy summarize "Software engineering is the systematic application of engineering approaches to the development of software. Software engineering is a direct sub-field of engineering and has an overlap with computer science and management science. It is also considered a part of overall systems engineering."
```
