from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .readiness import Readiness, ReadinessDict


class DataStoreResponse(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """True if data store is enabled for this domain"""

    readiness: Optional[Readiness] = Field(default=UNSET, alias="Readiness")


class DataStoreResponseDict(TypedDict):
    enabled: NotRequired[bool]
    readiness: NotRequired[ReadinessDict]
