from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .segment_group_structure import SegmentGroupStructure, SegmentGroupStructureDict


class DomainsSegmentEstimatesRequest(SdkBaseModel):
    segment_query: Optional[SegmentGroupStructure] = Field(default=UNSET, alias="SegmentQuery")
    segment_sql_query: Optional[str] = Field(default=UNSET, alias="SegmentSqlQuery")
    """The segment SQL query."""


class DomainsSegmentEstimatesRequestDict(TypedDict):
    segment_query: NotRequired[SegmentGroupStructureDict]
    segment_sql_query: NotRequired[str]
