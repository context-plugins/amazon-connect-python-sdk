from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ViewsVersionsRequest(SdkBaseModel):
    version_description: Optional[str] = Field(default=UNSET, alias="VersionDescription")
    """The description for the version being published."""

    view_content_sha256: Optional[str] = Field(default=UNSET, alias="ViewContentSha256")
    """Indicates the checksum value of the latest published view content."""


class ViewsVersionsRequestDict(TypedDict):
    version_description: NotRequired[str]
    view_content_sha256: NotRequired[str]
