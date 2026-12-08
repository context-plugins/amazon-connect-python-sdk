from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GlobalResiliencyMetadata(SdkBaseModel):
    active_region: Optional[str] = Field(default=UNSET, alias="ActiveRegion")
    """The current AWS region in which the contact is active. This indicates where the contact is being processed in
    real-time."""

    origin_region: Optional[str] = Field(default=UNSET, alias="OriginRegion")
    """The AWS region where the contact was originally created and initiated. This may differ from the ActiveRegion if
    the contact has been transferred across regions."""

    traffic_distribution_group_id: Optional[str] = Field(default=UNSET, alias="TrafficDistributionGroupId")
    """The identifier of the traffic distribution group."""


class GlobalResiliencyMetadataDict(TypedDict):
    active_region: NotRequired[str]
    origin_region: NotRequired[str]
    traffic_distribution_group_id: NotRequired[str]
