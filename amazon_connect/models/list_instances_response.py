from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_summary import InstanceSummary, InstanceSummaryDict


class ListInstancesResponse(SdkBaseModel):
    instance_summary_list: Optional[list[InstanceSummary]] = Field(default=UNSET, alias="InstanceSummaryList")
    """Information about the instances."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListInstancesResponseDict(TypedDict):
    instance_summary_list: NotRequired[list[InstanceSummaryDict]]
    next_token: NotRequired[str]
