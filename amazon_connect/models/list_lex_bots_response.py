from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lex_bot import LexBot, LexBotDict


class ListLexBotsResponse(SdkBaseModel):
    lex_bots: Optional[list[LexBot]] = Field(default=UNSET, alias="LexBots")
    """The names and Amazon Web Services Regions of the Amazon Lex bots associated with the specified instance."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListLexBotsResponseDict(TypedDict):
    lex_bots: NotRequired[list[LexBotDict]]
    next_token: NotRequired[str]
