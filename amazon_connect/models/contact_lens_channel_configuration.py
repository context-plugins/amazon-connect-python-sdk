from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactLensChannelConfiguration(SdkBaseModel):
    analytics_modes: Optional[list[str]] = Field(default=UNSET, alias="AnalyticsModes")
    """The conversational analytics modes enabled for the channel. Valid values: RealTime – Real-time analysis is
    enabled during the contact. Voice channel only. PostContact – Post-contact analysis is enabled after the contact
    ends. Voice channel only. ContactLens – Conversational analytics is enabled for the contact. Chat channel only."""


class ContactLensChannelConfigurationDict(TypedDict):
    analytics_modes: NotRequired[list[str]]
