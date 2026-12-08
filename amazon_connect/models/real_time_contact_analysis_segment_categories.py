from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .real_time_contact_analysis_category_details import (
    RealTimeContactAnalysisCategoryDetails,
    RealTimeContactAnalysisCategoryDetailsDict,
)


class RealTimeContactAnalysisSegmentCategories(SdkBaseModel):
    matched_details: dict[str, RealTimeContactAnalysisCategoryDetails] = Field(alias="MatchedDetails")
    """Map between the name of the matched rule and RealTimeContactAnalysisCategoryDetails."""


class RealTimeContactAnalysisSegmentCategoriesDict(TypedDict):
    matched_details: dict[str, RealTimeContactAnalysisCategoryDetailsDict]
