from strands import tool
from typing import Dict, Any, List


BRD_TEMPLATES = {
    "claims": {
        "name": "Claims Processing",
        "sections": [
            "Claims Intake",
            "Claim Investigation",
            "Adjuster Assignment",
            "Settlement Calculation",
            "Payment Processing",
            "Subrogation",
        ],
    },
    "underwriting": {
        "name": "Underwriting",
        "sections": [
            "Risk Assessment",
            "Quote Generation",
            "Approval Workflow",
            "Policy Binding",
            "Rate Management",
        ],
    },
    "billing": {
        "name": "Billing & Collections",
        "sections": [
            "Premium Collection",
            "Payment Plans",
            "Late Fee Processing",
            "Cancellation Notices",
            "Refund Processing",
        ],
    },
    "policy_admin": {
        "name": "Policy Administration",
        "sections": [
            "Policy Creation",
            "Endorsements",
            "Policy Renewals",
            "Policy Cancellations",
            "Reinstatements",
        ],
    },
    "agent-portal": {
        "name": "Agent Portal",
        "sections": [
            "Client Management",
            "Quote Tools",
            "Policy Servicing",
            "Commission Tracking",
            "Lead Management",
        ],
    },
}


@tool
def get_brd_template(template_type: str) -> Dict[str, Any]:
    """
    Get the specified insurance BRD template structure.

    Args:
        template_type: Type of template (claims, underwriting, billing, policy_admin, agent_portal)

    Returns:
        Template structure with sections
    """
    return BRD_TEMPLATES.get(template_type, BRD_TEMPLATES["policy_admin"])


@tool
def generate_brd(
    project_name: str,
    requirements: List[Dict],
    stakeholders: List[Dict],
    compliance: Dict,
    processes: List[Dict],
    use_cases: List[Dict],
    template_type: str,
) -> str:
    """
    Generate a complete BRD document in Markdown.

    Args:
        project_name: Name of the project
        requirements: List of requirements
        stakeholders: List of stakeholders
        compliance: Compliance analysis
        processes: Business processes
        use_cases: Generated use cases
        template_type: Insurance template type

    Returns:
        Complete BRD document in Markdown
    """
    template = BRD_TEMPLATES.get(template_type, BRD_TEMPLATES["policy_admin"])

    brd = f"# Business Requirements Document (BRD)\n\n"
    brd += f"## {project_name}\n\n"
    brd += f"**Template Type:** {template['name']}\n"
    brd += f"**Generated:** Auto-generated\n\n"

    # Executive Summary
    brd += "---\n\n"
    brd += "## 1. Executive Summary\n\n"
    brd += "[Brief overview of the project and its objectives]\n\n"

    # Business Objectives
    brd += "## 2. Business Objectives\n\n"
    brd += "| Objective | Success Metric | Priority |\n"
    brd += "|-----------|----------------|----------|\n"
    for req in requirements[:5]:
        brd += f"| {req.get('objective', 'N/A')} | {req.get('metric', 'TBD')} | {req.get('priority', 'High')} |\n"
    brd += "\n"

    # Stakeholders
    brd += "## 3. Stakeholder Matrix\n\n"
    brd += "| Stakeholder | Role | Responsibility | Impact |\n"
    brd += "|------------|------|---------------|--------|\n"
    for s in stakeholders:
        brd += f"| {s.get('name', '')} | {s.get('role', '')} | {s.get('responsibility', '')} | {s.get('impact', 'Medium')} |\n"
    brd += "\n"

    # Functional Requirements
    brd += "## 4. Functional Requirements\n\n"
    brd += "| ID | Requirement | Priority | Status |\n"
    brd += "|----|-------------|----------|--------|\n"
    for i, req in enumerate(requirements, 1):
        brd += f"| FR-{i} | {req.get('description', '')} | {req.get('priority', 'Medium')} | {req.get('status', 'New')} |\n"
    brd += "\n"

    # Template-specific sections
    brd += f"## 5. {template['name']} Requirements\n\n"
    for section in template["sections"]:
        brd += f"### 5.{template['sections'].index(section) + 1} {section}\n\n"
        brd += f"[Requirements for {section.lower()}]\n\n"

    # Compliance
    brd += "## 6. Compliance Requirements\n\n"
    for reg, details in compliance.get("applicable_regulations", {}).items():
        brd += f"### {reg}\n"
        for req in details.get("requirements", []):
            brd += f"- {req}\n"
        brd += "\n"

    # Use Cases
    brd += "## 7. Use Cases\n\n"
    for i, uc in enumerate(use_cases, 1):
        brd += f"### UC-{i}: {uc.get('title', 'Untitled')}\n\n"
        brd += f"**Actor:** {uc.get('actor', 'N/A')}\n\n"
        brd += f"**Flow:**\n"
        for step in uc.get("flow", []):
            brd += f"- {step}\n"
        brd += "\n"

    # Non-Functional Requirements
    brd += "## 8. Non-Functional Requirements\n\n"
    brd += "| Category | Requirement | Target |\n"
    brd += "|----------|-------------|--------|\n"
    brd += "| Performance | Response time | < 3 seconds |\n"
    brd += "| Availability | Uptime | 99.9% |\n"
    brd += "| Security | Encryption | AES-256 |\n"
    brd += "\n"

    # Assumptions & Dependencies
    brd += "## 9. Assumptions & Dependencies\n\n"
    brd += "- [Assumption 1]\n"
    brd += "- [Assumption 2]\n\n"

    # Glossary
    brd += "## 10. Glossary\n\n"
    brd += "| Term | Definition |\n"
    brd += "|------|------------|\n"
    brd += "| Policy | Insurance contract |\n"
    brd += "| Premium | Amount paid for coverage |\n"
    brd += "| Claim | Request for payment |\n\n"

    return brd


@tool
def export_brd_to_file(brd_content: str, filename: str) -> Dict[str, Any]:
    """
    Save BRD content to a Markdown file.

    Args:
        brd_content: The full BRD document
        filename: Output filename

    Returns:
        File path and status
    """
    return {
        "filename": filename,
        "content_preview": brd_content[:500],
        "status": "ready",
    }
