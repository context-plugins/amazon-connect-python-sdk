from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_endpoint import TypeEndpointOrStr


class Endpoint(SdkBaseModel):
    type_: Optional[TypeEndpointOrStr] = Field(default=UNSET, alias="Type")
    """Type of the endpoint."""

    address: Optional[str] = Field(default=UNSET, alias="Address")
    """Address of the endpoint."""


class EndpointDict(TypedDict):
    type_: NotRequired[TypeEndpointOrStr]
    address: NotRequired[str]
