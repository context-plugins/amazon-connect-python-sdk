from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Campaign(SdkBaseModel):
    campaign_id: Optional[str] = Field(default=UNSET, alias="CampaignId")
    """A unique identifier for a campaign."""


class CampaignDict(TypedDict):
    campaign_id: NotRequired[str]
