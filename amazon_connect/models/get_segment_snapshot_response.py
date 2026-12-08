from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.data_format import DataFormatOrStr
from .enums.status_get_segment_snapshot_response import StatusGetSegmentSnapshotResponseOrStr


class GetSegmentSnapshotResponse(SdkBaseModel):
    snapshot_id: str = Field(alias="SnapshotId")
    """The unique identifier of the segment snapshot."""

    status: StatusGetSegmentSnapshotResponseOrStr = Field(alias="Status")
    """The status of the asynchronous job for exporting the segment snapshot."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """The status message of the asynchronous job for exporting the segment snapshot."""

    data_format: DataFormatOrStr = Field(alias="DataFormat")
    """The format in which the segment will be exported."""

    encryption_key: Optional[str] = Field(default=UNSET, alias="EncryptionKey")
    """The Amazon Resource Name (ARN) of the KMS key used to encrypt the exported segment."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The Amazon Resource Name (ARN) of the IAM role that allows Customer Profiles service principal to assume the role
    for conducting KMS and S3 operations."""

    destination_uri: Optional[str] = Field(default=UNSET, alias="DestinationUri")
    """The destination to which the segment will be exported. This field must be provided if the request is not
    submitted from the Connect Customer Admin Website."""


class GetSegmentSnapshotResponseDict(TypedDict):
    snapshot_id: str
    status: StatusGetSegmentSnapshotResponseOrStr
    status_message: NotRequired[str]
    data_format: DataFormatOrStr
    encryption_key: NotRequired[str]
    role_arn: NotRequired[str]
    destination_uri: NotRequired[str]
