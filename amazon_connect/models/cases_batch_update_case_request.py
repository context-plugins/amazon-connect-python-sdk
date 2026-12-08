from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_update_case_identifier import BatchUpdateCaseIdentifier, BatchUpdateCaseIdentifierDict
from .field_value_input import FieldValueInput, FieldValueInputDict
from .user_union import UserUnion, UserUnionDict


class CasesBatchUpdateCaseRequest(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The unique identifier of the Cases domain."""

    cases: list[BatchUpdateCaseIdentifier]
    """The list of cases to update. All cases must belong to the same domain."""

    fields: list[FieldValueInput]
    """An array of objects, each with a fieldIdentifier and a value. You can identify each field by its ID or by its
    name; identifying a field by name is supported only in BatchUpdateCase. The same field values are applied to every
    case in the request. This field must be present, but can be an empty list when you provide the top-level title,
    status, or customerId parameters. Do not include title, status, or customerId in this list; set those values only
    through their top-level parameters. Duplicating them in fields results in a validation error."""

    performed_by: Optional[UserUnion] = Field(default=UNSET, alias="performedBy")
    """Exactly one member is set."""

    title: Optional[str] = UNSET
    """The title to apply to all cases in the request."""

    status: Optional[str] = UNSET
    """The status to apply to all cases in the request."""

    customer_id: Optional[str] = Field(default=UNSET, alias="customerId")
    """The ARN of the customer profile to associate with all cases in the request."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs. If you retry a request with the same client token, the service returns the original response
    instead of processing the request again. If you reuse a client token with different request parameters, the request
    fails with a ConflictException."""


class CasesBatchUpdateCaseRequestDict(TypedDict):
    domain_id: str
    cases: list[BatchUpdateCaseIdentifierDict]
    fields: list[FieldValueInputDict]
    performed_by: NotRequired[UserUnionDict]
    title: NotRequired[str]
    status: NotRequired[str]
    customer_id: NotRequired[str]
    client_token: NotRequired[str]
