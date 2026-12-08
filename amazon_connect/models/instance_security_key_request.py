from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceSecurityKeyRequest(SdkBaseModel):
    key: str = Field(alias="Key")
    """A valid security key in PEM format as a String."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""


class InstanceSecurityKeyRequestDict(TypedDict):
    key: str
    client_token: NotRequired[str]
