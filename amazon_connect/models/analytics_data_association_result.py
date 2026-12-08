from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AnalyticsDataAssociationResult(SdkBaseModel):
    data_set_id: Optional[str] = Field(default=UNSET, alias="DataSetId")
    """The identifier of the dataset."""

    target_account_id: Optional[str] = Field(default=UNSET, alias="TargetAccountId")
    """The identifier of the target account."""

    resource_share_id: Optional[str] = Field(default=UNSET, alias="ResourceShareId")
    """The Resource Access Manager share ID."""

    resource_share_arn: Optional[str] = Field(default=UNSET, alias="ResourceShareArn")
    """The Amazon Resource Name (ARN) of the Resource Access Manager share."""

    resource_share_status: Optional[str] = Field(default=UNSET, alias="ResourceShareStatus")
    """The Amazon Web Services Resource Access Manager status of association."""


class AnalyticsDataAssociationResultDict(TypedDict):
    data_set_id: NotRequired[str]
    target_account_id: NotRequired[str]
    resource_share_id: NotRequired[str]
    resource_share_arn: NotRequired[str]
    resource_share_status: NotRequired[str]
