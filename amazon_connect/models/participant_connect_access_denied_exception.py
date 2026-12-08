from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ParticipantConnectAccessDeniedException(SdkBaseModel):
    message: str = Field(alias="Message")


class ParticipantConnectAccessDeniedExceptionDict(TypedDict):
    message: str
