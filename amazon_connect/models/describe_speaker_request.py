from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeSpeakerRequest(SdkBaseModel):
    domain_id: str = Field(alias="DomainId")
    """The identifier of the domain that contains the speaker."""

    speaker_id: str = Field(alias="SpeakerId")
    """The identifier of the speaker you are describing."""


class DescribeSpeakerRequestDict(TypedDict):
    domain_id: str
    speaker_id: str
