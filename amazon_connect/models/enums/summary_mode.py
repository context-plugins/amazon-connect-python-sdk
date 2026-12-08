from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SummaryMode(str, Enum):
    POST_CONTACT = "PostContact"
    AUTOMATED_INTERACTION = "AutomatedInteraction"
    CONTACT_CHAIN = "ContactChain"

    __str__ = str.__str__


SummaryModeOrStr: TypeAlias = Annotated[SummaryMode | str, open_enum_validator(SummaryMode)]
