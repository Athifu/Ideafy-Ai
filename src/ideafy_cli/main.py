import argparse
import os
import re
import json
from datetime import datetime
from pathlib import Path
from .core.config import Config
from .core.pattern_manager import PatternManager
from .core.ai import AIClient
from .core.history import HistoryManager
from .core.template_manager import TemplateManager
from .ui.display import Display

def generate_filename(text, pattern_name):
    """Generates a safe, descriptive filename."""
    # Get current timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # Extract first few meaningful words from text
    words = re.findall(r'\w+', text)
    text_preview = "_".join(words[:4])
    
    # Sanitize
    text_preview = re.sub(r'[^a-zA-Z0-9_]', '', text_preview)
    
    # Create filename: pattern_timestamp_preview.txt
    filename = f"{pattern_name}_{timestamp}_{text_preview}.txt"
    return filename

def generate_save_path(pattern_name):
    """Generate organized save path by pattern category."""
    base_dir = os.path.expanduser("~/ideafy_outputs")
    
    # Categorize patterns
    if "analyze" in pattern_name or "review" in pattern_name:
        category = "analysis"
    elif "create" in pattern_name or "write" in pattern_name or "generate" in pattern_name:
        category = "creation"
    elif "extract" in pattern_name:
        category = "extraction"
    elif "summarize" in pattern_name or "summary" in pattern_name:
        category = "summaries"
    elif "code" in pattern_name or "coding" in pattern_name:
        category = "code"
    else:
        category = "other"
    
    # Create path: ~/ideafy_outputs/category/pattern_name/
    save_dir = os.path.join(base_dir, category, pattern_name)
    os.makedirs(save_dir, exist_ok=True)
    
    return save_dir

def batch_process_files(pattern_name, files, model_name="gemini-pro-latest", strategy_name=None):
    """Process multiple files with the same pattern."""
    from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn, TimeElapsedColumn
    from rich.console import Console
    
    console = Console()
    results = []
    
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
        TimeElapsedColumn()
    ) as progress:
        task = progress.add_task(f"[cyan]Processing {len(files)} files...", total=len(files))
        
        for file_path in files:
            try:
                # Read file
                with open(file_path, 'r', encoding='utf-8') as f:
                    text = f.read()
                
                progress.update(task, description=f"[cyan]Processing: {os.path.basename(file_path)}")
                
                # Process with pattern
                success = run_pattern(pattern_name, text, model_name, save=True, strategy_name=strategy_name, output_format="markdown")
                results.append((file_path, success))
                
                progress.advance(task)
            except Exception as e:
                Display.print_error(f"Failed to process {file_path}: {str(e)}")
                results.append((file_path, False))
                progress.advance(task)
    
    # Summary
    successful = sum(1 for _, success in results if success)
    Display.print_success(f"Batch processing complete: {successful}/{len(files)} successful")
    
    return results

def run_template(template_id, text, model_name="gemini-pro-latest"):
    """Run a template workflow."""
    template_mgr = TemplateManager()
    template = template_mgr.get_template(template_id)
    
    if not template:
        Display.print_error(f"Template '{template_id}' not found.")
        return False
    
    Display.print_success(f"🎯 Running template: {template.get('name', template_id)}")
    Display.print_success(f"Steps: {len(template['steps'])}")
    print()
    
    all_outputs = []
    
    for idx, step in enumerate(template['steps'], 1):
        pattern = step['pattern']
        description = step.get('description', pattern)
        
        Display.print_success(f"Step {idx}/{len(template['steps'])}: {description}")
        
        # For first step, use original text. For subsequent steps, use previous output
        input_text = text if idx == 1 else all_outputs[-1]
        
        success = run_pattern(pattern, input_text, model_name, save=True, strategy_name=None, output_format="markdown")
        
        if not success:
            Display.print_error(f"Template workflow stopped at step {idx}")
            return False
        
        print("\n" + "="*80 + "\n")
    
    Display.print_success(f"✅ Template workflow '{template_id}' completed successfully!")
    return True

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

def run_pattern(pattern_name, text, model_name="gemini-pro-latest", save=False, strategy_name=None, output_format="markdown"):
    system_prompt = PatternManager.get_system_prompt(pattern_name)
    if not system_prompt:
        Display.print_error(f"Pattern '{pattern_name}' not found or invalid.")
        return False

    strategy_prompt = PatternManager.get_strategy_prompt(strategy_name)
    full_prompt = f"{system_prompt}\n\n{strategy_prompt}\n\n{text}"

    try:
        client = AIClient(model_name=model_name)
        response_chunks = client.generate_content(full_prompt, stream=True)
        
        Display.print_success(f"Running pattern '{pattern_name}'...")
        output_text = Display.stream_response(response_chunks)

        # Handle output formatting
        if output_format == "json":
            # Try to parse as JSON, otherwise wrap it
            try:
                json_output = json.loads(output_text)
                print(json.dumps(json_output, indent=2))
            except:
                print(json.dumps({"output": output_text}, indent=2))
        elif output_format == "plain":
            # Strip markdown formatting (basic)
            plain_text = output_text.replace('**', '').replace('*', '').replace('#', '')
            print(plain_text)
        # Default is markdown (already displayed by stream_response)

        # Copy to clipboard if requested
        if output_format == "clipboard":
            try:
                import pyperclip
                pyperclip.copy(output_text)
                Display.print_success("Output copied to clipboard!")
            except ImportError:
                Display.print_error("pyperclip not installed. Run: pip install pyperclip")

        if save:
            save_dir = generate_save_path(pattern_name)
            filename = generate_filename(text, pattern_name)
            filepath = os.path.join(save_dir, filename)
            
            with open(filepath, "w") as f:
                f.write(output_text)
            
            # Also save metadata
            metadata_file = filepath.replace(".txt", "_meta.json")
            metadata = {
                "pattern": pattern_name,
                "strategy": strategy_name,
                "model": model_name,
                "timestamp": datetime.now().isoformat(),
                "input_preview": text[:200]
            }
            with open(metadata_file, "w") as f:
                json.dumps(metadata, f, indent=2)
            
            Display.print_success(f"Output saved to: {filepath}")
            Display.print_success(f"Location: {save_dir}")


        # Add to history
        history = HistoryManager()
        history.add_history(pattern_name, text, strategy_name, model_name, success=True)
        
        return True

    except Exception as e:
        Display.print_error(str(e))
        # Add failed execution to history
        history = HistoryManager()
        history.add_history(pattern_name, text, strategy_name, model_name, success=False)
        return False

