from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lex_bot import LexBot, LexBotDict
from .lex_v2_bot import LexV2Bot, LexV2BotDict


class LexBotConfig(SdkBaseModel):
    lex_bot: Optional[LexBot] = Field(default=UNSET, alias="LexBot")
    lex_v2_bot: Optional[LexV2Bot] = Field(default=UNSET, alias="LexV2Bot")


class LexBotConfigDict(TypedDict):
    lex_bot: NotRequired[LexBotDict]
    lex_v2_bot: NotRequired[LexV2BotDict]
