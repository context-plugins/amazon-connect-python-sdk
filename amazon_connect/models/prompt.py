from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Prompt(SdkBaseModel):
    prompt_arn: Optional[str] = Field(default=UNSET, alias="PromptARN")
    """The Amazon Resource Name (ARN) of the prompt."""

    prompt_id: Optional[str] = Field(default=UNSET, alias="PromptId")
    """A unique identifier for the prompt."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the prompt."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the prompt."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The timestamp when this resource was last modified."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The Amazon Web Services Region where this resource was last modified."""


class PromptDict(TypedDict):
    prompt_arn: NotRequired[str]
    prompt_id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]
