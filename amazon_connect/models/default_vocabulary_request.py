from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DefaultVocabularyRequest(SdkBaseModel):
    vocabulary_id: Optional[str] = Field(default=UNSET, alias="VocabularyId")
    """The identifier of the custom vocabulary. If this is empty, the default is set to none."""


class DefaultVocabularyRequestDict(TypedDict):
    vocabulary_id: NotRequired[str]
