from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VoiceCallEntryPointParameters(SdkBaseModel):
    source_phone_number: Optional[str] = Field(default=UNSET, alias="SourcePhoneNumber")
    """The source phone number for the test."""

    destination_phone_number: Optional[str] = Field(default=UNSET, alias="DestinationPhoneNumber")
    """The destination phone number for the test."""

    flow_id: Optional[str] = Field(default=UNSET, alias="FlowId")
    """The flow identifier for the test."""


class VoiceCallEntryPointParametersDict(TypedDict):
    source_phone_number: NotRequired[str]
    destination_phone_number: NotRequired[str]
    flow_id: NotRequired[str]
