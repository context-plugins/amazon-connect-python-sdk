from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateQuickConnectResponse(SdkBaseModel):
    quick_connect_arn: Optional[str] = Field(default=UNSET, alias="QuickConnectARN")
    """The Amazon Resource Name (ARN) for the quick connect."""

    quick_connect_id: Optional[str] = Field(default=UNSET, alias="QuickConnectId")
    """The identifier for the quick connect."""


class CreateQuickConnectResponseDict(TypedDict):
    quick_connect_arn: NotRequired[str]
    quick_connect_id: NotRequired[str]
