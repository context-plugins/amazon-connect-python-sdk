from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MatchTypeAmazonConnectServiceOperationsApi(str, Enum):
    """Specify the type of matching to get similar profiles for."""

    RULE_BASED_MATCHING = "RULE_BASED_MATCHING"
    ML_BASED_MATCHING = "ML_BASED_MATCHING"

    __str__ = str.__str__


MatchTypeAmazonConnectServiceOperationsApiOrStr: TypeAlias = Annotated[
    MatchTypeAmazonConnectServiceOperationsApi | str, open_enum_validator(MatchTypeAmazonConnectServiceOperationsApi)
]
