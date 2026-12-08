from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.content_type import ContentTypeOrStr
from .enums.feature_type import FeatureTypeOrStr


class DomainObjectTypeField(SdkBaseModel):
    source: str = Field(alias="Source")
    """The expression that defines how to extract the field value from the source object.>"""

    target: str = Field(alias="Target")
    """The expression that defines where the field value should be placed in the standard domain object."""

    content_type: Optional[ContentTypeOrStr] = Field(default=UNSET, alias="ContentType")
    """The content type of the field."""

    feature_type: Optional[FeatureTypeOrStr] = Field(default=UNSET, alias="FeatureType")
    """The semantic meaning of the field."""


class DomainObjectTypeFieldDict(TypedDict):
    source: str
    target: str
    content_type: NotRequired[ContentTypeOrStr]
    feature_type: NotRequired[FeatureTypeOrStr]
