from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LayoutConfiguration(SdkBaseModel):
    default_layout: Optional[str] = Field(default=UNSET, alias="defaultLayout")
    """Unique identifier of a layout."""


class LayoutConfigurationDict(TypedDict):
    default_layout: NotRequired[str]
