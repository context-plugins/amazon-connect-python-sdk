from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .created_by_info import CreatedByInfo, CreatedByInfoDict
from .enums.file_use_case_type_attached_files_request import FileUseCaseTypeAttachedFilesRequestOrStr


class AttachedFilesRequestStartAttachedFileUpload(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""

    file_name: str = Field(alias="FileName")
    """A case-sensitive name of the attached file being uploaded."""

    file_size_in_bytes: int = Field(alias="FileSizeInBytes")
    """The size of the attached file in bytes."""

    url_expiry_in_seconds: Optional[int] = Field(default=UNSET, alias="UrlExpiryInSeconds")
    """Optional override for the expiry of the pre-signed S3 URL in seconds. The default value is 300."""

    file_use_case_type: FileUseCaseTypeAttachedFilesRequestOrStr = Field(alias="FileUseCaseType")
    """The use case for the file. Only ATTACHMENTS are supported."""

    created_by: Optional[CreatedByInfo] = Field(default=UNSET, alias="CreatedBy")
    """Exactly one member is set."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""


class AttachedFilesRequestStartAttachedFileUploadDict(TypedDict):
    client_token: NotRequired[str]
    file_name: str
    file_size_in_bytes: int
    url_expiry_in_seconds: NotRequired[int]
    file_use_case_type: FileUseCaseTypeAttachedFilesRequestOrStr
    created_by: NotRequired[CreatedByInfoDict]
    tags: NotRequired[dict[str, str]]
