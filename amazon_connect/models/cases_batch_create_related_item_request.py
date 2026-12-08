from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_create_related_item_identifier import BatchCreateRelatedItemIdentifier, BatchCreateRelatedItemIdentifierDict
from .related_item_input_content import RelatedItemInputContent, RelatedItemInputContentDict
from .user_union import UserUnion, UserUnionDict


class CasesBatchCreateRelatedItemRequest(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The unique identifier of the Cases domain."""

    content: RelatedItemInputContent
    """Exactly one member is set."""

    cases: list[BatchCreateRelatedItemIdentifier]
    """The list of cases to associate the related item with. All cases must belong to the same domain."""

    performed_by: Optional[UserUnion] = Field(default=UNSET, alias="performedBy")
    """Exactly one member is set."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs. If you retry a request with the same client token, the service returns the original response
    instead of processing the request again. If you reuse a client token with different request parameters, the request
    fails with a ConflictException."""


class CasesBatchCreateRelatedItemRequestDict(TypedDict):
    domain_id: str
    content: RelatedItemInputContentDict
    cases: list[BatchCreateRelatedItemIdentifierDict]
    performed_by: NotRequired[UserUnionDict]
    client_token: NotRequired[str]
