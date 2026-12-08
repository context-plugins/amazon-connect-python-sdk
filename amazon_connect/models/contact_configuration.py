from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.participant_role_amazon_connect_service_operations_api import (
    ParticipantRoleAmazonConnectServiceOperationsApiOrStr,
)


class ContactConfiguration(SdkBaseModel):
    contact_id: str = Field(alias="ContactId")
    """The identifier of the contact within the Amazon Connect instance."""

    participant_role: Optional[ParticipantRoleAmazonConnectServiceOperationsApiOrStr] = Field(
        default=UNSET, alias="ParticipantRole"
    )
    """The role of the participant in the chat conversation. Only CUSTOMER is currently supported. Any other values
    other than CUSTOMER will result in an exception (4xx error)."""

    include_raw_message: Optional[bool] = Field(default=UNSET, alias="IncludeRawMessage")
    """Whether to include raw connect message in the push notification payload. Default is False."""


class ContactConfigurationDict(TypedDict):
    contact_id: str
    participant_role: NotRequired[ParticipantRoleAmazonConnectServiceOperationsApiOrStr]
    include_raw_message: NotRequired[bool]
