from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vocabulary_summary import VocabularySummary, VocabularySummaryDict


class SearchVocabulariesResponse(SdkBaseModel):
    vocabulary_summary_list: Optional[list[VocabularySummary]] = Field(default=UNSET, alias="VocabularySummaryList")
    """The list of the available custom vocabularies."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class SearchVocabulariesResponseDict(TypedDict):
    vocabulary_summary_list: NotRequired[list[VocabularySummaryDict]]
    next_token: NotRequired[str]
