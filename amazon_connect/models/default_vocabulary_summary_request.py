from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.language_code import LanguageCodeOrStr


class DefaultVocabularySummaryRequest(SdkBaseModel):
    language_code: Optional[LanguageCodeOrStr] = Field(default=UNSET, alias="LanguageCode")
    """The language code of the vocabulary entries. For a list of languages and their corresponding language codes, see
    What is Amazon Transcribe?"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return per page."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""


class DefaultVocabularySummaryRequestDict(TypedDict):
    language_code: NotRequired[LanguageCodeOrStr]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
