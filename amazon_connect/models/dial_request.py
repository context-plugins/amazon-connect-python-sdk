from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class DialRequest(SdkBaseModel):
    client_token: str = Field(alias="clientToken")
    phone_number: str = Field(alias="phoneNumber")
    expiration_time: RFC3339DateTime = Field(alias="expirationTime")
    attributes: dict[str, str]


class DialRequestDict(TypedDict):
    client_token: str
    phone_number: str
    expiration_time: RFC3339DateTime
    attributes: dict[str, str]
