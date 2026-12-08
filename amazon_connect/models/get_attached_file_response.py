from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .created_by_info import CreatedByInfo, CreatedByInfoDict
from .download_url_metadata import DownloadUrlMetadata, DownloadUrlMetadataDict
from .enums.file_status import FileStatusOrStr
from .enums.file_use_case_type import FileUseCaseTypeOrStr


class GetAttachedFileResponse(SdkBaseModel):
    file_arn: Optional[str] = Field(default=UNSET, alias="FileArn")
    """The unique identifier of the attached file resource (ARN)."""

    file_id: Optional[str] = Field(default=UNSET, alias="FileId")
    """The unique identifier of the attached file resource."""

    creation_time: Optional[str] = Field(default=UNSET, alias="CreationTime")
    """The time of Creation of the file resource as an ISO timestamp. It's specified in ISO 8601 format:
    yyyy-MM-ddThh:mm:ss.SSSZ. For example, 2024-05-03T02:41:28.172Z."""

    file_status: Optional[FileStatusOrStr] = Field(default=UNSET, alias="FileStatus")
    """The current status of the attached file."""

    file_name: Optional[str] = Field(default=UNSET, alias="FileName")
    """A case-sensitive name of the attached file being uploaded."""

    file_size_in_bytes: int = Field(alias="FileSizeInBytes")
    """The size of the attached file in bytes."""

    associated_resource_arn: Optional[str] = Field(default=UNSET, alias="AssociatedResourceArn")
    """The resource to which the attached file is (being) uploaded to. The supported resources are Cases, Email, and
    Task."""

    file_use_case_type: Optional[FileUseCaseTypeOrStr] = Field(default=UNSET, alias="FileUseCaseType")
    """The use case for the file."""

    created_by: Optional[CreatedByInfo] = Field(default=UNSET, alias="CreatedBy")
    """Exactly one member is set."""

    download_url_metadata: Optional[DownloadUrlMetadata] = Field(default=UNSET, alias="DownloadUrlMetadata")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""


class GetAttachedFileResponseDict(TypedDict):
    file_arn: NotRequired[str]
    file_id: NotRequired[str]
    creation_time: NotRequired[str]
    file_status: NotRequired[FileStatusOrStr]
    file_name: NotRequired[str]
    file_size_in_bytes: int
    associated_resource_arn: NotRequired[str]
    file_use_case_type: NotRequired[FileUseCaseTypeOrStr]
    created_by: NotRequired[CreatedByInfoDict]
    download_url_metadata: NotRequired[DownloadUrlMetadataDict]
    tags: NotRequired[dict[str, str]]
