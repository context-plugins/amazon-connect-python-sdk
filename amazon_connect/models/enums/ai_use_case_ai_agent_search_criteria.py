from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AiUseCaseAiAgentSearchCriteria(str, Enum):
    """The use case or scenario for which the AI agent is involved in the contact."""

    AGENT_ASSISTANCE = "AgentAssistance"
    SELF_SERVICE = "SelfService"

    __str__ = str.__str__


AiUseCaseAiAgentSearchCriteriaOrStr: TypeAlias = Annotated[
    AiUseCaseAiAgentSearchCriteria | str, open_enum_validator(AiUseCaseAiAgentSearchCriteria)
]
