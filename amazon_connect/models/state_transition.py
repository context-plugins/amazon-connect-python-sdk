from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_amazon_connect_service_contacts_api import StateAmazonConnectServiceContactsApiOrStr


class StateTransition(SdkBaseModel):
    state: Optional[StateAmazonConnectServiceContactsApiOrStr] = Field(default=UNSET, alias="State")
    """The state of the transition."""

    state_start_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StateStartTimestamp")
    """The date and time when the state started in UTC time."""

    state_end_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StateEndTimestamp")
    """The date and time when the state ended in UTC time."""


class StateTransitionDict(TypedDict):
    state: NotRequired[StateAmazonConnectServiceContactsApiOrStr]
    state_start_timestamp: NotRequired[RFC3339DateTime]
    state_end_timestamp: NotRequired[RFC3339DateTime]
