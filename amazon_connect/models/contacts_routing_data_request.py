from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .routing_criteria_input import RoutingCriteriaInput, RoutingCriteriaInputDict


class ContactsRoutingDataRequest(SdkBaseModel):
    queue_time_adjustment_seconds: Optional[int] = Field(default=UNSET, alias="QueueTimeAdjustmentSeconds")
    """The number of seconds to add or subtract from the contact's routing age. Contacts are routed to agents on a
    first-come, first-serve basis. This means that changing their amount of time in queue compared to others also
    changes their position in queue."""

    queue_priority: Optional[int] = Field(default=UNSET, alias="QueuePriority")
    """Priority of the contact in the queue. The default priority for new contacts is 5. You can raise the priority of a
    contact compared to other contacts in the queue by assigning them a higher priority, such as 1 or 2."""

    routing_criteria: Optional[RoutingCriteriaInput] = Field(default=UNSET, alias="RoutingCriteria")


class ContactsRoutingDataRequestDict(TypedDict):
    queue_time_adjustment_seconds: NotRequired[int]
    queue_priority: NotRequired[int]
    routing_criteria: NotRequired[RoutingCriteriaInputDict]
