from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttributeMatchingModel(str, Enum):
    """Configures the AttributeMatchingModel, you can either choose ONE_TO_ONE or MANY_TO_MANY."""

    ONE_TO_ONE = "ONE_TO_ONE"
    MANY_TO_MANY = "MANY_TO_MANY"

    __str__ = str.__str__


AttributeMatchingModelOrStr: TypeAlias = Annotated[
    AttributeMatchingModel | str, open_enum_validator(AttributeMatchingModel)
]
