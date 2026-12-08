from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateTrafficDistributionGroupResponse(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the traffic distribution group. This can be the ID or the ARN of the traffic distribution
    group."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the traffic distribution group."""


class CreateTrafficDistributionGroupResponseDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
