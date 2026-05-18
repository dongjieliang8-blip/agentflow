import json
import time
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from src.agents.agent_designer import AgentDesignerAgent
from src.agents.workflow_builder import WorkflowBuilderAgent
from src.agents.executor import ExecutorAgent
from src.agents.monitor import MonitorAgent

console = Console()


def run_single_stage(stage, spec):
    """Run a single stage of the pipeline."""
    if stage == "design":
        agent = AgentDesignerAgent()
        return agent.analyze(spec)
    elif stage == "build":
        agent = WorkflowBuilderAgent()
        return agent.analyze(spec)
    elif stage == "execute":
        agent = ExecutorAgent()
        return agent.analyze(spec)
    elif stage == "monitor":
        agent = MonitorAgent()
        return agent.analyze(spec)
    else:
        raise ValueError(f"Unknown stage: {stage}")


def run_pipeline(spec):
    """Run the full AgentFlow orchestration pipeline across 4 stages."""
    t0 = time.time()

    console.print(Panel("[bold cyan]AgentFlow — 多 Agent 编排框架流水线[/bold cyan]", border_style="cyan"))

    # Stage 1: Agent Designer
    console.print("\n[bold green]▶ 阶段一: Agent Designer Agent — 角色设计与能力定义[/bold green]")
    designer = AgentDesignerAgent()
    agent_design = designer.analyze(spec)
    _print_dict_table("角色设计", agent_design)
    console.print("[green]  ✓ 角色设计完成[/green]")

    # Stage 2: Workflow Builder
    console.print("\n[bold yellow]▶ 阶段二: Workflow Builder Agent — 工作流构建[/bold yellow]")
    builder = WorkflowBuilderAgent()
    workflow = builder.analyze(spec, agent_design)
    _print_dict_table("工作流构建", workflow)
    console.print("[yellow]  ✓ 工作流构建完成[/yellow]")

    # Stage 3: Executor
    console.print("\n[bold magenta]▶ 阶段三: Executor Agent — 工作流执行[/bold magenta]")
    executor = ExecutorAgent()
    execution = executor.analyze(spec, agent_design, workflow)
    _print_dict_table("执行结果", execution)
    console.print("[magenta]  ✓ 工作流执行完成[/magenta]")

    # Stage 4: Monitor
    console.print("\n[bold blue]▶ 阶段四: Monitor Agent — 性能监控与优化[/bold blue]")
    monitor = MonitorAgent()
    monitoring = monitor.analyze(spec, agent_design, workflow, execution)
    _print_dict_table("监控报告", monitoring)
    console.print("[blue]  ✓ 性能监控完成[/blue]")

    elapsed = time.time() - t0
    total_agents = len(agent_design.get("agents", []))
    total_steps = len(workflow.get("workflow", {}).get("steps", []))

    console.print(Panel(
        f"[bold]流水线执行完成[/bold]\n"
        f"总耗时: {elapsed:.1f}s\n"
        f"Agent 数量: {total_agents}\n"
        f"工作流步骤: {total_steps}\n"
        f"状态: 成功",
        border_style="green"
    ))

    return {
        "agent_design": agent_design,
        "workflow": workflow,
        "execution": execution,
        "monitoring": monitoring
    }


def _print_dict_table(title, data):
    """Print a dictionary as a rich table."""
    if not isinstance(data, dict):
        console.print(f"[dim]{data}[/dim]")
        return
    table = Table(title=title)
    table.add_column("字段", style="cyan", max_width=30)
    table.add_column("值", style="magenta", max_width=80)
    for k, v in data.items():
        if isinstance(v, (dict, list)):
            v_str = json.dumps(v, ensure_ascii=False, indent=None)[:150]
        else:
            v_str = str(v)
        table.add_row(k, v_str)
    console.print(table)
