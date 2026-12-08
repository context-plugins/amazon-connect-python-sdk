from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateCampaignResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    arn: Optional[str] = UNSET
    tags: Optional[dict[str, str]] = UNSET


class CreateCampaignResponseDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    tags: NotRequired[dict[str, str]]
