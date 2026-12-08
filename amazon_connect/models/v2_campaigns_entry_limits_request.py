from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .entry_limits_config import EntryLimitsConfig, EntryLimitsConfigDict


class V2CampaignsEntryLimitsRequest(SdkBaseModel):
    entry_limits_config: EntryLimitsConfig = Field(alias="entryLimitsConfig")


class V2CampaignsEntryLimitsRequestDict(TypedDict):
    entry_limits_config: EntryLimitsConfigDict
