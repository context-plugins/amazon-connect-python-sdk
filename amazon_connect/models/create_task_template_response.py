from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateTaskTemplateResponse(SdkBaseModel):
    id: str = Field(alias="Id")
    """The identifier of the task template resource."""

    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) for the task template resource."""


class CreateTaskTemplateResponseDict(TypedDict):
    id: str
    arn: str
