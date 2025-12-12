#!/usr/bin/env python3
"""
FAB Financial Analysis Multi-Agent System

A production-ready system for analyzing First Abu Dhabi Bank's
financial statements with multi-hop reasoning, financial calculations,
and comprehensive insights.

Usage:
    python main.py                    # Interactive CLI
    python main.py --query "..."      # Single query
    python main.py --evaluate         # Run evaluation suite
    python main.py --info             # Show system info
"""

import argparse
import sys
import json
from pathlib import Path

from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich.table import Table

from src.fab_financial_agent.config import get_config, Config
from src.fab_financial_agent.data_loader import ensure_data_ready
from src.fab_financial_agent.agents.orchestrator import FABFinancialAgent
from src.fab_financial_agent.evaluation.runner import EvaluationRunner


console = Console()


def setup_data():
    """Ensure data is ready for use."""
    console.print("[bold blue]Checking data setup...[/bold blue]")
    
    result = ensure_data_ready(
        attached_assets_dir="attached_assets",
        target_directory="chroma_data"
    )
    
    if result.get("status") == "ready":
        console.print(f"[green]Data ready: {result.get('document_count', 'N/A')} documents[/green]")
    elif result.get("status") == "error":
        console.print(f"[red]Data setup error: {result.get('error')}[/red]")
        return False
    
    return True


def create_agent() -> FABFinancialAgent:
    """Create and configure the agent."""
    config = get_config()
    
    config.vector_db.persist_directory = "chroma_data"
    config.vector_db.collection_name = "langchain"
    
    return FABFinancialAgent(config)


def interactive_mode(agent: FABFinancialAgent):
    """Run the interactive CLI."""
    console.print(Panel.fit(
        "[bold green]FAB Financial Analysis Agent[/bold green]\n"
        "Ask questions about FAB's financial performance.\n"
        "Type 'quit' or 'exit' to exit, 'help' for commands.",
        title="Welcome"
    ))
    
    while True:
        try:
            query = console.input("\n[bold cyan]Your question:[/bold cyan] ").strip()
            
            if not query:
                continue
            
            if query.lower() in ['quit', 'exit', 'q']:
                console.print("[yellow]Goodbye![/yellow]")
                break
            
            if query.lower() == 'help':
                show_help()
                continue
            
            if query.lower() == 'info':
                show_system_info(agent)
                continue
            
            console.print("\n[dim]Analyzing...[/dim]")
            
            result = agent.query(query)
            
            console.print("\n")
            console.print(Panel(
                Markdown(result["answer"]),
                title="[bold green]Answer[/bold green]",
                border_style="green"
            ))
            
            if result.get("calculations"):
                table = Table(title="Calculations Performed")
                table.add_column("Type", style="cyan")
                table.add_column("Result", style="green")
                
                for calc in result["calculations"]:
                    table.add_row(
                        calc.get("calculation_type", "N/A"),
                        calc.get("formatted_result", "N/A")
                    )
                console.print(table)
            
            console.print(f"\n[dim]Confidence: {result['confidence']:.2f} | "
                         f"Documents: {result['documents_retrieved']} | "
                         f"Iterations: {result['iterations']}[/dim]")
            
            if result.get("uncertainty_notes"):
                for note in result["uncertainty_notes"]:
                    console.print(f"[yellow]Note: {note}[/yellow]")
                    
        except KeyboardInterrupt:
            console.print("\n[yellow]Interrupted. Goodbye![/yellow]")
            break
        except Exception as e:
            console.print(f"[red]Error: {str(e)}[/red]")


def show_help():
    """Show help information."""
    help_text = """
**Available Commands:**
- `quit` / `exit` / `q` - Exit the program
- `help` - Show this help message
- `info` - Show system information

**Example Queries:**
- What was FAB's net profit for Q4 2023?
- Calculate the year-over-year change in net profit between Q3 2023 and Q3 2024
- How has FAB's ROE trended over the last 6 quarters?
- Compare the loan-to-deposit ratio between Q4 2022 and Q4 2023
    """
    console.print(Markdown(help_text))


def show_system_info(agent: FABFinancialAgent):
    """Show system information."""
    info = agent.get_system_info()
    
    console.print("\n[bold]System Configuration:[/bold]")
    console.print(f"  LLM Provider: {info['llm_provider']}")
    console.print(f"  LLM Model: {info['llm_model']}")
    
    console.print("\n[bold]Vector Database:[/bold]")
    vdb = info['vector_db']
    console.print(f"  Collection: {vdb.get('collection_name', 'N/A')}")
    console.print(f"  Documents: {vdb.get('document_count', 'N/A')}")
    
    console.print("\n[bold]Available Sources:[/bold]")
    for source in info.get('available_sources', [])[:5]:
        console.print(f"  - {source}")
    
    console.print("\n[bold]Available Periods:[/bold]")
    for period in info.get('available_periods', [])[:10]:
        console.print(f"  - {period.get('quarter', 'N/A')} {period.get('year', 'N/A')}")


def single_query_mode(agent: FABFinancialAgent, query: str):
    """Process a single query and exit."""
    console.print(f"\n[bold]Query:[/bold] {query}\n")
    console.print("[dim]Analyzing...[/dim]\n")
    
    result = agent.query(query)
    
    console.print(Panel(
        Markdown(result["answer"]),
        title="[bold green]Answer[/bold green]",
        border_style="green"
    ))
    
    console.print(f"\n[dim]Confidence: {result['confidence']:.2f} | "
                 f"Documents: {result['documents_retrieved']}[/dim]")


def evaluation_mode():
    """Run the evaluation suite."""
    console.print("[bold blue]Starting Evaluation Suite...[/bold blue]\n")
    
    if not setup_data():
        console.print("[red]Cannot run evaluation without data.[/red]")
        return
    
    agent = create_agent()
    runner = EvaluationRunner(agent)
    
    report = runner.run_all_tests(verbose=True)
    
    runner.save_report(report, "evaluation_report.json")
    
    md_report = runner.generate_markdown_report(report)
    with open("EVALUATION_REPORT.md", "w") as f:
        f.write(md_report)
    console.print("[green]Markdown report saved to: EVALUATION_REPORT.md[/green]")


def main():
    parser = argparse.ArgumentParser(
        description="FAB Financial Analysis Multi-Agent System"
    )
    parser.add_argument(
        "--query", "-q",
        type=str,
        help="Single query to process"
    )
    parser.add_argument(
        "--evaluate", "-e",
        action="store_true",
        help="Run evaluation suite"
    )
    parser.add_argument(
        "--info", "-i",
        action="store_true",
        help="Show system information"
    )
    parser.add_argument(
        "--setup",
        action="store_true",
        help="Setup data only"
    )
    
    args = parser.parse_args()
    
    if args.setup:
        setup_data()
        return
    
    if args.evaluate:
        evaluation_mode()
        return
    
    if not setup_data():
        console.print("[red]Data setup failed. Please check attached_assets directory.[/red]")
        return
    
    agent = create_agent()
    
    if args.info:
        show_system_info(agent)
        return
    
    if args.query:
        single_query_mode(agent, args.query)
        return
    
    interactive_mode(agent)


if __name__ == "__main__":
    main()
