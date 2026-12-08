from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .voice_recording_configuration import VoiceRecordingConfiguration, VoiceRecordingConfigurationDict


class ContactStartRecordingRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    contact_id: str = Field(alias="ContactId")
    """The identifier of the contact."""

    initial_contact_id: str = Field(alias="InitialContactId")
    """The identifier of the contact. This is the identifier of the contact associated with the first interaction with
    the contact center."""

    voice_recording_configuration: VoiceRecordingConfiguration = Field(alias="VoiceRecordingConfiguration")


class ContactStartRecordingRequestDict(TypedDict):
    instance_id: str
    contact_id: str
    initial_contact_id: str
    voice_recording_configuration: VoiceRecordingConfigurationDict
