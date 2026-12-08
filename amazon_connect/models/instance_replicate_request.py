from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceReplicateRequest(SdkBaseModel):
    replica_region: str = Field(alias="ReplicaRegion")
    """The Amazon Web Services Region where to replicate the Connect Customer instance."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""

    replica_alias: Optional[str] = Field(default=UNSET, alias="ReplicaAlias")
    """The alias for the replicated instance. The ReplicaAlias must be unique."""


class InstanceReplicateRequestDict(TypedDict):
    replica_region: str
    client_token: NotRequired[str]
    replica_alias: NotRequired[str]
