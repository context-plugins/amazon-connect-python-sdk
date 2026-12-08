from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.language_code import LanguageCodeOrStr
from .enums.state_creationinprogress import StateCreationinprogressOrStr


class VocabularySummaryRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return per page."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""

    state: Optional[StateCreationinprogressOrStr] = Field(default=UNSET, alias="State")
    """The current state of the custom vocabulary."""

    name_starts_with: Optional[str] = Field(default=UNSET, alias="NameStartsWith")
    """The starting pattern of the name of the vocabulary."""

    language_code: Optional[LanguageCodeOrStr] = Field(default=UNSET, alias="LanguageCode")
    """The language code of the vocabulary entries. For a list of languages and their corresponding language codes, see
    What is Amazon Transcribe?"""


class VocabularySummaryRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    state: NotRequired[StateCreationinprogressOrStr]
    name_starts_with: NotRequired[str]
    language_code: NotRequired[LanguageCodeOrStr]
