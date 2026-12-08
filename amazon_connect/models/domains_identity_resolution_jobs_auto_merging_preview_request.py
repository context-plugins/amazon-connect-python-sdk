from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .conflict_resolution import ConflictResolution, ConflictResolutionDict
from .consolidation import Consolidation, ConsolidationDict


class DomainsIdentityResolutionJobsAutoMergingPreviewRequest(SdkBaseModel):
    consolidation: Consolidation = Field(alias="Consolidation")
    conflict_resolution: ConflictResolution = Field(alias="ConflictResolution")
    min_allowed_confidence_score_for_merging: Optional[float] = Field(
        default=UNSET, alias="MinAllowedConfidenceScoreForMerging"
    )
    """Minimum confidence score required for profiles within a matching group to be merged during the auto-merge
    process."""


class DomainsIdentityResolutionJobsAutoMergingPreviewRequestDict(TypedDict):
    consolidation: ConsolidationDict
    conflict_resolution: ConflictResolutionDict
    min_allowed_confidence_score_for_merging: NotRequired[float]
