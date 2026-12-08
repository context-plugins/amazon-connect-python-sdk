from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.contact_recording_type import ContactRecordingTypeOrStr


class ContactSuspendRecordingRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    contact_id: str = Field(alias="ContactId")
    """The identifier of the contact."""

    initial_contact_id: str = Field(alias="InitialContactId")
    """The identifier of the contact. This is the identifier of the contact associated with the first interaction with
    the contact center."""

    contact_recording_type: Optional[ContactRecordingTypeOrStr] = Field(default=UNSET, alias="ContactRecordingType")
    """The type of recording being operated on."""


class ContactSuspendRecordingRequestDict(TypedDict):
    instance_id: str
    contact_id: str
    initial_contact_id: str
    contact_recording_type: NotRequired[ContactRecordingTypeOrStr]
