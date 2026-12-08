from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PromptsRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the prompt."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the prompt."""

    s3_uri: str = Field(alias="S3Uri")
    """The URI for the S3 bucket where the prompt is stored. You can provide S3 pre-signed URLs returned by the
    GetPromptFile API instead of providing S3 URIs."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""


class PromptsRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    s3_uri: str
    tags: NotRequired[dict[str, str]]
