from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EvaluationType(str, Enum):
    """Type of the evaluation."""

    STANDARD = "STANDARD"
    CALIBRATION = "CALIBRATION"

    __str__ = str.__str__


EvaluationTypeOrStr: TypeAlias = Annotated[EvaluationType | str, open_enum_validator(EvaluationType)]
