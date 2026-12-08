from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ParticipantConnectServiceQuotaExceededExceptionError(SdkBaseModel):
    message: str = Field(alias="Message")


class ParticipantConnectServiceQuotaExceededExceptionErrorDict(TypedDict):
    message: str
