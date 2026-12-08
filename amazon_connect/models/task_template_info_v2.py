from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TaskTemplateInfoV2(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the task template used to create this contact."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the task template used to create this contact."""


class TaskTemplateInfoV2Dict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
