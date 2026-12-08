from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .quick_connect_config import QuickConnectConfig, QuickConnectConfigDict


class QuickConnectsRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """A unique name of the quick connect."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the quick connect."""

    quick_connect_config: QuickConnectConfig = Field(alias="QuickConnectConfig")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""


class QuickConnectsRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    quick_connect_config: QuickConnectConfigDict
    tags: NotRequired[dict[str, str]]
