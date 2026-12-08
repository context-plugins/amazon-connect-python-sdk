from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PredefinedAttributeConfiguration(SdkBaseModel):
    enable_value_validation_on_association: Optional[bool] = Field(
        default=UNSET, alias="EnableValueValidationOnAssociation"
    )
    """When this parameter is set to true, Connect Customer enforces strict validation on the specific values, if the
    values are predefined in attributes. The contact will store only valid and predefined values for teh predefined
    attribute key."""

    is_read_only: Optional[bool] = Field(default=UNSET, alias="IsReadOnly")
    """A boolean flag used to indicate whether a predefined attribute should be displayed in the Connect Customer admin
    website."""


class PredefinedAttributeConfigurationDict(TypedDict):
    enable_value_validation_on_association: NotRequired[bool]
    is_read_only: NotRequired[bool]
