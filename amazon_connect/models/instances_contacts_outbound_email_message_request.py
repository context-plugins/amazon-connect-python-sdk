from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .update_outbound_email_content import UpdateOutboundEmailContent, UpdateOutboundEmailContentDict


class InstancesContactsOutboundEmailMessageRequest(SdkBaseModel):
    email_message: UpdateOutboundEmailContent = Field(alias="EmailMessage")


class InstancesContactsOutboundEmailMessageRequestDict(TypedDict):
    email_message: UpdateOutboundEmailContentDict
