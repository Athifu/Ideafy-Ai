import argparse
import os
import re
import json
import google.generativeai as genai
from importlib import resources
import configparser

CONFIG_FILE = os.path.expanduser("~/.ideafy_cli.ini")
CONFIG_SECTION = "gemini"

def generate_filename(text):
    """Generates a safe filename from the first 5 words of the text."""
    words = re.findall(r'\w+', text)
    filename = "_".join(words[:5])
    return f"{filename}.txt"

def list_patterns():
    """Lists all available patterns."""
    try:
        package_patterns = resources.files('ideafy_cli').joinpath('patterns')
        patterns = [d.name for d in package_patterns.iterdir() if d.is_dir()]
        if not patterns:
            print("No patterns found.")
            return
        
        print("Available patterns:")
        for pattern in sorted(patterns):
            print(f"  - {pattern}")
    except FileNotFoundError:
        print("Error: 'patterns' directory not found.")

def get_api_key():
    """Retrieves the Google API key from environment variable or config file."""
    api_key = os.environ.get("GOOGLE_API_KEY")
    if api_key:
        return api_key

    config = configparser.ConfigParser()
    config.read(CONFIG_FILE)
    if CONFIG_SECTION in config and "api_key" in config[CONFIG_SECTION]:
        return config[CONFIG_SECTION]["api_key"]
    return None

def set_api_key_in_config(api_key):
    """Saves the Google API key to the configuration file."""
    config = configparser.ConfigParser()
    config.read(CONFIG_FILE)
    if CONFIG_SECTION not in config:
        config[CONFIG_SECTION] = {}
    config[CONFIG_SECTION]["api_key"] = api_key
    with open(CONFIG_FILE, "w") as f:
        config.write(f)
    print(f"Google API key saved to {CONFIG_FILE}")

def main():
    parser = argparse.ArgumentParser(description="A simple CLI to process Ideafy-style patterns.")
    parser.add_argument("pattern", nargs='?', default=None, help="The name of the pattern to use (e.g., 'summarize').")
    parser.add_argument("text", nargs='?', default=None, help="The input text to process.")
    parser.add_argument("--strategy", help="The name of the strategy to use (e.g., 'cot').")
    parser.add_argument("--save", action="store_true", help="Save the output to a file.")
    parser.add_argument("--list-patterns", action="store_true", help="List all available patterns.")
    parser.add_argument("--set-api-key", help="Set and save the Google API key to a configuration file.")
    parser.add_argument("--model", default="gemini-pro-latest", help="The Gemini model to use (default: 'gemini-pro-latest').")
    args = parser.parse_args()

    if args.list_patterns:
        list_patterns()
        return

    if args.set_api_key:
        set_api_key_in_config(args.set_api_key)
        return

    if not args.pattern or not args.text:
        parser.print_help()
        return

    try:
        package_patterns = resources.files('ideafy_cli').joinpath('patterns')
        pattern_dir = package_patterns.joinpath(args.pattern)
        
        if not pattern_dir.is_dir():
            print(f"Error: Pattern '{args.pattern}' not found.")
            return

        system_prompt_path = pattern_dir.joinpath("system.md")
        if not system_prompt_path.is_file():
            print(f"Error: 'system.md' not found in pattern '{args.pattern}'")
            return

        system_prompt = system_prompt_path.read_text()

        user_prompt = args.text
        strategy_prompt = ""

        if args.strategy:
            package_strategies = resources.files('ideafy_cli').joinpath('strategies')
            strategy_path = package_strategies.joinpath(f"{args.strategy}.json")
            if not strategy_path.is_file():
                print(f"Error: Strategy '{args.strategy}' not found.")
                return
            strategy_data = json.loads(strategy_path.read_text())
            strategy_prompt = strategy_data.get("prompt", "")

        # Prepend the system prompt and strategy prompt to the user prompt for the Gemini API
        full_prompt = f"{system_prompt}\n\n{strategy_prompt}\n\n{user_prompt}"

        api_key = get_api_key()
        if not api_key:
            print("Error: The Google API key is not set.")
            print("Please set it via the GOOGLE_API_KEY environment variable or with '--set-api-key'.")
            return

        try:
            genai.configure(api_key=api_key)
        except Exception as e:
            print(f"Error configuring Gemini API: {e}")
            return

        try:
            model = genai.GenerativeModel(args.model)
            
            output_text = ""
            responses = model.generate_content(full_prompt, stream=True)
            for chunk in responses:
                print(chunk.text, end='')
                output_text += chunk.text
            print() # Add a newline at the end of the streamed output

            if args.save:
                summaries_dir = "summaries"
                os.makedirs(summaries_dir, exist_ok=True)
                filename = generate_filename(args.text)
                filepath = os.path.join(summaries_dir, filename)
                with open(filepath, "w") as f:
                    f.write(output_text)
                print(f"\nOutput saved to: {filepath}")

        except Exception as e:
            print(f"An error occurred with the Gemini API: {e}")
    except FileNotFoundError:
        print("Error: Could not find package resources. Is the package installed correctly?")


if __name__ == "__main__":
    main()