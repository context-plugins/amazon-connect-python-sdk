from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.language_code import LanguageCodeOrStr
from .enums.state_creationinprogress import StateCreationinprogressOrStr


class VocabularySummary(SdkBaseModel):
    name: str = Field(alias="Name")
    """A unique name of the custom vocabulary."""

    id: str = Field(alias="Id")
    """The identifier of the custom vocabulary."""

    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) of the custom vocabulary."""

    language_code: LanguageCodeOrStr = Field(alias="LanguageCode")
    """The language code of the vocabulary entries. For a list of languages and their corresponding language codes, see
    What is Amazon Transcribe?"""

    state: StateCreationinprogressOrStr = Field(alias="State")
    """The current state of the custom vocabulary."""

    last_modified_time: RFC3339DateTime = Field(alias="LastModifiedTime")
    """The timestamp when the custom vocabulary was last modified."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="FailureReason")
    """The reason why the custom vocabulary was not created."""


class VocabularySummaryDict(TypedDict):
    name: str
    id: str
    arn: str
    language_code: LanguageCodeOrStr
    state: StateCreationinprogressOrStr
    last_modified_time: RFC3339DateTime
    failure_reason: NotRequired[str]
