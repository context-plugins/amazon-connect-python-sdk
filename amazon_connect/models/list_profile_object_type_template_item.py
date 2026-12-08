from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListProfileObjectTypeTemplateItem(SdkBaseModel):
    template_id: Optional[str] = Field(default=UNSET, alias="TemplateId")
    """A unique identifier for the object template."""

    source_name: Optional[str] = Field(default=UNSET, alias="SourceName")
    """The name of the source of the object template."""

    source_object: Optional[str] = Field(default=UNSET, alias="SourceObject")
    """The source of the object template."""


class ListProfileObjectTypeTemplateItemDict(TypedDict):
    template_id: NotRequired[str]
    source_name: NotRequired[str]
    source_object: NotRequired[str]
