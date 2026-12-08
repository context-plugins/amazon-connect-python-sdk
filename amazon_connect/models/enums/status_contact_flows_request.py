from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusContactFlowsRequest(str, Enum):
    """Indicates the flow status as either SAVED or PUBLISHED. The PUBLISHED status will initiate validation on the
    content. the SAVED status does not initiate validation of the content. SAVED | PUBLISHED."""

    PUBLISHED = "PUBLISHED"
    SAVED = "SAVED"

    __str__ = str.__str__


StatusContactFlowsRequestOrStr: TypeAlias = Annotated[
    StatusContactFlowsRequest | str, open_enum_validator(StatusContactFlowsRequest)
]
