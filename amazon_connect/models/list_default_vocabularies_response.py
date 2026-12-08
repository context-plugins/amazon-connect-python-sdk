from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .default_vocabulary import DefaultVocabulary, DefaultVocabularyDict


class ListDefaultVocabulariesResponse(SdkBaseModel):
    default_vocabulary_list: list[DefaultVocabulary] = Field(alias="DefaultVocabularyList")
    """A list of default vocabularies."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListDefaultVocabulariesResponseDict(TypedDict):
    default_vocabulary_list: list[DefaultVocabularyDict]
    next_token: NotRequired[str]
