from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_amazon_connect_service_media_api import TypeAmazonConnectServiceMediaApiOrStr


class MediaItem(SdkBaseModel):
    type_: Optional[TypeAmazonConnectServiceMediaApiOrStr] = Field(default=UNSET, alias="Type")
    """The type of media. Valid values are: IMAGE_LOGO_FAVICON and IMAGE_LOGO_HORIZONTAL."""

    source: Optional[str] = Field(default=UNSET, alias="Source")
    """The source URL or data for the media asset."""


class MediaItemDict(TypedDict):
    type_: NotRequired[TypeAmazonConnectServiceMediaApiOrStr]
    source: NotRequired[str]
