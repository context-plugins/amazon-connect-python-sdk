from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InputPredefinedAttributeConfiguration(SdkBaseModel):
    enable_value_validation_on_association: Optional[bool] = Field(
        default=UNSET, alias="EnableValueValidationOnAssociation"
    )
    """When this parameter is set to true, Connect Customer enforces strict validation on the specific values, if the
    values are predefined in attributes. The contact will store only valid and predefined values for the predefined
    attribute key."""


class InputPredefinedAttributeConfigurationDict(TypedDict):
    enable_value_validation_on_association: NotRequired[bool]
