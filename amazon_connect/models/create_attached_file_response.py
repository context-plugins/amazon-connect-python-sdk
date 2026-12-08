from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.file_status_amazon_connect_service_operations_api import FileStatusAmazonConnectServiceOperationsApiOrStr


class CreateAttachedFileResponse(SdkBaseModel):
    file_arn: Optional[str] = Field(default=UNSET, alias="FileArn")
    """The unique identifier of the attached file resource (ARN)."""

    file_id: Optional[str] = Field(default=UNSET, alias="FileId")
    """The unique identifier of the attached file resource."""

    creation_time: Optional[str] = Field(default=UNSET, alias="CreationTime")
    """The time of Creation of the file resource as an ISO timestamp. It's specified in ISO 8601 format:
    yyyy-MM-ddThh:mm:ss.SSSZ. For example, 2024-05-03T02:41:28.172Z."""

    file_status: Optional[FileStatusAmazonConnectServiceOperationsApiOrStr] = Field(default=UNSET, alias="FileStatus")
    """The current status of the attached file. Valid values: PROCESSING | APPROVED | REJECTED | FAILED."""


class CreateAttachedFileResponseDict(TypedDict):
    file_arn: NotRequired[str]
    file_id: NotRequired[str]
    creation_time: NotRequired[str]
    file_status: NotRequired[FileStatusAmazonConnectServiceOperationsApiOrStr]
