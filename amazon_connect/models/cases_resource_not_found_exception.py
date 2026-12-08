from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CasesResourceNotFoundException(SdkBaseModel):
    message: str
    resource_id: str = Field(alias="resourceId")
    """Unique identifier of the resource affected."""

    resource_type: str = Field(alias="resourceType")
    """Type of the resource affected."""


class CasesResourceNotFoundExceptionDict(TypedDict):
    message: str
    resource_id: str
    resource_type: str
