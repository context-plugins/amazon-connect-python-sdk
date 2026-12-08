from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SecurityProfileItem(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """Id of a security profile item."""


class SecurityProfileItemDict(TypedDict):
    id: NotRequired[str]
