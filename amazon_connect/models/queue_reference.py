from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class QueueReference(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the queue."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the queue."""


class QueueReferenceDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
