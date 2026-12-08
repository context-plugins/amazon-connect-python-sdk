from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.quick_connect_type import QuickConnectTypeOrStr


class QuickConnectSummary(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier for the quick connect."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the quick connect."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the quick connect."""

    quick_connect_type: Optional[QuickConnectTypeOrStr] = Field(default=UNSET, alias="QuickConnectType")
    """The type of quick connect. In the Connect Customer admin website, when you create a quick connect, you are
    prompted to assign one of the following types: Agent (USER), External (PHONE_NUMBER), or Queue (QUEUE)."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The timestamp when this resource was last modified."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The Amazon Web Services Region where this resource was last modified."""


class QuickConnectSummaryDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    name: NotRequired[str]
    quick_connect_type: NotRequired[QuickConnectTypeOrStr]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]
