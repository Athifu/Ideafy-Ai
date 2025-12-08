from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.prompt import Prompt
from rich.spinner import Spinner
from rich import print as rprint

console = Console()

class Display:
    @staticmethod
    def print_welcome():
        rprint(Panel.fit("[bold magenta]Ideafy-Ai CLI[/bold magenta]\n[dim]Ignite your ideas with Gemini[/dim]"))

    @staticmethod
    def print_error(message):
        console.print(f"[bold red]Error:[/bold red] {message}")

    @staticmethod
    def print_success(message):
        console.print(f"[bold green]Success:[/bold green] {message}")

    @staticmethod
    def print_markdown(text):
        md = Markdown(text)
        console.print(md)

    @staticmethod
    def list_patterns(pattern_info):
        """Display patterns with descriptions in a nice table format."""
        if not pattern_info:
            console.print("[yellow]No patterns found.[/yellow]")
            return

        from rich.table import Table
        
        table = Table(title="[bold cyan]Available Patterns[/bold cyan]", show_header=True, header_style="bold magenta")
        table.add_column("Pattern Name", style="green", width=30)
        table.add_column("Description", style="white")
        
        for pattern, description in pattern_info.items():
            table.add_row(pattern, description)
        
        console.print(table)

    @staticmethod
    def stream_response(chunks):
        """Streams the response from the AI."""
        text = ""
        with console.status("[bold green]Thinking...[/bold green]", spinner="dots"):
             # For the first chunk, the spinner shows.
             # We want to print continuously.
             pass
        
        # Note: Rich's live update is great, but simple printing works better for streaming text generation often.
        # Let's just print simple chunks for now to match original behavior but colorized.
        
        for chunk in chunks:
             console.print(chunk.text, end="", markup=False) # markup=False to avoid interpreting AI output as rich tags
             text += chunk.text
        print() # Newline
        return text

    @staticmethod
    def prompt_selection(options, message="Select an option:"):
        # Simple text prompt for now. 
        # For a better UI we could use questionary, but let's stick to rich's Prompt for minimal deps.
        rprint(f"[bold cyan]{message}[/bold cyan]")
        for i, option in enumerate(options, 1):
            rprint(f"{i}. {option}")
        
        choice = Prompt.ask("Enter number", choices=[str(i) for i in range(1, len(options) + 1)])
        return options[int(choice) - 1]

    @staticmethod
    def prompt_text(message="Enter text:"):
        return Prompt.ask(f"[bold cyan]{message}[/bold cyan]")
