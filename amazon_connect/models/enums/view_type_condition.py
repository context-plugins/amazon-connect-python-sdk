from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ViewTypeCondition(str, Enum):
    """A condition that filters views by their type."""

    CUSTOMER_MANAGED = "CUSTOMER_MANAGED"
    AWS_MANAGED = "AWS_MANAGED"

    __str__ = str.__str__


ViewTypeConditionOrStr: TypeAlias = Annotated[ViewTypeCondition | str, open_enum_validator(ViewTypeCondition)]
