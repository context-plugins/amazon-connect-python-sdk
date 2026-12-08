from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AnalyticsDataInstanceAssociationRequestDisassociateAnalyticsDataSet(SdkBaseModel):
    data_set_id: str = Field(alias="DataSetId")
    """The identifier of the dataset to remove."""

    target_account_id: Optional[str] = Field(default=UNSET, alias="TargetAccountId")
    """The identifier of the target account. Use to associate a dataset to a different account than the one containing
    the Connect Customer instance. If not specified, by default this value is the Amazon Web Services account that has
    the Connect Customer instance."""


class AnalyticsDataInstanceAssociationRequestDisassociateAnalyticsDataSetDict(TypedDict):
    data_set_id: str
    target_account_id: NotRequired[str]
