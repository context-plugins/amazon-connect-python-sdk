from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AddProfileKeyResponse(SdkBaseModel):
    key_name: Optional[str] = Field(default=UNSET, alias="KeyName")
    """A searchable identifier of a customer profile."""

    values: Optional[list[str]] = Field(default=UNSET, alias="Values")
    """A list of key values."""


class AddProfileKeyResponseDict(TypedDict):
    key_name: NotRequired[str]
    values: NotRequired[list[str]]
