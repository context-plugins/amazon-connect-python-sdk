from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PhoneNumberQuickConnectConfig(SdkBaseModel):
    phone_number: str = Field(alias="PhoneNumber")
    """The phone number in E.164 format."""


class PhoneNumberQuickConnectConfigDict(TypedDict):
    phone_number: str
