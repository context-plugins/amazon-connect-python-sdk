from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PromptsRequestUpdatePrompt(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the prompt."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the prompt."""

    s3_uri: Optional[str] = Field(default=UNSET, alias="S3Uri")
    """The URI for the S3 bucket where the prompt is stored. You can provide S3 pre-signed URLs returned by the
    GetPromptFile API instead of providing S3 URIs."""


class PromptsRequestUpdatePromptDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    s3_uri: NotRequired[str]
