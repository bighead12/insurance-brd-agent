from strands import tool
from typing import Dict, Any, List


@tool
def start_qa_session(project_id: str) -> Dict[str, Any]:
    """
    Start a new interactive Q&A session for requirement gathering.

    Args:
        project_id: The project ID to gather requirements for

    Returns:
        Session initialization response
    """
    return {
        "session_id": project_id,
        "status": "started",
        "message": "Q&A session started. Ask me questions about your project requirements.",
    }


@tool
def process_qa_message(message: str, context: Dict[str, Any]) -> str:
    """
    Process a Q&A message and generate a response.

    This tool is called by the agent to handle conversational requirement gathering.

    Args:
        message: User's question or input
        context: Current project context and history

    Returns:
        Response to the user
    """
    pass


@tool
def summarize_qa_session(messages: List[Dict]) -> str:
    """
    Summarize the Q&A session into key requirements.

    Args:
        messages: List of conversation messages

    Returns:
        Markdown formatted summary
    """
    summary = "# Q&A Session Summary\n\n"
    summary += "## Key Requirements Discovered\n\n"

    user_messages = [m for m in messages if m.get("role") == "user"]

    for i, msg in enumerate(user_messages, 1):
        summary += f"{i}. {msg.get('content', '')}\n"

    summary += "\n## Next Steps\n\n"
    summary += "- Review extracted requirements\n"
    summary += "- Generate BRD document\n"

    return summary
