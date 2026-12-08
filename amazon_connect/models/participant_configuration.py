from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.response_mode import ResponseModeOrStr


class ParticipantConfiguration(SdkBaseModel):
    response_mode: Optional[ResponseModeOrStr] = Field(default=UNSET, alias="ResponseMode")
    """The mode in which responses should be sent to the participant."""


class ParticipantConfigurationDict(TypedDict):
    response_mode: NotRequired[ResponseModeOrStr]
