from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class SpeakerSummary(SdkBaseModel):
    domain_id: Optional[str] = Field(default=UNSET, alias="DomainId")
    """The identifier of the domain that contains the speaker."""

    customer_speaker_id: Optional[str] = Field(default=UNSET, alias="CustomerSpeakerId")
    """The client-provided identifier for the speaker."""

    generated_speaker_id: Optional[str] = Field(default=UNSET, alias="GeneratedSpeakerId")
    """The service-generated identifier for the speaker."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The current status of the speaker."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """A timestamp showing the speaker's creation time."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """A timestamp showing the speaker's last update."""

    last_accessed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastAccessedAt")
    """The timestamp when the speaker was last accessed for enrollment, re-enrollment or a successful authentication.
    This timestamp is accurate to one hour."""


class SpeakerSummaryDict(TypedDict):
    domain_id: NotRequired[str]
    customer_speaker_id: NotRequired[str]
    generated_speaker_id: NotRequired[str]
    status: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    last_accessed_at: NotRequired[RFC3339DateTime]
