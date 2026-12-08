from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IframeConfig(SdkBaseModel):
    allow: Optional[list[str]] = Field(default=UNSET, alias="Allow")
    """The list of features that are allowed in the iframe."""

    sandbox: Optional[list[str]] = Field(default=UNSET, alias="Sandbox")
    """The list of sandbox attributes for the iframe."""


class IframeConfigDict(TypedDict):
    allow: NotRequired[list[str]]
    sandbox: NotRequired[list[str]]
