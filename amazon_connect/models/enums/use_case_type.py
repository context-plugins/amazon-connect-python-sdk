from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UseCaseType(str, Enum):
    """The type of use case to associate to the integration association. Each integration association can have only one
    of each use case type."""

    RULES_EVALUATION = "RULES_EVALUATION"
    CONNECT_CAMPAIGNS = "CONNECT_CAMPAIGNS"

    __str__ = str.__str__


UseCaseTypeOrStr: TypeAlias = Annotated[UseCaseType | str, open_enum_validator(UseCaseType)]
