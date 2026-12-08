from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AnalyticsDataInstanceAssociationsRequestBatchDisassociateAnalyticsDataSet(SdkBaseModel):
    data_set_ids: list[str] = Field(alias="DataSetIds")
    """An array of associated dataset identifiers to remove."""

    target_account_id: Optional[str] = Field(default=UNSET, alias="TargetAccountId")
    """The identifier of the target account. Use to disassociate a dataset from a different account than the one
    containing the Connect Customer instance. If not specified, by default this value is the Amazon Web Services account
    that has the Connect Customer instance."""


class AnalyticsDataInstanceAssociationsRequestBatchDisassociateAnalyticsDataSetDict(TypedDict):
    data_set_ids: list[str]
    target_account_id: NotRequired[str]
