from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.language_code import LanguageCodeOrStr


class VocabularyRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs. If a create request is received more than once with same client token, subsequent requests
    return the previous response without creating a vocabulary again."""

    vocabulary_name: str = Field(alias="VocabularyName")
    """A unique name of the custom vocabulary."""

    language_code: LanguageCodeOrStr = Field(alias="LanguageCode")
    """The language code of the vocabulary entries. For a list of languages and their corresponding language codes, see
    What is Amazon Transcribe?"""

    content: str = Field(alias="Content")
    """The content of the custom vocabulary in plain-text format with a table of values. Each row in the table
    represents a word or a phrase, described with Phrase, IPA, SoundsLike, and DisplayAs fields. Separate the fields
    with TAB characters. The size limit is 50KB. For more information, see Create a custom vocabulary using a table."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""


class VocabularyRequestDict(TypedDict):
    client_token: NotRequired[str]
    vocabulary_name: str
    language_code: LanguageCodeOrStr
    content: str
    tags: NotRequired[dict[str, str]]
