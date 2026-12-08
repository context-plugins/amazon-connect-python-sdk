from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.channel_filters import ChannelFiltersOrStr


class Filters(SdkBaseModel):
    queues: Optional[list[str]] = Field(default=UNSET, alias="Queues")
    """The queues to use to filter the metrics. You should specify at least one queue, and can specify up to 100 queues
    per request. The GetCurrentMetricsData API in particular requires a queue when you include a Filter in your
    request."""

    channels: Optional[list[ChannelFiltersOrStr]] = Field(default=UNSET, alias="Channels")
    """The channel to use to filter the metrics."""

    routing_profiles: Optional[list[str]] = Field(default=UNSET, alias="RoutingProfiles")
    """A list of up to 100 routing profile IDs or ARNs."""

    routing_step_expressions: Optional[list[str]] = Field(default=UNSET, alias="RoutingStepExpressions")
    """A list of expressions as a filter, in which an expression is an object of a step in a routing criteria. Accepts
    filter values up to 3,000 characters in length. Filter values are case-sensitive. JSON object key order and
    whitespace may be arbitrary; array order and tree structure must be preserved."""

    agent_statuses: Optional[list[str]] = Field(default=UNSET, alias="AgentStatuses")
    """A list of up to 50 agent status IDs or ARNs."""

    subtypes: Optional[list[str]] = Field(default=UNSET, alias="Subtypes")
    """A list of up to 10 subtypes can be provided."""

    validation_test_types: Optional[list[str]] = Field(default=UNSET, alias="ValidationTestTypes")
    """A list of up to 10 validationTestTypes can be provided."""


class FiltersDict(TypedDict):
    queues: NotRequired[list[str]]
    channels: NotRequired[list[ChannelFiltersOrStr]]
    routing_profiles: NotRequired[list[str]]
    routing_step_expressions: NotRequired[list[str]]
    agent_statuses: NotRequired[list[str]]
    subtypes: NotRequired[list[str]]
    validation_test_types: NotRequired[list[str]]
