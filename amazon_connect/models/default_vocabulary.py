from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.language_code import LanguageCodeOrStr


class DefaultVocabulary(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    language_code: LanguageCodeOrStr = Field(alias="LanguageCode")
    """The language code of the vocabulary entries. For a list of languages and their corresponding language codes, see
    What is Amazon Transcribe?"""

    vocabulary_id: str = Field(alias="VocabularyId")
    """The identifier of the custom vocabulary."""

    vocabulary_name: str = Field(alias="VocabularyName")
    """A unique name of the custom vocabulary."""


class DefaultVocabularyDict(TypedDict):
    instance_id: str
    language_code: LanguageCodeOrStr
    vocabulary_id: str
    vocabulary_name: str
