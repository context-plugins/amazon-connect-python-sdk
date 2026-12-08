from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetContactAttributesResponse(SdkBaseModel):
    attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="Attributes")
    """Information about the attributes."""


class GetContactAttributesResponseDict(TypedDict):
    attributes: NotRequired[dict[str, str]]
