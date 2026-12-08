from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExtractionDefinitionDisplay(SdkBaseModel):
    label: Optional[str] = Field(default=UNSET, alias="Label")
    """The label displayed in the agent workspace for this extraction definition."""


class ExtractionDefinitionDisplayDict(TypedDict):
    label: NotRequired[str]
