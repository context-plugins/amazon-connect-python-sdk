from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateTemplateResponse(SdkBaseModel):
    template_id: str = Field(alias="templateId")
    """A unique identifier of a template."""

    template_arn: str = Field(alias="templateArn")
    """The Amazon Resource Name (ARN) of the newly created template."""


class CreateTemplateResponseDict(TypedDict):
    template_id: str
    template_arn: str
