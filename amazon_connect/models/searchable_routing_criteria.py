from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .searchable_routing_criteria_step import SearchableRoutingCriteriaStep, SearchableRoutingCriteriaStepDict


class SearchableRoutingCriteria(SdkBaseModel):
    steps: Optional[list[SearchableRoutingCriteriaStep]] = Field(default=UNSET, alias="Steps")
    """The list of Routing criteria steps of the contact routing."""


class SearchableRoutingCriteriaDict(TypedDict):
    steps: NotRequired[list[SearchableRoutingCriteriaStepDict]]
