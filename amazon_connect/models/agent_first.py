from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .preview import Preview, PreviewDict


class AgentFirst(SdkBaseModel):
    preview: Optional[Preview] = Field(default=UNSET, alias="Preview")


class AgentFirstDict(TypedDict):
    preview: NotRequired[PreviewDict]
