from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .quick_connect_config import QuickConnectConfig, QuickConnectConfigDict


class QuickConnectsConfigRequest(SdkBaseModel):
    quick_connect_config: QuickConnectConfig = Field(alias="QuickConnectConfig")


class QuickConnectsConfigRequestDict(TypedDict):
    quick_connect_config: QuickConnectConfigDict
