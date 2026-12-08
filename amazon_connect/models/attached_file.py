from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .created_by_info import CreatedByInfo, CreatedByInfoDict
from .enums.file_status import FileStatusOrStr
from .enums.file_use_case_type import FileUseCaseTypeOrStr


class AttachedFile(SdkBaseModel):
    creation_time: str = Field(alias="CreationTime")
    """The time of Creation of the file resource as an ISO timestamp. It's specified in ISO 8601 format:
    yyyy-MM-ddThh:mm:ss.SSSZ. For example, 2024-05-03T02:41:28.172Z."""

    file_arn: str = Field(alias="FileArn")
    """The unique identifier of the attached file resource (ARN)."""

    file_id: str = Field(alias="FileId")
    """The unique identifier of the attached file resource."""

    file_name: str = Field(alias="FileName")
    """A case-sensitive name of the attached file being uploaded."""

    file_size_in_bytes: int = Field(alias="FileSizeInBytes")
    """The size of the attached file in bytes."""

    file_status: FileStatusOrStr = Field(alias="FileStatus")
    """The current status of the attached file."""

    created_by: Optional[CreatedByInfo] = Field(default=UNSET, alias="CreatedBy")
    """Exactly one member is set."""

    file_use_case_type: Optional[FileUseCaseTypeOrStr] = Field(default=UNSET, alias="FileUseCaseType")
    """The use case for the file."""

    associated_resource_arn: Optional[str] = Field(default=UNSET, alias="AssociatedResourceArn")
    """The resource to which the attached file is (being) uploaded to. The supported resources are Cases, Email, and
    Task. This value must be a valid ARN."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""


class AttachedFileDict(TypedDict):
    creation_time: str
    file_arn: str
    file_id: str
    file_name: str
    file_size_in_bytes: int
    file_status: FileStatusOrStr
    created_by: NotRequired[CreatedByInfoDict]
    file_use_case_type: NotRequired[FileUseCaseTypeOrStr]
    associated_resource_arn: NotRequired[str]
    tags: NotRequired[dict[str, str]]
