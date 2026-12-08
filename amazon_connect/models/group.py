from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dimension import Dimension, DimensionDict
from .enums.source_type_amazon_connect_service_operations_api import SourceTypeAmazonConnectServiceOperationsApiOrStr
from .enums.type_group import TypeGroupOrStr
from .source_segment import SourceSegment, SourceSegmentDict


class Group(SdkBaseModel):
    dimensions: Optional[list[Dimension]] = Field(default=UNSET, alias="Dimensions")
    """Defines the attributes to segment on."""

    source_segments: Optional[list[SourceSegment]] = Field(default=UNSET, alias="SourceSegments")
    """Defines the starting source of data."""

    source_type: Optional[SourceTypeAmazonConnectServiceOperationsApiOrStr] = Field(default=UNSET, alias="SourceType")
    """Defines how to interact with the source data."""

    type_: Optional[TypeGroupOrStr] = Field(default=UNSET, alias="Type")
    """Defines how to interact with the profiles found in the current filtering."""


class GroupDict(TypedDict):
    dimensions: NotRequired[list[DimensionDict]]
    source_segments: NotRequired[list[SourceSegmentDict]]
    source_type: NotRequired[SourceTypeAmazonConnectServiceOperationsApiOrStr]
    type_: NotRequired[TypeGroupOrStr]
