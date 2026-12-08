from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortOrderAmazonConnectServiceParticipantApi(str, Enum):
    """The sort order for the records. Default: DESCENDING."""

    DESCENDING = "DESCENDING"
    ASCENDING = "ASCENDING"

    __str__ = str.__str__


SortOrderAmazonConnectServiceParticipantApiOrStr: TypeAlias = Annotated[
    SortOrderAmazonConnectServiceParticipantApi | str, open_enum_validator(SortOrderAmazonConnectServiceParticipantApi)
]
