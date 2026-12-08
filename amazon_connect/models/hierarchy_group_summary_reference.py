from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HierarchyGroupSummaryReference(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The unique identifier for the hierarchy group."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) for the hierarchy group."""


class HierarchyGroupSummaryReferenceDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
