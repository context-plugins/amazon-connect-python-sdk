from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reference import Reference, ReferenceDict


class TaskActionDefinition(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name. Supports variable injection. For more information, see JSONPath reference in the Connect Customer
    Administrators Guide."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description. Supports variable injection. For more information, see JSONPath reference in the Connect
    Customer Administrators Guide."""

    contact_flow_id: str = Field(alias="ContactFlowId")
    """The identifier of the flow."""

    references: Optional[dict[str, Reference]] = Field(default=UNSET, alias="References")
    """Information about the reference when the referenceType is URL. Otherwise, null. (Supports variable injection in
    the Value field.)"""


class TaskActionDefinitionDict(TypedDict):
    name: str
    description: NotRequired[str]
    contact_flow_id: str
    references: NotRequired[dict[str, ReferenceDict]]
