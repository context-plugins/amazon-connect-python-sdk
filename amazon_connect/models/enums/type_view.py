from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeView(str, Enum):
    """The type of the view - CUSTOMER_MANAGED."""

    CUSTOMER_MANAGED = "CUSTOMER_MANAGED"
    AWS_MANAGED = "AWS_MANAGED"

    __str__ = str.__str__


TypeViewOrStr: TypeAlias = Annotated[TypeView | str, open_enum_validator(TypeView)]
