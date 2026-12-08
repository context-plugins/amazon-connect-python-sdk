from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .vocabulary import Vocabulary, VocabularyDict


class DescribeVocabularyResponse(SdkBaseModel):
    vocabulary: Vocabulary = Field(alias="Vocabulary")


class DescribeVocabularyResponseDict(TypedDict):
    vocabulary: VocabularyDict
