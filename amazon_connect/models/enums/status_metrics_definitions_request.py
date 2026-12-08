from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusMetricsDefinitionsRequest(str, Enum):
    """The publish status of the metric. Set to PUBLISHED to make the metric available for use in dashboards and
    reports, or SAVED to keep it in draft state."""

    PUBLISHED = "PUBLISHED"
    SAVED = "SAVED"

    __str__ = str.__str__


StatusMetricsDefinitionsRequestOrStr: TypeAlias = Annotated[
    StatusMetricsDefinitionsRequest | str, open_enum_validator(StatusMetricsDefinitionsRequest)
]
