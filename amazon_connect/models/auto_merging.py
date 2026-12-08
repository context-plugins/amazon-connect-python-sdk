from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .conflict_resolution import ConflictResolution, ConflictResolutionDict
from .consolidation import Consolidation, ConsolidationDict


class AutoMerging(SdkBaseModel):
    enabled: bool = Field(alias="Enabled")
    """The flag that enables the auto-merging of duplicate profiles."""

    consolidation: Optional[Consolidation] = Field(default=UNSET, alias="Consolidation")
    conflict_resolution: Optional[ConflictResolution] = Field(default=UNSET, alias="ConflictResolution")
    min_allowed_confidence_score_for_merging: Optional[float] = Field(
        default=UNSET, alias="MinAllowedConfidenceScoreForMerging"
    )
    """A number between 0 and 1 that represents the minimum confidence score required for profiles within a matching
    group to be merged during the auto-merge process. A higher score means higher similarity required to merge
    profiles."""


class AutoMergingDict(TypedDict):
    enabled: bool
    consolidation: NotRequired[ConsolidationDict]
    conflict_resolution: NotRequired[ConflictResolutionDict]
    min_allowed_confidence_score_for_merging: NotRequired[float]
