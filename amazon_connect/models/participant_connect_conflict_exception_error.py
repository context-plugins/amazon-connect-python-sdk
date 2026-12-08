from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ParticipantConnectConflictExceptionError(SdkBaseModel):
    message: str = Field(alias="Message")


class ParticipantConnectConflictExceptionErrorDict(TypedDict):
    message: str
