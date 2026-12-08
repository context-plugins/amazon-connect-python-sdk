from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_handling import ContactHandling, ContactHandlingDict


class ApplicationConfig(SdkBaseModel):
    contact_handling: Optional[ContactHandling] = Field(default=UNSET, alias="ContactHandling")


class ApplicationConfigDict(TypedDict):
    contact_handling: NotRequired[ContactHandlingDict]
