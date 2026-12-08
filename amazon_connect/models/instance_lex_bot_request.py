from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lex_bot import LexBot, LexBotDict


class InstanceLexBotRequest(SdkBaseModel):
    lex_bot: LexBot = Field(alias="LexBot")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""


class InstanceLexBotRequestDict(TypedDict):
    lex_bot: LexBotDict
    client_token: NotRequired[str]
