from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .after_contact_work_config import AfterContactWorkConfig, AfterContactWorkConfigDict
from .enums.channel import ChannelOrStr


class AfterContactWorkConfigPerChannel(SdkBaseModel):
    channel: ChannelOrStr = Field(alias="Channel")
    """The channel for this ACW timeout configuration. Valid values: VOICE, CHAT, TASK, EMAIL."""

    after_contact_work_config: AfterContactWorkConfig = Field(alias="AfterContactWorkConfig")
    agent_first_callback_after_contact_work_config: Optional[AfterContactWorkConfig] = Field(
        default=UNSET, alias="AgentFirstCallbackAfterContactWorkConfig"
    )


class AfterContactWorkConfigPerChannelDict(TypedDict):
    channel: ChannelOrStr
    after_contact_work_config: AfterContactWorkConfigDict
    agent_first_callback_after_contact_work_config: NotRequired[AfterContactWorkConfigDict]
