from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AiUseCaseContactSearchSummaryAiAgentInfo(str, Enum):
    """The use case or scenario for which the AI agent is involved in the contact. Valid values are AgentAssistance and
    SelfService."""

    AGENT_ASSISTANCE = "AgentAssistance"
    SELF_SERVICE = "SelfService"

    __str__ = str.__str__


AiUseCaseContactSearchSummaryAiAgentInfoOrStr: TypeAlias = Annotated[
    AiUseCaseContactSearchSummaryAiAgentInfo | str, open_enum_validator(AiUseCaseContactSearchSummaryAiAgentInfo)
]
