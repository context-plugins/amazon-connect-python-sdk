from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeListViews(str, Enum):
    CUSTOMER_MANAGED = "CUSTOMER_MANAGED"
    AWS_MANAGED = "AWS_MANAGED"

    __str__ = str.__str__


TypeListViewsOrStr: TypeAlias = Annotated[TypeListViews | str, open_enum_validator(TypeListViews)]
