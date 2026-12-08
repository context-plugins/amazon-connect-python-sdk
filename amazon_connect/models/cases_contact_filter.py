from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CasesContactFilter(SdkBaseModel):
    channel: Optional[list[str]] = UNSET
    """A list of channels to filter on for related items of type Contact."""

    contact_arn: Optional[str] = Field(default=UNSET, alias="contactArn")
    """A unique identifier of a contact in Connect Customer."""


class CasesContactFilterDict(TypedDict):
    channel: NotRequired[list[str]]
    contact_arn: NotRequired[str]
