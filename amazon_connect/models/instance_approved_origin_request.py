from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceApprovedOriginRequest(SdkBaseModel):
    origin: str = Field(alias="Origin")
    """The domain to add to your allow list."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""


class InstanceApprovedOriginRequestDict(TypedDict):
    origin: str
    client_token: NotRequired[str]
