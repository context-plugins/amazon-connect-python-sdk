from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssociateSecurityKeyResponse(SdkBaseModel):
    association_id: Optional[str] = Field(default=UNSET, alias="AssociationId")
    """The existing association identifier that uniquely identifies the resource type and storage config for the given
    instance ID."""


class AssociateSecurityKeyResponseDict(TypedDict):
    association_id: NotRequired[str]
