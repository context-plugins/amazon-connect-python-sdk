from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ViewStatusCondition(str, Enum):
    """A condition that filters views by their status."""

    PUBLISHED = "PUBLISHED"
    SAVED = "SAVED"

    __str__ = str.__str__


ViewStatusConditionOrStr: TypeAlias = Annotated[ViewStatusCondition | str, open_enum_validator(ViewStatusCondition)]
