from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .quick_connect_config import QuickConnectConfig, QuickConnectConfigDict


class QuickConnect(SdkBaseModel):
    quick_connect_arn: Optional[str] = Field(default=UNSET, alias="QuickConnectARN")
    """The Amazon Resource Name (ARN) of the quick connect."""

    quick_connect_id: Optional[str] = Field(default=UNSET, alias="QuickConnectId")
    """The identifier for the quick connect."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the quick connect."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description."""

    quick_connect_config: Optional[QuickConnectConfig] = Field(default=UNSET, alias="QuickConnectConfig")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The timestamp when this resource was last modified."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The Amazon Web Services Region where this resource was last modified."""


class QuickConnectDict(TypedDict):
    quick_connect_arn: NotRequired[str]
    quick_connect_id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    quick_connect_config: NotRequired[QuickConnectConfigDict]
    tags: NotRequired[dict[str, str]]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]