def main():
    parser = argparse.ArgumentParser(
        description="Ideafy-Ai CLI v3.0: Your AI-powered productivity companion",
        epilog="Examples:\n  ideafy summarize \"text...\"\n  ideafy --search code\n  ideafy --history"
    )
    
    # Positional arguments
    parser.add_argument("pattern", nargs='?', default=None, help="The name of the pattern to use.")
    parser.add_argument("text", nargs='?', default=None, help="The input text to process.")
    
    # Pattern options
    parser.add_argument("--strategy", help="The name of the strategy to use.")
    parser.add_argument("--model", default="gemini-pro-latest", help="The Gemini model to use.")
    
    # Output options
    parser.add_argument("--save", action="store_true", help="Save the output to a file.")
    parser.add_argument("--format", choices=["markdown", "json", "plain", "clipboard"], 
                        default="markdown", help="Output format (default: markdown).")
    
    # Discovery & Information
    parser.add_argument("--list-patterns", action="store_true", help="List all available patterns with descriptions.")
    parser.add_argument("--help-pattern", metavar="PATTERN", help="Show detailed information about a specific pattern.")
    parser.add_argument("--search", metavar="QUERY", help="Search patterns by name or description.")
    
    # History & Favorites
    parser.add_argument("--history", action="store_true", help="Show command history.")
    parser.add_argument("--favorites", action="store_true", help="Show favorite patterns.")
    parser.add_argument("--stats", action="store_true", help="Show usage statistics.")
    parser.add_argument("--quick", type=int, metavar="N", help="Re-run the Nth most recent command.")
    parser.add_argument("--add-favorite", metavar="PATTERN", help="Add a pattern to favorites.")
    parser.add_argument("--remove-favorite", metavar="PATTERN", help="Remove a pattern from favorites.")
    
    # Batch Processing & Templates
    parser.add_argument("--batch", nargs='+', metavar="FILE", help="Process multiple files with the same pattern.")
    parser.add_argument("--list-templates", action="store_true", help="List available workflow templates.")
    parser.add_argument("--template", metavar="TEMPLATE_ID", help="Run a workflow template.")
    
    # Configuration
    parser.add_argument("--set-api-key", help="Set and save the Google API key.")

    
    args = parser.parse_args()
    
    # Handle information commands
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

    if args.search:
        results = PatternManager.search_patterns(args.search)
        Display.show_search_results(results)
        return
    
    # Handle history & favorites commands
    if args.history:
        history = HistoryManager()
        Display.show_history(history.get_history())
        return
    
    if args.favorites:
        history = HistoryManager()
        Display.show_favorites(history.get_favorites())
        return
    
    if args.stats:
        history = HistoryManager()
        Display.show_statistics(history.get_statistics())
        return
    
    if args.add_favorite:
        history = HistoryManager()
        if history.add_favorite(args.add_favorite):
            Display.print_success(f"Added '{args.add_favorite}' to favorites!")
        else:
            Display.print_error(f"'{args.add_favorite}' is already a favorite.")
        return
    
    if args.remove_favorite:
        history = HistoryManager()
        if history.remove_favorite(args.remove_favorite):
            Display.print_success(f"Removed '{args.remove_favorite}' from favorites.")
        else:
            Display.print_error(f"'{args.remove_favorite}' is not in favorites.")
        return
    
    if args.quick:
        history = HistoryManager()
        cmd = history.get_quick_command(args.quick)
        if cmd:
            _, pattern, input_preview, strategy, model, _, _ = cmd
            Display.print_success(f"Re-running: {pattern}")
            # Note: We only have preview, not full text. This is a limitation.
            # In production, we'd store full text or ask user to confirm.
            run_pattern(pattern, input_preview, model, args.save, strategy, args.format)
        else:
            Display.print_error(f"No command #{args.quick} in history.")
        return
    
    # Handle batch processing & templates
    if args.list_templates:
        template_mgr = TemplateManager()
        Display.show_templates(template_mgr.list_templates())
        return
    
    if args.template:
        if not args.text:
            Display.print_error("Please provide input text for the template workflow.")
            return
        run_template(args.template, args.text, args.model)
        return
    
    if args.batch:
        if not args.pattern:
            Display.print_error("Please specify a pattern for batch processing: ideafy PATTERN --batch file1.txt file2.txt")
            return
        batch_process_files(args.pattern, args.batch, args.model, args.strategy)
        return
    
    # Handle configuration
    if args.set_api_key:
        path = Config.set_api_key(args.set_api_key)
        Display.print_success(f"Google API key saved to {path}")
        return

    # Handle pattern execution
    if not args.pattern:
        interactive_mode()
        return
    
    if args.pattern and not args.text:
         Display.print_error("Please provide input text when executing a specific pattern.")
         return

    run_pattern(args.pattern, args.text, args.model, args.save, args.strategy, args.format)

if __name__ == "__main__":
    main()
