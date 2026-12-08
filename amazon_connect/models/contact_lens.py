from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .conversational_analytics import ConversationalAnalytics, ConversationalAnalyticsDict


class ContactLens(SdkBaseModel):
    conversational_analytics: Optional[ConversationalAnalytics] = Field(default=UNSET, alias="ConversationalAnalytics")


class ContactLensDict(TypedDict):
    conversational_analytics: NotRequired[ConversationalAnalyticsDict]
