from strands import tool
from typing import Dict, Any, List


@tool
def extract_stakeholders(requirements_text: str) -> Dict[str, Any]:
    """
    Extract and categorize stakeholders from requirements.

    Identifies: Underwriters, Claims Adjusters, Agents, Actuaries,
    Compliance Officers, Policyholders, Brokers, IT Staff, etc.

    Args:
        requirements_text: Raw text containing requirements

    Returns:
        Dictionary with categorized stakeholders and their roles
    """
    pass


@tool
def identify_actors(use_cases: List[Dict]) -> List[Dict]:
    """
    Identify actors from use case descriptions.

    Args:
        use_cases: List of use case dictionaries

    Returns:
        List of actors with descriptions
    """
    pass


@tool
def create_stakeholder_matrix(stakeholders: List[Dict]) -> str:
    """
    Create a formatted stakeholder matrix in Markdown.

    Args:
        stakeholders: List of stakeholder dictionaries

    Returns:
        Markdown formatted stakeholder matrix
    """
    matrix = "| Stakeholder | Role | Responsibility | Impact Level |\n"
    matrix += "|-------------|------|----------------|--------------|\n"

    for s in stakeholders:
        name = s.get("name", "")
        role = s.get("role", "")
        resp = s.get("responsibility", "")
        impact = s.get("impact_level", "")
        matrix += f"| {name} | {role} | {resp} | {impact} |\n"

    return matrix
