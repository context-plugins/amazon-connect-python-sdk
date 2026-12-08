from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EventIntegrationAssociation(SdkBaseModel):
    event_integration_association_arn: Optional[str] = Field(default=UNSET, alias="EventIntegrationAssociationArn")
    """The Amazon Resource Name (ARN) for the event integration association."""

    event_integration_association_id: Optional[str] = Field(default=UNSET, alias="EventIntegrationAssociationId")
    """The identifier for the event integration association."""

    event_integration_name: Optional[str] = Field(default=UNSET, alias="EventIntegrationName")
    """The name of the event integration."""

    client_id: Optional[str] = Field(default=UNSET, alias="ClientId")
    """The identifier for the client that is associated with the event integration."""

    event_bridge_rule_name: Optional[str] = Field(default=UNSET, alias="EventBridgeRuleName")
    """The name of the EventBridge rule."""

    client_association_metadata: Optional[dict[str, str]] = Field(default=UNSET, alias="ClientAssociationMetadata")
    """The metadata associated with the client."""


class EventIntegrationAssociationDict(TypedDict):
    event_integration_association_arn: NotRequired[str]
    event_integration_association_id: NotRequired[str]
    event_integration_name: NotRequired[str]
    client_id: NotRequired[str]
    event_bridge_rule_name: NotRequired[str]
    client_association_metadata: NotRequired[dict[str, str]]
