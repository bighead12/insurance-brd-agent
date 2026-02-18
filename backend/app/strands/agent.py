from strands import Agent
from strands.models import OpenAIChatModel

from ..core.config import settings
from .prompts.system_prompt import SYSTEM_PROMPT
from . import tools


def get_model():
    """Get the configured AI model."""
    return OpenAIChatModel(
        model="gpt-4o",
        api_key=settings.AZURE_OPENAI_KEY,
        base_url=f"{settings.AZURE_OPENAI_ENDPOINT}/openai",
        api_version="2024-02-01",
    )


def create_brd_agent() -> Agent:
    """Create and configure the BRD Agent."""
    agent = Agent(
        model=get_model(),
        tools=[
            tools.read_document,
            tools.extract_requirements,
            tools.parse_meeting_notes,
            tools.fetch_confluence_page,
            tools.search_confluence,
            tools.list_confluence_spaces,
            tools.extract_stakeholders,
            tools.identify_actors,
            tools.create_stakeholder_matrix,
            tools.analyze_compliance,
            tools.check_data_privacy_requirements,
            tools.generate_compliance_matrix,
            tools.map_business_process,
            tools.create_process_flow,
            tools.compare_current_future_state,
            tools.generate_use_case,
            tools.create_use_case_template,
            tools.format_use_cases,
            tools.generate_acceptance_criteria,
            tools.format_acceptance_criteria,
            tools.validate_criteria_smart,
            tools.get_brd_template,
            tools.generate_brd,
            tools.export_brd_to_file,
            tools.start_qa_session,
            tools.process_qa_message,
            tools.summarize_qa_session,
        ],
        system_prompt=SYSTEM_PROMPT,
    )
    return agent


brd_agent = create_brd_agent()
