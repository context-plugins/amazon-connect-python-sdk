from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .external_url_config import ExternalUrlConfig, ExternalUrlConfigDict


class ApplicationSourceConfig(SdkBaseModel):
    external_url_config: Optional[ExternalUrlConfig] = Field(default=UNSET, alias="ExternalUrlConfig")


class ApplicationSourceConfigDict(TypedDict):
    external_url_config: NotRequired[ExternalUrlConfigDict]
