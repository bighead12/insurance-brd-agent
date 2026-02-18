from strands import tool
from typing import Dict, Any, List


@tool
def generate_acceptance_criteria(requirement: Dict) -> List[str]:
    """
    Generate SMART acceptance criteria for a requirement.
    """
    pass


@tool
def format_acceptance_criteria(criteria: List[Dict]) -> str:
    output = "| ID | Criterion | Test Scenario | Priority |\n"
    output += "|----|-----------|---------------|----------|\n"

    for criterion in criteria:
        c_id = criterion.get("id", "")
        desc = criterion.get("description", "")
        test = criterion.get("test_scenario", "")
        priority = criterion.get("priority", "Medium")
        output += f"| {c_id} | {desc} | {test} | {priority} |\n"

    return output


@tool
def validate_criteria_smart(criteria: List[str]) -> Dict[str, Any]:
    results = []

    for criterion in criteria:
        is_smart = True
        issues = []

        if len(criterion) < 20:
            is_smart = False
            issues.append("Too vague")

        measurable_words = ["verify", "confirm", "ensure", "complete", "display"]
        if not any(word in criterion.lower() for word in measurable_words):
            issues.append("Not measurable")

        results.append({"criterion": criterion, "is_smart": is_smart, "issues": issues})

    return {"validation_results": results}
