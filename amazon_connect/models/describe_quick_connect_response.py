from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .quick_connect import QuickConnect, QuickConnectDict


class DescribeQuickConnectResponse(SdkBaseModel):
    quick_connect: Optional[QuickConnect] = Field(default=UNSET, alias="QuickConnect")


class DescribeQuickConnectResponseDict(TypedDict):
    quick_connect: NotRequired[QuickConnectDict]
