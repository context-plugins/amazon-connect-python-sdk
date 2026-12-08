from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ParticipantDetails(SdkBaseModel):
    display_name: str = Field(alias="DisplayName")
    """Display name of the participant."""


class ParticipantDetailsDict(TypedDict):
    display_name: str
