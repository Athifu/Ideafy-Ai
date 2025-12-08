import argparse
import os
import re
from .core.config import Config
from .core.pattern_manager import PatternManager
from .core.ai import AIClient
from .ui.display import Display

def generate_filename(text):
    """Generates a safe filename from the first 5 words of the text."""
    words = re.findall(r'\w+', text)
    filename = "_".join(words[:5])
    return f"{filename}.txt"

def interactive_mode():
    Display.print_welcome()
    patterns = PatternManager.list_patterns()
    if not patterns:
        Display.print_error("No patterns found. Reinstall package or check 'patterns' directory.")
        return

    pattern_name = Display.prompt_selection(patterns, "Select a pattern to run:")
    text = Display.prompt_text("Enter the input text:")
    
    if not text.strip():
        Display.print_error("Input text cannot be empty.")
        return

    run_pattern(pattern_name, text)

def run_pattern(pattern_name, text, model_name="gemini-pro-latest", save=False, strategy_name=None):
    system_prompt = PatternManager.get_system_prompt(pattern_name)
    if not system_prompt:
        Display.print_error(f"Pattern '{pattern_name}' not found or invalid.")
        return

    strategy_prompt = PatternManager.get_strategy_prompt(strategy_name)

    full_prompt = f"{system_prompt}\n\n{strategy_prompt}\n\n{text}"

    try:
        client = AIClient(model_name=model_name)
        response_chunks = client.generate_content(full_prompt, stream=True)
        
        Display.print_success(f"Running pattern '{pattern_name}'...")
        output_text = Display.stream_response(response_chunks)

        if save:
            summaries_dir = "summaries"
            os.makedirs(summaries_dir, exist_ok=True)
            filename = generate_filename(text)
            filepath = os.path.join(summaries_dir, filename)
            with open(filepath, "w") as f:
                f.write(output_text)
            Display.print_success(f"Output saved to: {filepath}")

    except Exception as e:
        Display.print_error(str(e))

def main():
    parser = argparse.ArgumentParser(description="Ideafy-Ai CLI: Ignite your ideas with Gemini.")
    parser.add_argument("pattern", nargs='?', default=None, help="The name of the pattern to use.")
    parser.add_argument("text", nargs='?', default=None, help="The input text to process.")
    parser.add_argument("--strategy", help="The name of the strategy to use.")
    parser.add_argument("--save", action="store_true", help="Save the output to a file.")
    parser.add_argument("--list-patterns", action="store_true", help="List all available patterns with descriptions.")
    parser.add_argument("--help-pattern", metavar="PATTERN", help="Show detailed information about a specific pattern.")
    parser.add_argument("--set-api-key", help="Set and save the Google API key.")
    parser.add_argument("--model", default="gemini-pro-latest", help="The Gemini model to use.")
    args = parser.parse_args()

    if args.list_patterns:
        Display.list_patterns(PatternManager.get_pattern_info())
        return

    if args.help_pattern:
        system_prompt = PatternManager.get_system_prompt(args.help_pattern)
        if system_prompt:
            Display.print_success(f"Pattern: {args.help_pattern}")
            Display.print_markdown(system_prompt)
        else:
            Display.print_error(f"Pattern '{args.help_pattern}' not found.")
        return

    if args.set_api_key:
        path = Config.set_api_key(args.set_api_key)
        Display.print_success(f"Google API key saved to {path}")
        return

    if not args.pattern:
        interactive_mode()
        return
    
    if args.pattern and not args.text:
         Display.print_error("Please provide input text when executing a specific pattern.")
         return

    run_pattern(args.pattern, args.text, args.model, args.save, args.strategy)

if __name__ == "__main__":
    main()
