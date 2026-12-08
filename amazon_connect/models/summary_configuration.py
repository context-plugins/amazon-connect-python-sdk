from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.summary_mode import SummaryModeOrStr


class SummaryConfiguration(SdkBaseModel):
    summary_modes: list[SummaryModeOrStr] = Field(alias="SummaryModes")
    """The summary modes that determine what type of summarization is generated. Valid values: PostContact |
    AutomatedInteraction | ContactChain."""


class SummaryConfigurationDict(TypedDict):
    summary_modes: list[SummaryModeOrStr]
