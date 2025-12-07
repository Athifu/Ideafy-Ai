# Changelog

## Version 0.1.0 - Initial Release / Major Refactoring

This release marks a significant overhaul and enhancement of the CLI tool, previously known as "Fabric CLI" and now rebranded as "Ideafy CLI". The focus was on improving usability, robustness, and maintainability.

### New Features:

-   **`--list-patterns` Command:** Added a new command-line argument to easily list all available patterns, improving discoverability.
-   **Configuration File Support:** Implemented functionality to store and retrieve the Google API key from a `~/.ideafy_cli.ini` configuration file.
-   **`--set-api-key` Command:** Introduced a convenient command-line argument to set and save the Google API key directly from the CLI.
-   **Streaming Output:** Enhanced user experience by implementing streaming responses from the Gemini API, allowing for real-time output for longer generations.
-   **`--model` Selection:** Added a command-line argument to allow users to specify which Gemini model to use (e.g., `gemini-pro`, `gemini-pro-latest`).
-   **`README.md`:** Created a comprehensive `README.md` file with detailed installation, setup, and usage instructions.
-   **`LICENSE` File:** Added an MIT License file to the project.

### Improvements:

-   **Major Project Refactoring (Renaming):**
    -   Renamed the project from "Fabric CLI" to "Ideafy CLI".
    -   Updated all relevant file and directory names (e.g., `my_fabric_cli` to `ideafy_cli`, `fabric_cli.py` to `ideafy_cli.py`).
    -   Replaced all occurrences of "fabric" with "ideafy" in code, documentation, and configuration files.
-   **Robust Testing Framework:**
    -   Integrated `pytest` and `pyfakefs` to establish a comprehensive and reliable test suite.
    -   Refactored the project to a standard `src` layout for better package management.
    -   Developed extensive unit tests covering new features, API key management, streaming, and model selection.
    -   Resolved various testing complexities, including mocking `importlib.resources` and handling `pyfakefs` interactions.
-   **Enhanced Error Handling:** Improved error messages for scenarios like missing patterns, strategies, and unset API keys.

### Bug Fixes:

-   Addressed and resolved several issues encountered during test development, ensuring the stability and correctness of the application.

This changelog summarizes the significant updates and changes made to the project.
