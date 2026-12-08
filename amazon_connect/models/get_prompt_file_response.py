from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetPromptFileResponse(SdkBaseModel):
    prompt_presigned_url: Optional[str] = Field(default=UNSET, alias="PromptPresignedUrl")
    """A generated URL to the prompt that can be given to an unauthorized user so they can access the prompt in S3."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The timestamp when this resource was last modified."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The Amazon Web Services Region where this resource was last modified."""


class GetPromptFileResponseDict(TypedDict):
    prompt_presigned_url: NotRequired[str]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]
