from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusTestCasesRequest(str, Enum):
    """Indicates the test status as either SAVED or PUBLISHED. The PUBLISHED status will initiate validation on the
    content. The SAVED status does not initiate validation of the content."""

    PUBLISHED = "PUBLISHED"
    SAVED = "SAVED"

    __str__ = str.__str__


StatusTestCasesRequestOrStr: TypeAlias = Annotated[
    StatusTestCasesRequest | str, open_enum_validator(StatusTestCasesRequest)
]
