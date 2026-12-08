from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .source import Source, SourceDict


class V2CampaignsSourceRequest(SdkBaseModel):
    source: Source
    """Exactly one member is set."""


class V2CampaignsSourceRequestDict(TypedDict):
    source: SourceDict
