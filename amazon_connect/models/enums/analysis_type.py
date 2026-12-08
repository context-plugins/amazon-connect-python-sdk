from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AnalysisType(str, Enum):
    """Type of analysis used to provide suggested answer."""

    CONTACT_LENS_DATA = "CONTACT_LENS_DATA"
    GEN_AI = "GEN_AI"

    __str__ = str.__str__


AnalysisTypeOrStr: TypeAlias = Annotated[AnalysisType | str, open_enum_validator(AnalysisType)]
