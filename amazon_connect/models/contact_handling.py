from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.scope import ScopeOrStr


class ContactHandling(SdkBaseModel):
    scope: Optional[ScopeOrStr] = Field(default=UNSET, alias="Scope")
    """Indicates whether the application refreshes for each contact or refreshes only with each new browser session."""


class ContactHandlingDict(TypedDict):
    scope: NotRequired[ScopeOrStr]
