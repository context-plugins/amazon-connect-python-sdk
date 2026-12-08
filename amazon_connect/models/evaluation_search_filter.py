from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_evaluation_attribute_filter import ContactEvaluationAttributeFilter, ContactEvaluationAttributeFilterDict
from .control_plane_attribute_filter import ControlPlaneAttributeFilter, ControlPlaneAttributeFilterDict


class EvaluationSearchFilter(SdkBaseModel):
    attribute_filter: Optional[ControlPlaneAttributeFilter] = Field(default=UNSET, alias="AttributeFilter")
    contact_evaluation_attribute_filter: Optional[ContactEvaluationAttributeFilter] = Field(
        default=UNSET, alias="ContactEvaluationAttributeFilter"
    )


class EvaluationSearchFilterDict(TypedDict):
    attribute_filter: NotRequired[ControlPlaneAttributeFilterDict]
    contact_evaluation_attribute_filter: NotRequired[ContactEvaluationAttributeFilterDict]
