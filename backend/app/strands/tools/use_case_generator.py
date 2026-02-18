from strands import tool
from typing import Dict, Any, List


@tool
def generate_use_case(requirement: Dict) -> Dict[str, Any]:
    """
    Generate a standardized use case from a requirement.

    Args:
        requirement: Requirement dictionary with details

    Returns:
        Complete use case with actors, preconditions, flows, postconditions
    """
    pass


@tool
def create_use_case_template() -> str:
    """
    Get the standard use case template.

    Returns:
        Markdown formatted use case template
    """
    template = """## Use Case: [Use Case Name]

### ID
UC-[Number]

### Actor(s)
- Primary: [Actor]
- Secondary: [Actor]

### Preconditions
1. [Precondition 1]
2. [Precondition 2]

### Basic Flow
1. [Step 1]
2. [Step 2]
3. [Step 3]

### Alternative Flows
- [Alternative flow description]

### Postconditions
1. [Postcondition 1]
2. [Postcondition 2]

### Business Rules
- [Rule 1]
- [Rule 2]

### Notes
[Any additional notes]
"""
    return template


@tool
def format_use_cases(use_cases: List[Dict]) -> str:
    """
    Format multiple use cases into Markdown.

    Args:
        use_cases: List of use case dictionaries

    Returns:
        Markdown formatted use cases section
    """
    output = "# Use Cases\n\n"

    for i, uc in enumerate(use_cases, 1):
        output += f"## UC-{i}: {uc.get('title', 'Untitled')}\n\n"
        output += f"**Actor(s):** {', '.join(uc.get('actors', []))}\n\n"
        output += f"**Preconditions:**\n"
        for pre in uc.get("preconditions", []):
            output += f"- {pre}\n"
        output += f"\n**Basic Flow:**\n"
        for step in uc.get("flow", []):
            output += f"{step.get('step')}. {step.get('description')}\n"
        output += f"\n**Postconditions:**\n"
        for post in uc.get("postconditions", []):
            output += f"- {post}\n"
        output += "\n---\n\n"

    return output
