from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .authentication_configuration import AuthenticationConfiguration, AuthenticationConfigurationDict


class AuthenticationResult(SdkBaseModel):
    authentication_result_id: Optional[str] = Field(default=UNSET, alias="AuthenticationResultId")
    """The unique identifier for this authentication result. Because there can be multiple authentications for a given
    session, this field helps to identify if the returned result is from a previous streaming activity or a new result.
    Note that in absence of any new streaming activity, AcceptanceThreshold changes, or SpeakerId changes, Voice ID
    always returns cached Authentication Result for this API."""

    audio_aggregation_started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AudioAggregationStartedAt")
    """A timestamp of when audio aggregation started for this authentication result."""

    audio_aggregation_ended_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AudioAggregationEndedAt")
    """A timestamp of when audio aggregation ended for this authentication result."""

    customer_speaker_id: Optional[str] = Field(default=UNSET, alias="CustomerSpeakerId")
    """The client-provided identifier for the speaker whose authentication result is produced. Only present if a
    SpeakerId is provided for the session."""

    generated_speaker_id: Optional[str] = Field(default=UNSET, alias="GeneratedSpeakerId")
    """The service-generated identifier for the speaker whose authentication result is produced."""

    decision: Optional[str] = Field(default=UNSET, alias="Decision")
    """The authentication decision produced by Voice ID, processed against the current session state and streamed audio
    of the speaker."""

    score: Optional[int] = Field(default=UNSET, alias="Score")
    """The authentication score for the speaker whose authentication result is produced. This value is only present if
    the authentication decision is either ACCEPT or REJECT."""

    configuration: Optional[AuthenticationConfiguration] = Field(default=UNSET, alias="Configuration")


class AuthenticationResultDict(TypedDict):
    authentication_result_id: NotRequired[str]
    audio_aggregation_started_at: NotRequired[RFC3339DateTime]
    audio_aggregation_ended_at: NotRequired[RFC3339DateTime]
    customer_speaker_id: NotRequired[str]
    generated_speaker_id: NotRequired[str]
    decision: NotRequired[str]
    score: NotRequired[int]
    configuration: NotRequired[AuthenticationConfigurationDict]
