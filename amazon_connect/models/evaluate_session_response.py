from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authentication_result import AuthenticationResult, AuthenticationResultDict
from .fraud_detection_result import FraudDetectionResult, FraudDetectionResultDict


class EvaluateSessionResponse(SdkBaseModel):
    domain_id: Optional[str] = Field(default=UNSET, alias="DomainId")
    """The identifier of the domain that contains the session."""

    session_id: Optional[str] = Field(default=UNSET, alias="SessionId")
    """The service-generated identifier of the session."""

    session_name: Optional[str] = Field(default=UNSET, alias="SessionName")
    """The client-provided name of the session."""

    streaming_status: Optional[str] = Field(default=UNSET, alias="StreamingStatus")
    """The current status of audio streaming for this session. This field is useful to infer next steps when the
    Authentication or Fraud Detection results are empty or the decision is NOT_ENOUGH_SPEECH. In this situation, if the
    StreamingStatus is ONGOING/PENDING_CONFIGURATION, it can mean that the client should call the API again later, after
    Voice ID has enough audio to produce a result. If the decision remains NOT_ENOUGH_SPEECH even after StreamingStatus
    is ENDED, it means that the previously streamed session did not have enough speech to perform evaluation, and a new
    streaming session is needed t"""

    authentication_result: Optional[AuthenticationResult] = Field(default=UNSET, alias="AuthenticationResult")
    fraud_detection_result: Optional[FraudDetectionResult] = Field(default=UNSET, alias="FraudDetectionResult")


class EvaluateSessionResponseDict(TypedDict):
    domain_id: NotRequired[str]
    session_id: NotRequired[str]
    session_name: NotRequired[str]
    streaming_status: NotRequired[str]
    authentication_result: NotRequired[AuthenticationResultDict]
    fraud_detection_result: NotRequired[FraudDetectionResultDict]
