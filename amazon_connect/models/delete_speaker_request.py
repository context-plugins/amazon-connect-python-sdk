from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteSpeakerRequest(SdkBaseModel):
    domain_id: str = Field(alias="DomainId")
    """The identifier of the domain that contains the speaker."""

    speaker_id: str = Field(alias="SpeakerId")
    """The identifier of the speaker you want to delete."""


class DeleteSpeakerRequestDict(TypedDict):
    domain_id: str
    speaker_id: str
