from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeViewVersionSummary(str, Enum):
    """The type of the view version."""

    CUSTOMER_MANAGED = "CUSTOMER_MANAGED"
    AWS_MANAGED = "AWS_MANAGED"

    __str__ = str.__str__


TypeViewVersionSummaryOrStr: TypeAlias = Annotated[
    TypeViewVersionSummary | str, open_enum_validator(TypeViewVersionSummary)
]
