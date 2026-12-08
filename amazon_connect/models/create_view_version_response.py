from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .view import View, ViewDict


class CreateViewVersionResponse(SdkBaseModel):
    view: Optional[View] = Field(default=UNSET, alias="View")


class CreateViewVersionResponseDict(TypedDict):
    view: NotRequired[ViewDict]
