from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataStoreRequest(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Enabled: Set to true to enabled data store for this domain."""


class DataStoreRequestDict(TypedDict):
    enabled: NotRequired[bool]
