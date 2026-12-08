from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RuleCapabilityTier(str, Enum):
    GENERATIVE_AI = "GenerativeAI"

    __str__ = str.__str__


RuleCapabilityTierOrStr: TypeAlias = Annotated[RuleCapabilityTier | str, open_enum_validator(RuleCapabilityTier)]
