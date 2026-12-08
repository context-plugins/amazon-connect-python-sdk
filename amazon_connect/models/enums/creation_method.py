from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CreationMethod(str, Enum):
    """The method used to create the metric. Valid values: SERVICE_LEVEL_BUILDER (created with the guided service-level
    experience) | METRIC_BUILDER (created with the free-form metric builder)."""

    SERVICE_LEVEL_BUILDER = "SERVICE_LEVEL_BUILDER"
    METRIC_BUILDER = "METRIC_BUILDER"

    __str__ = str.__str__


CreationMethodOrStr: TypeAlias = Annotated[CreationMethod | str, open_enum_validator(CreationMethod)]
