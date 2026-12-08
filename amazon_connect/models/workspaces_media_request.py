from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.media_type_workspaces_media_request import MediaTypeWorkspacesMediaRequestOrStr


class WorkspacesMediaRequest(SdkBaseModel):
    media_type: MediaTypeWorkspacesMediaRequestOrStr = Field(alias="MediaType")
    """The type of media. Valid values are: IMAGE_LOGO_FAVICON and IMAGE_LOGO_HORIZONTAL."""

    media_source: str = Field(alias="MediaSource")
    """The media source. Can be an S3 presigned URL or a base64-encoded string."""


class WorkspacesMediaRequestDict(TypedDict):
    media_type: MediaTypeWorkspacesMediaRequestOrStr
    media_source: str
