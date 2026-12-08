from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cases_field_value import CasesFieldValue, CasesFieldValueDict
from .user_union import UserUnion, UserUnionDict


class DomainsCasesRequest(SdkBaseModel):
    template_id: str = Field(alias="templateId")
    """A unique identifier of a template."""

    fields: list[CasesFieldValue]
    """An array of objects with field ID (matching ListFields/DescribeField) and value union data."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""

    performed_by: Optional[UserUnion] = Field(default=UNSET, alias="performedBy")
    """Exactly one member is set."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of key-value pairs that represent tags on a resource. Tags are used to organize, track, or control access
    for this resource."""


class DomainsCasesRequestDict(TypedDict):
    template_id: str
    fields: list[CasesFieldValueDict]
    client_token: NotRequired[str]
    performed_by: NotRequired[UserUnionDict]
    tags: NotRequired[dict[str, str]]
