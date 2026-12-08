from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .routing_criteria_input_step import RoutingCriteriaInputStep, RoutingCriteriaInputStepDict


class RoutingCriteriaInput(SdkBaseModel):
    steps: Optional[list[RoutingCriteriaInputStep]] = Field(default=UNSET, alias="Steps")
    """When Connect Customer does not find an available agent meeting the requirements in a step for a given step
    duration, the routing criteria will move on to the next step sequentially until a join is completed with an agent.
    When all steps are exhausted, the contact will be offered to any agent in the queue."""


class RoutingCriteriaInputDict(TypedDict):
    steps: NotRequired[list[RoutingCriteriaInputStepDict]]
