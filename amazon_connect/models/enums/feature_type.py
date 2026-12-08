from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FeatureType(str, Enum):
    """The semantic meaning of the field."""

    TEXTUAL = "TEXTUAL"
    CATEGORICAL = "CATEGORICAL"

    __str__ = str.__str__


FeatureTypeOrStr: TypeAlias = Annotated[FeatureType | str, open_enum_validator(FeatureType)]
