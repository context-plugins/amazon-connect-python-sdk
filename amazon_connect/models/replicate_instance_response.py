from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReplicateInstanceResponse(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the replicated instance. You can find the instanceId in the ARN of the instance. The replicated
    instance has the same identifier as the instance it was replicated from."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the replicated instance."""


class ReplicateInstanceResponseDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
