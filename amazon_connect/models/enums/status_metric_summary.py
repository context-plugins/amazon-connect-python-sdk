from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusMetricSummary(str, Enum):
    """The publish status of the metric."""

    PUBLISHED = "PUBLISHED"
    SAVED = "SAVED"

    __str__ = str.__str__


StatusMetricSummaryOrStr: TypeAlias = Annotated[StatusMetricSummary | str, open_enum_validator(StatusMetricSummary)]
