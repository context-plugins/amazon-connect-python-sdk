from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PriorityAmazonConnectServiceRulesApi(str, Enum):
    """Notification priority."""

    HIGH = "HIGH"
    LOW = "LOW"

    __str__ = str.__str__


PriorityAmazonConnectServiceRulesApiOrStr: TypeAlias = Annotated[
    PriorityAmazonConnectServiceRulesApi | str, open_enum_validator(PriorityAmazonConnectServiceRulesApi)
]
