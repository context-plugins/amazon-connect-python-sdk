from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LanguageConfiguration(SdkBaseModel):
    language_locale: Optional[str] = Field(default=UNSET, alias="LanguageLocale")
    """The language locale setting for conversational analytics."""


class LanguageConfigurationDict(TypedDict):
    language_locale: NotRequired[str]
