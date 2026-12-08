from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssociateAnalyticsDataSetResponse(SdkBaseModel):
    data_set_id: Optional[str] = Field(default=UNSET, alias="DataSetId")
    """The identifier of the dataset that was associated."""

    target_account_id: Optional[str] = Field(default=UNSET, alias="TargetAccountId")
    """The identifier of the target account."""

    resource_share_id: Optional[str] = Field(default=UNSET, alias="ResourceShareId")
    """The Resource Access Manager share ID that is generated."""

    resource_share_arn: Optional[str] = Field(default=UNSET, alias="ResourceShareArn")
    """The Amazon Resource Name (ARN) of the Resource Access Manager share."""


class AssociateAnalyticsDataSetResponseDict(TypedDict):
    data_set_id: NotRequired[str]
    target_account_id: NotRequired[str]
    resource_share_id: NotRequired[str]
    resource_share_arn: NotRequired[str]
