from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.state_creationinprogress import StateCreationinprogressOrStr


class CreateVocabularyResponse(SdkBaseModel):
    vocabulary_arn: str = Field(alias="VocabularyArn")
    """The Amazon Resource Name (ARN) of the custom vocabulary."""

    vocabulary_id: str = Field(alias="VocabularyId")
    """The identifier of the custom vocabulary."""

    state: StateCreationinprogressOrStr = Field(alias="State")
    """The current state of the custom vocabulary."""


class CreateVocabularyResponseDict(TypedDict):
    vocabulary_arn: str
    vocabulary_id: str
    state: StateCreationinprogressOrStr
