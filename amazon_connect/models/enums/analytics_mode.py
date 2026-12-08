from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AnalyticsMode(str, Enum):
    """The analytics mode of the contact analysis."""

    POST_CONTACT = "PostContact"
    REAL_TIME = "RealTime"
    CONTACT_LENS = "ContactLens"
    AUTOMATED_INTERACTION = "AutomatedInteraction"

    __str__ = str.__str__


AnalyticsModeOrStr: TypeAlias = Annotated[AnalyticsMode | str, open_enum_validator(AnalyticsMode)]
