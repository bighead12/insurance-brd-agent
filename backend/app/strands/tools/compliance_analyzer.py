from strands import tool
from typing import Dict, Any, List


INSURANCE_REGULATIONS = {
    "HIPAA": {
        "applies_to": ["health"],
        "requirements": [
            "PHI protection and encryption",
            "Access controls and audit trails",
            "Business Associate Agreements",
            "Patient consent management",
            "Data breach notification procedures",
        ],
    },
    "NAIC": {
        "applies_to": ["property_casualty", "life", "health"],
        "requirements": [
            "Rate filing requirements",
            "Policy form disclosure",
            "Market conduct examinations",
            "Consumer protection standards",
        ],
    },
    "PCI-DSS": {
        "applies_to": ["property_casualty", "life", "health", "commercial"],
        "requirements": [
            "Payment card data encryption",
            "Network security controls",
            "Regular vulnerability scanning",
            "Access control measures",
            "Logging and monitoring",
        ],
    },
    "STATE_REGULATIONS": {
        "applies_to": ["property_casualty", "life", "health", "commercial"],
        "requirements": [
            "State-specific licensing requirements",
            "Premium tax compliance",
            "Policy cancellation notice periods",
            "Claim settlement timelines",
        ],
    },
    "SOX": {
        "applies_to": ["commercial"],
        "requirements": [
            "Financial reporting controls",
            "Audit trail for transactions",
            "Data retention policies",
        ],
    },
}


@tool
def analyze_compliance(requirements_text: str, insurance_type: str) -> Dict[str, Any]:
    """
    Analyze requirements for regulatory compliance.

    Identifies: HIPAA, NAIC, PCI-DSS, state regulations, SOX

    Args:
        requirements_text: Raw text containing requirements
        insurance_type: Type of insurance (property_casualty, life, health, commercial)

    Returns:
        Dictionary with compliance requirements and gaps
    """
    applicable_regs = {}

    for reg, details in INSURANCE_REGULATIONS.items():
        if insurance_type in details["applies_to"]:
            applicable_regs[reg] = details

    return {
        "insurance_type": insurance_type,
        "applicable_regulations": applicable_regs,
        "flagged_requirements": [],
        "compliance_gaps": [],
    }


@tool
def check_data_privacy_requirements(requirements: List[Dict]) -> Dict[str, Any]:
    """
    Check for data privacy and protection requirements.

    Args:
        requirements: List of requirement dictionaries

    Returns:
        Privacy requirements analysis
    """
    pass


@tool
def generate_compliance_matrix(requirements: List[Dict], regulations: Dict) -> str:
    """
    Generate a compliance requirements matrix in Markdown.

    Args:
        requirements: List of requirements
        regulations: Applicable regulations

    Returns:
        Markdown formatted compliance matrix
    """
    matrix = "| Requirement | Regulation | Status | Notes |\n"
    matrix += "|-------------|------------|--------|-------|\n"

    for req in requirements:
        req_id = req.get("id", "N/A")
        reg = req.get("regulation", "General")
        status = req.get("compliance_status", "Pending")
        notes = req.get("notes", "")
        matrix += f"| {req_id} | {reg} | {status} | {notes} |\n"

    return matrix
