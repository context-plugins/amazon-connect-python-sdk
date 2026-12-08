from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .number_condition import NumberCondition, NumberConditionDict
from .string_condition import StringCondition, StringConditionDict


class ConditionAmazonConnectServiceOperationsApi(SdkBaseModel):
    string_condition: Optional[StringCondition] = Field(default=UNSET, alias="StringCondition")
    number_condition: Optional[NumberCondition] = Field(default=UNSET, alias="NumberCondition")


class ConditionAmazonConnectServiceOperationsApiDict(TypedDict):
    string_condition: NotRequired[StringConditionDict]
    number_condition: NotRequired[NumberConditionDict]
