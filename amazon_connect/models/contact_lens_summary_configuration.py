from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactLensSummaryConfiguration(SdkBaseModel):
    summary_modes: Optional[list[str]] = Field(default=UNSET, alias="SummaryModes")
    """The conversational analytics summary modes enabled for the contact. Valid values: PostContact |
    AutomatedInteraction | ContactChain."""


class ContactLensSummaryConfigurationDict(TypedDict):
    summary_modes: NotRequired[list[str]]
