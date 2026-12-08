from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.conflict_resolving_model import ConflictResolvingModelOrStr


class ConflictResolution(SdkBaseModel):
    conflict_resolving_model: ConflictResolvingModelOrStr = Field(alias="ConflictResolvingModel")
    """How the auto-merging process should resolve conflicts between different profiles. RECENCY: Uses the data that was
    most recently updated. SOURCE: Uses the data from a specific source. For example, if a company has been aquired or
    two departments have merged, data from the specified source is used. If two duplicate profiles are from the same
    source, then RECENCY is used again."""

    source_name: Optional[str] = Field(default=UNSET, alias="SourceName")
    """The ObjectType name that is used to resolve profile merging conflicts when choosing SOURCE as the
    ConflictResolvingModel."""


class ConflictResolutionDict(TypedDict):
    conflict_resolving_model: ConflictResolvingModelOrStr
    source_name: NotRequired[str]
