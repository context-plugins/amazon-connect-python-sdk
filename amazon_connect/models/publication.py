from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Publication(SdkBaseModel):
    event: str = Field(alias="Event")
    """The name of the publication."""

    schema_value: str = Field(alias="Schema")
    """The JSON schema of the publication event."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the publication."""


class PublicationDict(TypedDict):
    event: str
    schema_value: str
    description: NotRequired[str]
