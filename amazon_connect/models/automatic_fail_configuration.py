from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AutomaticFailConfiguration(SdkBaseModel):
    target_section: Optional[str] = Field(default=UNSET, alias="TargetSection")
    """The referenceId of the target section for auto failure."""


class AutomaticFailConfigurationDict(TypedDict):
    target_section: NotRequired[str]
