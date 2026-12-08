from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .campaign import Campaign, CampaignDict
from .endpoint import Endpoint, EndpointDict
from .outbound_strategy import OutboundStrategy, OutboundStrategyDict


class ContactDataRequest(SdkBaseModel):
    system_endpoint: Optional[Endpoint] = Field(default=UNSET, alias="SystemEndpoint")
    customer_endpoint: Optional[Endpoint] = Field(default=UNSET, alias="CustomerEndpoint")
    request_identifier: Optional[str] = Field(default=UNSET, alias="RequestIdentifier")
    """Identifier to uniquely identify individual requests in the batch."""

    queue_id: Optional[str] = Field(default=UNSET, alias="QueueId")
    """The identifier of the queue associated with the Connect Customer instance in which contacts that are created will
    be queued."""

    attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="Attributes")
    """List of attributes to be stored in a contact."""

    campaign: Optional[Campaign] = Field(default=UNSET, alias="Campaign")
    outbound_strategy: Optional[OutboundStrategy] = Field(default=UNSET, alias="OutboundStrategy")


class ContactDataRequestDict(TypedDict):
    system_endpoint: NotRequired[EndpointDict]
    customer_endpoint: NotRequired[EndpointDict]
    request_identifier: NotRequired[str]
    queue_id: NotRequired[str]
    attributes: NotRequired[dict[str, str]]
    campaign: NotRequired[CampaignDict]
    outbound_strategy: NotRequired[OutboundStrategyDict]
