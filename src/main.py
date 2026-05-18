import json
import os
import yaml
import click
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from src.pipeline import run_pipeline, run_single_stage

console = Console()


def load_spec(spec_path):
    """Load a workflow specification from a YAML file."""
    with open(spec_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


@click.group()
def cli():
    """AgentFlow — 多 Agent 编排框架流水线"""
    pass


@cli.command()
@click.option("--input", "-i", "input_file", required=True, help="工作流规格文件路径 (YAML)")
def design(input_file):
    """设计 Agent 角色与能力"""
    console.print(Panel("[bold cyan]AgentFlow — Agent 角色设计[/bold cyan]", border_style="cyan"))
    spec = load_spec(input_file)
    result = run_single_stage("design", spec)
    _print_result_table("角色设计", result)
    console.print(Panel("[bold green]角色设计完成[/bold green]", border_style="green"))


@cli.command()
@click.option("--input", "-i", "input_file", required=True, help="工作流规格文件路径 (YAML)")
def build(input_file):
    """构建多 Agent 工作流"""
    console.print(Panel("[bold cyan]AgentFlow — 工作流构建[/bold cyan]", border_style="cyan"))
    spec = load_spec(input_file)
    result = run_single_stage("build", spec)
    _print_result_table("工作流构建", result)
    console.print(Panel("[bold green]工作流构建完成[/bold green]", border_style="green"))


@cli.command()
@click.option("--input", "-i", "input_file", required=True, help="工作流规格文件路径 (YAML)")
def execute(input_file):
    """执行 Agent 工作流"""
    console.print(Panel("[bold cyan]AgentFlow — 工作流执行[/bold cyan]", border_style="cyan"))
    spec = load_spec(input_file)
    result = run_single_stage("execute", spec)
    _print_result_table("工作流执行", result)
    console.print(Panel("[bold green]工作流执行完成[/bold green]", border_style="green"))


@cli.command()
@click.option("--input", "-i", "input_file", required=True, help="工作流规格文件路径 (YAML)")
def monitor(input_file):
    """监控 Agent 性能"""
    console.print(Panel("[bold cyan]AgentFlow — 性能监控[/bold cyan]", border_style="cyan"))
    spec = load_spec(input_file)
    result = run_single_stage("monitor", spec)
    _print_result_table("性能监控", result)
    console.print(Panel("[bold green]性能监控完成[/bold green]", border_style="green"))


@cli.command()
@click.option("--input", "-i", "input_file", required=True, help="工作流规格文件路径 (YAML)")
@click.option("--output", "-o", "output_file", default=None, help="输出报告文件路径 (JSON)")
def run(input_file, output_file):
    """运行完整编排流水线（设计 -> 构建 -> 执行 -> 监控）"""
    console.print(Panel("[bold cyan]AgentFlow — 完整编排流水线[/bold cyan]", border_style="cyan"))
    spec = load_spec(input_file)
    result = run_pipeline(spec)

    if output_file:
        os.makedirs(os.path.dirname(output_file) or ".", exist_ok=True)
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        console.print(f"\n[bold green]报告已保存至: {output_file}[/bold green]")


def _print_result_table(title, data):
    """Print a result dictionary as a rich table."""
    if not isinstance(data, dict):
        console.print(f"[dim]{data}[/dim]")
        return
    table = Table(title=title, border_style="cyan")
    table.add_column("字段", style="bold cyan", max_width=30)
    table.add_column("值", style="magenta", max_width=80)
    for k, v in data.items():
        if isinstance(v, (dict, list)):
            v_str = json.dumps(v, ensure_ascii=False, indent=None)[:150]
        else:
            v_str = str(v)
        table.add_row(k, v_str)
    console.print(table)


if __name__ == "__main__":
    cli()
