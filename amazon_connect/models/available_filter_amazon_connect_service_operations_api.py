from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_available_filter import TypeAvailableFilterOrStr


class AvailableFilterAmazonConnectServiceOperationsApi(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the filter."""

    type_: Optional[TypeAvailableFilterOrStr] = Field(default=UNSET, alias="Type")
    """The type of the filter. Valid values: METRIC_LEVEL | RESOURCE_LEVEL."""


class AvailableFilterAmazonConnectServiceOperationsApiDict(TypedDict):
    id: NotRequired[str]
    type_: NotRequired[TypeAvailableFilterOrStr]
