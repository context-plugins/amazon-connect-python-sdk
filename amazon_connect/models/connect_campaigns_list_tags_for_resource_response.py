from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectCampaignsListTagsForResourceResponse(SdkBaseModel):
    tags: Optional[dict[str, str]] = UNSET


class ConnectCampaignsListTagsForResourceResponseDict(TypedDict):
    tags: NotRequired[dict[str, str]]
