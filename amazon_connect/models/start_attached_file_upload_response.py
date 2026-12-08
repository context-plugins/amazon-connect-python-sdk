from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .created_by_info import CreatedByInfo, CreatedByInfoDict
from .enums.file_status import FileStatusOrStr
from .upload_url_metadata import UploadUrlMetadata, UploadUrlMetadataDict


class StartAttachedFileUploadResponse(SdkBaseModel):
    file_arn: Optional[str] = Field(default=UNSET, alias="FileArn")
    """The unique identifier of the attached file resource (ARN)."""

    file_id: Optional[str] = Field(default=UNSET, alias="FileId")
    """The unique identifier of the attached file resource."""

    creation_time: Optional[str] = Field(default=UNSET, alias="CreationTime")
    """The time of Creation of the file resource as an ISO timestamp. It's specified in ISO 8601 format:
    yyyy-MM-ddThh:mm:ss.SSSZ. For example, 2024-05-03T02:41:28.172Z."""

    file_status: Optional[FileStatusOrStr] = Field(default=UNSET, alias="FileStatus")
    """The current status of the attached file."""

    created_by: Optional[CreatedByInfo] = Field(default=UNSET, alias="CreatedBy")
    """Exactly one member is set."""

    upload_url_metadata: Optional[UploadUrlMetadata] = Field(default=UNSET, alias="UploadUrlMetadata")


class StartAttachedFileUploadResponseDict(TypedDict):
    file_arn: NotRequired[str]
    file_id: NotRequired[str]
    creation_time: NotRequired[str]
    file_status: NotRequired[FileStatusOrStr]
    created_by: NotRequired[CreatedByInfoDict]
    upload_url_metadata: NotRequired[UploadUrlMetadataDict]
