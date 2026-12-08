from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .view import View, ViewDict


class CreateViewResponse(SdkBaseModel):
    view: Optional[View] = Field(default=UNSET, alias="View")


class CreateViewResponseDict(TypedDict):
    view: NotRequired[ViewDict]
