from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_status_identifier import AgentStatusIdentifier, AgentStatusIdentifierDict
from .enums.channel_dimensions import ChannelDimensionsOrStr
from .queue_reference import QueueReference, QueueReferenceDict
from .routing_profile_reference import RoutingProfileReference, RoutingProfileReferenceDict


class Dimensions(SdkBaseModel):
    queue: Optional[QueueReference] = Field(default=UNSET, alias="Queue")
    channel: Optional[ChannelDimensionsOrStr] = Field(default=UNSET, alias="Channel")
    """The channel used for grouping and filters."""

    routing_profile: Optional[RoutingProfileReference] = Field(default=UNSET, alias="RoutingProfile")
    routing_step_expression: Optional[str] = Field(default=UNSET, alias="RoutingStepExpression")
    """The expression of a step in a routing criteria."""

    agent_status: Optional[AgentStatusIdentifier] = Field(default=UNSET, alias="AgentStatus")
    subtype: Optional[str] = Field(default=UNSET, alias="Subtype")
    """The subtype of the channel used for the contact."""

    validation_test_type: Optional[str] = Field(default=UNSET, alias="ValidationTestType")
    """The testing and simulation type"""


class DimensionsDict(TypedDict):
    queue: NotRequired[QueueReferenceDict]
    channel: NotRequired[ChannelDimensionsOrStr]
    routing_profile: NotRequired[RoutingProfileReferenceDict]
    routing_step_expression: NotRequired[str]
    agent_status: NotRequired[AgentStatusIdentifierDict]
    subtype: NotRequired[str]
    validation_test_type: NotRequired[str]
