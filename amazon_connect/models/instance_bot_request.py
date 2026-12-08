from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lex_bot import LexBot, LexBotDict
from .lex_v2_bot import LexV2Bot, LexV2BotDict


class InstanceBotRequest(SdkBaseModel):
    lex_bot: Optional[LexBot] = Field(default=UNSET, alias="LexBot")
    lex_v2_bot: Optional[LexV2Bot] = Field(default=UNSET, alias="LexV2Bot")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""


class InstanceBotRequestDict(TypedDict):
    lex_bot: NotRequired[LexBotDict]
    lex_v2_bot: NotRequired[LexV2BotDict]
    client_token: NotRequired[str]
