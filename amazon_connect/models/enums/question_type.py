from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class QuestionType(str, Enum):
    """The type of the question."""

    TEXT = "TEXT"
    SINGLESELECT = "SINGLESELECT"
    NUMERIC = "NUMERIC"
    MULTISELECT = "MULTISELECT"
    DATETIME = "DATETIME"

    __str__ = str.__str__


QuestionTypeOrStr: TypeAlias = Annotated[QuestionType | str, open_enum_validator(QuestionType)]
