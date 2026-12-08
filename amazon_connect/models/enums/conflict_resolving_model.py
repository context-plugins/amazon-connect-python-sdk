from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConflictResolvingModel(str, Enum):
    """How the auto-merging process should resolve conflicts between different profiles. RECENCY: Uses the data that was
    most recently updated. SOURCE: Uses the data from a specific source. For example, if a company has been aquired or
    two departments have merged, data from the specified source is used. If two duplicate profiles are from the same
    source, then RECENCY is used again."""

    RECENCY = "RECENCY"
    SOURCE = "SOURCE"

    __str__ = str.__str__


ConflictResolvingModelOrStr: TypeAlias = Annotated[
    ConflictResolvingModel | str, open_enum_validator(ConflictResolvingModel)
]
