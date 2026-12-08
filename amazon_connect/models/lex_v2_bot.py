from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LexV2Bot(SdkBaseModel):
    alias_arn: Optional[str] = Field(default=UNSET, alias="AliasArn")
    """The Amazon Resource Name (ARN) of the Amazon Lex V2 bot."""


class LexV2BotDict(TypedDict):
    alias_arn: NotRequired[str]
