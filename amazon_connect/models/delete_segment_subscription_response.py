from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteSegmentSubscriptionResponse(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    """A confirmation message indicating the subscription was deleted successfully."""


class DeleteSegmentSubscriptionResponseDict(TypedDict):
    message: NotRequired[str]
