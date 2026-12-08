from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_analysis_reference_state import ContactAnalysisReferenceState, ContactAnalysisReferenceStateDict
from .conversational_analytics_configuration import (
    ConversationalAnalyticsConfiguration,
    ConversationalAnalyticsConfigurationDict,
)


class ConversationalAnalytics(SdkBaseModel):
    configuration: Optional[ConversationalAnalyticsConfiguration] = Field(default=UNSET, alias="Configuration")
    contact_analysis_reference_state: Optional[ContactAnalysisReferenceState] = Field(
        default=UNSET, alias="ContactAnalysisReferenceState"
    )


class ConversationalAnalyticsDict(TypedDict):
    configuration: NotRequired[ConversationalAnalyticsConfigurationDict]
    contact_analysis_reference_state: NotRequired[ContactAnalysisReferenceStateDict]
