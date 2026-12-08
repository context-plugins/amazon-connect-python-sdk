from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .step import Step, StepDict


class RoutingCriteria(SdkBaseModel):
    steps: Optional[list[Step]] = Field(default=UNSET, alias="Steps")
    """List of routing steps. When Connect Customer does not find an available agent meeting the requirements in a step
    for a given step duration, the routing criteria will move on to the next step sequentially until a join is completed
    with an agent. When all steps are exhausted, the contact will be offered to any agent in the queue."""

    activation_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ActivationTimestamp")
    """The timestamp indicating when the routing criteria is set to active. A routing criteria is activated when contact
    is transferred to a queue. ActivationTimestamp will be set on routing criteria for contacts in agent queue even
    though Routing criteria is never activated for contacts in agent queue."""

    index: Optional[int] = Field(default=UNSET, alias="Index")
    """Information about the index of the routing criteria."""


class RoutingCriteriaDict(TypedDict):
    steps: NotRequired[list[StepDict]]
    activation_timestamp: NotRequired[RFC3339DateTime]
    index: NotRequired[int]
