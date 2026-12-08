from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class ContactContent(SdkBaseModel):
    contact_arn: str = Field(alias="contactArn")
    """A unique identifier of a contact in Connect Customer."""

    channel: str
    """A list of channels to filter on for related items of type Contact."""

    connected_to_system_time: RFC3339DateTime = Field(alias="connectedToSystemTime")
    """The difference between the InitiationTimestamp and the DisconnectTimestamp of the contact."""


class ContactContentDict(TypedDict):
    contact_arn: str
    channel: str
    connected_to_system_time: RFC3339DateTime
