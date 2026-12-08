from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FailedBatchAssociationSummary(SdkBaseModel):
    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the resource that failed to be associated."""

    error_code: Optional[str] = Field(default=UNSET, alias="ErrorCode")
    """The error code indicating why the association failed."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """An error message describing why the association failed."""


class FailedBatchAssociationSummaryDict(TypedDict):
    resource_arn: NotRequired[str]
    error_code: NotRequired[str]
    error_message: NotRequired[str]
