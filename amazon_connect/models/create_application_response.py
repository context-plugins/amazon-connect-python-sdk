from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateApplicationResponse(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the Application."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """A unique identifier for the Application."""


class CreateApplicationResponseDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
