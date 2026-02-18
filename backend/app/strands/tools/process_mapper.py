from strands import tool
from typing import Dict, Any, List


@tool
def map_business_process(process_description: str) -> Dict[str, Any]:
    """
    Map business process from description.

    Identifies: Inputs, Outputs, Activities, Decisions, Roles

    Args:
        process_description: Description of the business process

    Returns:
        Structured process map
    """
    pass


@tool
def create_process_flow(process_steps: List[Dict]) -> str:
    """
    Create a visual process flow diagram in Mermaid format.

    Args:
        process_steps: List of process steps with details

    Returns:
        Mermaid flowchart code
    """
    flow = "graph TD\n"

    for i, step in enumerate(process_steps):
        step_id = f"step{i + 1}"
        label = step.get("name", f"Step {i + 1}")
        flow += f'    {step_id}["{label}"]\n'

        # Add connections
        if step.get("next"):
            if isinstance(step["next"], list):
                for next_step in step["next"]:
                    flow += f"    {step_id} --> step{next_step}\n"
            else:
                flow += f"    {step_id} --> step{step['next']}\n"

        # Add decision points
        if step.get("type") == "decision":
            flow = flow.replace(f'{step_id}["{label}"]', f"{step_id}{{{label}}}")

        # Add end points
        if step.get("type") == "end":
            flow = flow.replace(f'{step_id}["{label}"]', f"{step_id}([{label}])")

    return flow


@tool
def compare_current_future_state(current_process: Dict, future_process: Dict) -> str:
    """
    Compare current and future state processes.

    Args:
        current_process: Current state process details
        future_process: Future state process details

    Returns:
        Markdown formatted comparison
    """
    comparison = "## Current vs Future State Analysis\n\n"
    comparison += "| Aspect | Current State | Future State | Gap |\n"
    comparison += "|--------|---------------|--------------|-----|\n"

    aspects = current_process.keys()
    for aspect in aspects:
        current = current_process.get(aspect, "")
        future = future_process.get(aspect, "")
        gap = "Yes" if current != future else "No"
        comparison += f"| {aspect} | {current} | {future} | {gap} |\n"

    return comparison
