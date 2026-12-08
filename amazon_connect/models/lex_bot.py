from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LexBot(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the Amazon Lex bot."""

    lex_region: str = Field(alias="LexRegion")
    """The Amazon Web Services Region where the Amazon Lex bot was created."""


class LexBotDict(TypedDict):
    name: str
    lex_region: str
