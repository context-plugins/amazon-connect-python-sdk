from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.quick_connect_type import QuickConnectTypeOrStr
from .flow_quick_connect_config import FlowQuickConnectConfig, FlowQuickConnectConfigDict
from .phone_number_quick_connect_config import PhoneNumberQuickConnectConfig, PhoneNumberQuickConnectConfigDict
from .queue_quick_connect_config import QueueQuickConnectConfig, QueueQuickConnectConfigDict
from .user_quick_connect_config import UserQuickConnectConfig, UserQuickConnectConfigDict


class QuickConnectConfig(SdkBaseModel):
    quick_connect_type: QuickConnectTypeOrStr = Field(alias="QuickConnectType")
    """The type of quick connect. In the Connect Customer admin website, when you create a quick connect, you are
    prompted to assign one of the following types: Agent (USER), External (PHONE_NUMBER), or Queue (QUEUE)."""

    user_config: Optional[UserQuickConnectConfig] = Field(default=UNSET, alias="UserConfig")
    queue_config: Optional[QueueQuickConnectConfig] = Field(default=UNSET, alias="QueueConfig")
    phone_config: Optional[PhoneNumberQuickConnectConfig] = Field(default=UNSET, alias="PhoneConfig")
    flow_config: Optional[FlowQuickConnectConfig] = Field(default=UNSET, alias="FlowConfig")


class QuickConnectConfigDict(TypedDict):
    quick_connect_type: QuickConnectTypeOrStr
    user_config: NotRequired[UserQuickConnectConfigDict]
    queue_config: NotRequired[QueueQuickConnectConfigDict]
    phone_config: NotRequired[PhoneNumberQuickConnectConfigDict]
    flow_config: NotRequired[FlowQuickConnectConfigDict]
