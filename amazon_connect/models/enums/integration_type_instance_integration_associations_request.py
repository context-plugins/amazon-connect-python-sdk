from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IntegrationTypeInstanceIntegrationAssociationsRequest(str, Enum):
    """The type of information to be ingested."""

    EVENT = "EVENT"
    VOICE_ID = "VOICE_ID"
    PINPOINT_APP = "PINPOINT_APP"
    WISDOM_ASSISTANT = "WISDOM_ASSISTANT"
    WISDOM_KNOWLEDGE_BASE = "WISDOM_KNOWLEDGE_BASE"
    WISDOM_QUICK_RESPONSES = "WISDOM_QUICK_RESPONSES"
    Q_MESSAGE_TEMPLATES = "Q_MESSAGE_TEMPLATES"
    CASES_DOMAIN = "CASES_DOMAIN"
    APPLICATION = "APPLICATION"
    FILE_SCANNER = "FILE_SCANNER"
    SES_IDENTITY = "SES_IDENTITY"
    ANALYTICS_CONNECTOR = "ANALYTICS_CONNECTOR"
    CALL_TRANSFER_CONNECTOR = "CALL_TRANSFER_CONNECTOR"
    COGNITO_USER_POOL = "COGNITO_USER_POOL"
    MESSAGE_PROCESSOR = "MESSAGE_PROCESSOR"

    __str__ = str.__str__


IntegrationTypeInstanceIntegrationAssociationsRequestOrStr: TypeAlias = Annotated[
    IntegrationTypeInstanceIntegrationAssociationsRequest | str,
    open_enum_validator(IntegrationTypeInstanceIntegrationAssociationsRequest),
]
