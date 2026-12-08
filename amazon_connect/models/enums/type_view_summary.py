from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeViewSummary(str, Enum):
    """The type of the view."""

    CUSTOMER_MANAGED = "CUSTOMER_MANAGED"
    AWS_MANAGED = "AWS_MANAGED"

    __str__ = str.__str__


TypeViewSummaryOrStr: TypeAlias = Annotated[TypeViewSummary | str, open_enum_validator(TypeViewSummary)]
