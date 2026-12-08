from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_get_calculated_attribute_for_profile_error import (
    BatchGetCalculatedAttributeForProfileError,
    BatchGetCalculatedAttributeForProfileErrorDict,
)
from .calculated_attribute_value import CalculatedAttributeValue, CalculatedAttributeValueDict
from .condition_overrides import ConditionOverrides, ConditionOverridesDict


class BatchGetCalculatedAttributeForProfileResponse(SdkBaseModel):
    errors: Optional[list[BatchGetCalculatedAttributeForProfileError]] = Field(default=UNSET, alias="Errors")
    """List of errors for calculated attribute values that could not be retrieved."""

    calculated_attribute_values: Optional[list[CalculatedAttributeValue]] = Field(
        default=UNSET, alias="CalculatedAttributeValues"
    )
    """List of calculated attribute values retrieved."""

    condition_overrides: Optional[ConditionOverrides] = Field(default=UNSET, alias="ConditionOverrides")


class BatchGetCalculatedAttributeForProfileResponseDict(TypedDict):
    errors: NotRequired[list[BatchGetCalculatedAttributeForProfileErrorDict]]
    calculated_attribute_values: NotRequired[list[CalculatedAttributeValueDict]]
    condition_overrides: NotRequired[ConditionOverridesDict]
