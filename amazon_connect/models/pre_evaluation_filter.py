from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.resource_type_pre_evaluation_filter import ResourceTypePreEvaluationFilterOrStr


class PreEvaluationFilter(SdkBaseModel):
    resource_type: ResourceTypePreEvaluationFilterOrStr = Field(alias="ResourceType")
    """The type of resource to filter on. Valid values: CONTACT - Filter on attributes of the contact, such as tags
    assigned to the contact. CONTACT_EVALUATION - Filter on attributes of the contact evaluation, such as tags assigned
    to the contact evaluation, for rules triggered on the OnContactEvaluationSubmit event source."""

    filter_type: Literal["TAG"] = Field(default="TAG", alias="FilterType")
    """The type of filter to apply. Valid values: TAG."""

    filter_key: str = Field(alias="FilterKey")
    """The key of the attribute to filter on. For tag filters, this is the tag key."""

    filter_value: str = Field(alias="FilterValue")
    """The value to match against. For tag filters, this is the tag value."""

    operator: Literal["EQUALS"] = Field(default="EQUALS", alias="Operator")
    """The comparison operator for the filter condition. Valid values: EQUALS."""


class PreEvaluationFilterDict(TypedDict):
    resource_type: ResourceTypePreEvaluationFilterOrStr
    filter_type: Literal["TAG"]
    filter_key: str
    filter_value: str
    operator: Literal["EQUALS"]
