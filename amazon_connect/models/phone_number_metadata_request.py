from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PhoneNumberMetadataRequest(SdkBaseModel):
    phone_number_description: Optional[str] = Field(default=UNSET, alias="PhoneNumberDescription")
    """The description of the phone number."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""


class PhoneNumberMetadataRequestDict(TypedDict):
    phone_number_description: NotRequired[str]
    client_token: NotRequired[str]
