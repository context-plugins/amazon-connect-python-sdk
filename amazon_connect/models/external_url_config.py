from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExternalUrlConfig(SdkBaseModel):
    access_url: str = Field(alias="AccessUrl")
    """The URL to access the application."""

    approved_origins: Optional[list[str]] = Field(default=UNSET, alias="ApprovedOrigins")
    """Additional URLs to allow list if different than the access URL."""


class ExternalUrlConfigDict(TypedDict):
    access_url: str
    approved_origins: NotRequired[list[str]]
