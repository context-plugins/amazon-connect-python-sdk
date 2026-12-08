from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fields_configuration import FieldsConfiguration, FieldsConfigurationDict
from .related_items_configuration import RelatedItemsConfiguration, RelatedItemsConfigurationDict
from .user_union import UserUnion, UserUnionDict


class DomainsCasesMergeRequest(SdkBaseModel):
    secondary_case_ids: list[str] = Field(alias="secondaryCaseIds")
    """The unique identifier of the secondary case to merge into the primary case. The secondary case is closed when the
    merge finishes. Specify exactly one case ID."""

    fields_configuration: Optional[list[FieldsConfiguration]] = Field(default=UNSET, alias="fieldsConfiguration")
    """The fields whose values to take from the secondary case. You can only merge custom fields and the following
    system fields: assigned_queue, assigned_user, summary, and case_reason. If you select any other system field, the
    request fails with a ValidationException. For each field that can be merged, the merge works as follows: If you
    select the field, the primary case gets the secondary case's value. If the secondary case's value is empty, the
    primary case's value is cleared. If you don't select the field and the primary case has a value for it, the primary
    case keeps its value. If you don't sel"""

    related_items_configuration: Optional[RelatedItemsConfiguration] = Field(
        default=UNSET, alias="relatedItemsConfiguration"
    )
    performed_by: Optional[UserUnion] = Field(default=UNSET, alias="performedBy")
    """Exactly one member is set."""


class DomainsCasesMergeRequestDict(TypedDict):
    secondary_case_ids: list[str]
    fields_configuration: NotRequired[list[FieldsConfigurationDict]]
    related_items_configuration: NotRequired[RelatedItemsConfigurationDict]
    performed_by: NotRequired[UserUnionDict]
