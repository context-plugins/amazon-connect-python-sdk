from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.analytics_mode import AnalyticsModeOrStr
from .enums.status_contact_analysis_reference import StatusContactAnalysisReferenceOrStr


class ContactAnalysisReference(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Identifier of the contact analysis reference."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The location path of the contact analysis reference."""

    status: Optional[StatusContactAnalysisReferenceOrStr] = Field(default=UNSET, alias="Status")
    """Status of the contact analysis reference type."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the contact analysis reference."""

    analytics_mode: Optional[AnalyticsModeOrStr] = Field(default=UNSET, alias="AnalyticsMode")
    """The analytics mode of the contact analysis."""

    is_redacted: Optional[bool] = Field(default=UNSET, alias="IsRedacted")
    """Indicates whether sensitive data has been redacted from the contact analysis."""


class ContactAnalysisReferenceDict(TypedDict):
    name: NotRequired[str]
    value: NotRequired[str]
    status: NotRequired[StatusContactAnalysisReferenceOrStr]
    arn: NotRequired[str]
    analytics_mode: NotRequired[AnalyticsModeOrStr]
    is_redacted: NotRequired[bool]
