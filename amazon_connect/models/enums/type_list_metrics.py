from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeListMetrics(str, Enum):
    AWS_MANAGED = "AWS_MANAGED"
    CUSTOMER_MANAGED = "CUSTOMER_MANAGED"

    __str__ = str.__str__


TypeListMetricsOrStr: TypeAlias = Annotated[TypeListMetrics | str, open_enum_validator(TypeListMetrics)]
