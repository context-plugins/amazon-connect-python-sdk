from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .condition_amazon_connect_service_operations_api import (
    ConditionAmazonConnectServiceOperationsApi,
    ConditionAmazonConnectServiceOperationsApiDict,
)
from .enums.target_list_type import TargetListTypeOrStr


class ListCondition(SdkBaseModel):
    target_list_type: Optional[TargetListTypeOrStr] = Field(default=UNSET, alias="TargetListType")
    """The type of target list that will be used to filter the users."""

    conditions: Optional[list[ConditionAmazonConnectServiceOperationsApi]] = Field(default=UNSET, alias="Conditions")
    """A list of Condition objects which would be applied together with an AND condition."""


class ListConditionDict(TypedDict):
    target_list_type: NotRequired[TargetListTypeOrStr]
    conditions: NotRequired[list[ConditionAmazonConnectServiceOperationsApiDict]]
