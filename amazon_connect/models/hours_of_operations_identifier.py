from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HoursOfOperationsIdentifier(SdkBaseModel):
    name: str = Field(alias="Name")
    """Name of the hours of operation"""

    id: str = Field(alias="Id")
    """Unique identifier of the hours of operation."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """Amazon Resource Name (ARN) of the hours of operations."""


class HoursOfOperationsIdentifierDict(TypedDict):
    name: str
    id: str
    arn: NotRequired[str]
