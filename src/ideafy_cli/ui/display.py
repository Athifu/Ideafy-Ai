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
    def stream_response(chunks, show_tokens=True):
        """Streams the response from the AI with optional token counting."""
        text = ""
        token_count = 0
        
        for chunk in chunks:
            chunk_text = chunk.text
            console.print(chunk_text, end="", markup=False)
            text += chunk_text
            # Rough token estimate (4 chars ≈ 1 token)
            token_count += len(chunk_text) // 4
        
        print()  # Newline
        
        if show_tokens:
            console.print(f"\n[dim]📊 Estimated tokens: ~{token_count}[/dim]")
        
        return text

    @staticmethod
    def prompt_selection(options, message="Select an option:"):
        rprint(f"[bold cyan]{message}[/bold cyan]")
        for i, option in enumerate(options, 1):
            rprint(f"{i}. {option}")
        
        choice = Prompt.ask("Enter number", choices=[str(i) for i in range(1, len(options) + 1)])
        return options[int(choice) - 1]

    @staticmethod
    def prompt_text(message="Enter text:"):
        return Prompt.ask(f"[bold cyan]{message}[/bold cyan]")
    
    @staticmethod
    def show_history(history_entries):
        """Display command history."""
        if not history_entries:
            console.print("[yellow]No history found.[/yellow]")
            return
        
        from rich.table import Table
        
        table = Table(title="[bold cyan]Command History[/bold cyan]", show_header=True, header_style="bold magenta")
        table.add_column("#", style="cyan", width=4)
        table.add_column("Pattern", style="green", width=25)
        table.add_column("Input Preview", style="white", width=35)
        table.add_column("Strategy", style="yellow", width=12)
        table.add_column("Time", style="dim", width=16)
        
        for idx, (id, pattern, input_preview, strategy, model, timestamp, success) in enumerate(history_entries, 1):
            status_icon = "✓" if success else "✗"
            strategy_display = strategy or "-"
            time_display = timestamp.split()[1].split('.')[0] if ' ' in timestamp else timestamp
            table.add_row(
                str(idx),
                f"{status_icon} {pattern}",
                input_preview or "-",
                strategy_display,
                time_display
            )
        
        console.print(table)
        console.print("\n[dim]💡 Use [bold]--quick N[/bold] to repeat the Nth command[/dim]")
    
    @staticmethod
    def show_favorites(favorites):
        """Display favorite patterns."""
        if not favorites:
            console.print("[yellow]No favorites yet.[/yellow]")
            console.print("[dim]💡 Use [bold]--add-favorite PATTERN[/bold] to add favorites[/dim]")
            return
        
        from rich.table import Table
        
        table = Table(title="[bold cyan]⭐ Favorite Patterns[/bold cyan]", show_header=True, header_style="bold magenta")
        table.add_column("Pattern", style="green", width=30)
        table.add_column("Added", style="dim", width=20)
        
        for pattern, added_at in favorites:
            table.add_row(pattern, added_at.split()[0] if ' ' in added_at else added_at)
        
        console.print(table)
    
    @staticmethod
    def show_search_results(results):
        """Display pattern search results."""
        if not results:
            console.print("[yellow]No patterns found matching your search.[/yellow]")
            return
        
        from rich.table import Table
        
        table = Table(title="[bold cyan]🔍 Search Results[/bold cyan]", show_header=True, header_style="bold magenta")
        table.add_column("Pattern Name", style="green", width=30)
        table.add_column("Description", style="white")
        
        for pattern, description in results:
            table.add_row(pattern, description)
        
        console.print(table)
        console.print(f"\n[dim]Found {len(results)} pattern(s)[/dim]")
    
    @staticmethod
    def show_statistics(stats):
        """Display usage statistics."""
        from rich.panel import Panel
        from rich.table import Table
        
        # Most used patterns table
        if stats['most_used']:
            table = Table(title="[bold cyan]📊 Most Used Patterns[/bold cyan]", show_header=True, header_style="bold magenta")
            table.add_column("Pattern", style="green", width=30)
            table.add_column("Uses", style="cyan", width=10, justify="right")
            
            for pattern, count in stats['most_used']:
                table.add_row(pattern, str(count))
            
            console.print(table)
        
        # Summary stats
        summary = f"""[bold cyan]Total Executions:[/bold cyan] {stats['total_executions']}
[bold cyan]Success Rate:[/bold cyan] {stats['success_rate']}%"""
        
        console.print(Panel(summary, title="[bold]Overall Statistics[/bold]", border_style="cyan"))
    
    @staticmethod
    def show_templates(templates):
        """Display available templates."""
        if not templates:
            console.print("[yellow]No templates available.[/yellow]")
            return
        
        from rich.table import Table
        
        table = Table(title="[bold cyan]🎯 Workflow Templates[/bold cyan]", show_header=True, header_style="bold magenta")
        table.add_column("Template ID", style="green", width=20)
        table.add_column("Name", style="cyan", width=25)
        table.add_column("Description", style="white")
        
        for template_id, name, description in templates:
            table.add_row(template_id, name, description)
        
        console.print(table)
        console.print("\n[dim]💡 Use [bold]--template ID[/bold] to run a template workflow[/dim]")
    
    @staticmethod
    def show_batch_progress(files, pattern_name):
        """Show progress bar for batch processing."""
        from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn, TimeElapsedColumn
        
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
            TimeElapsedColumn(),
            console=console
        ) as progress:
            task = progress.add_task(f"[cyan]Processing {len(files)} files with {pattern_name}...", total=len(files))
            
            results = []
            for file in files:
                progress.update(task, description=f"[cyan]Processing: {os.path.basename(file)}")
                # This will be called from main.py with actual processing
                yield file
                progress.advance(task)
            
        return results
