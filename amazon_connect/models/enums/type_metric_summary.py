from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeMetricSummary(str, Enum):
    """The type of the metric."""

    AWS_MANAGED = "AWS_MANAGED"
    CUSTOMER_MANAGED = "CUSTOMER_MANAGED"

    __str__ = str.__str__


TypeMetricSummaryOrStr: TypeAlias = Annotated[TypeMetricSummary | str, open_enum_validator(TypeMetricSummary)]
