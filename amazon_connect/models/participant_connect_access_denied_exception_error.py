from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ParticipantConnectAccessDeniedExceptionError(SdkBaseModel):
    message: str = Field(alias="Message")


class ParticipantConnectAccessDeniedExceptionErrorDict(TypedDict):
    message: str
