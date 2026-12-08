from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SuccessfulBatchAssociationSummary(SdkBaseModel):
    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the resource that was successfully associated."""


class SuccessfulBatchAssociationSummaryDict(TypedDict):
    resource_arn: NotRequired[str]
