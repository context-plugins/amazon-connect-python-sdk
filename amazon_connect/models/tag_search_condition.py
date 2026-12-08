from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.tag_key_comparison_type import TagKeyComparisonTypeOrStr
from .enums.tag_value_comparison_type import TagValueComparisonTypeOrStr


class TagSearchCondition(SdkBaseModel):
    tag_key: Optional[str] = Field(default=UNSET, alias="tagKey")
    """The tag key used in the tag search condition."""

    tag_value: Optional[str] = Field(default=UNSET, alias="tagValue")
    """The tag value used in the tag search condition."""

    tag_key_comparison_type: Optional[TagKeyComparisonTypeOrStr] = Field(default=UNSET, alias="tagKeyComparisonType")
    """The type of comparison to be made when evaluating the tag key in tag search condition."""

    tag_value_comparison_type: Optional[TagValueComparisonTypeOrStr] = Field(
        default=UNSET, alias="tagValueComparisonType"
    )
    """The type of comparison to be made when evaluating the tag value in tag search condition."""


class TagSearchConditionDict(TypedDict):
    tag_key: NotRequired[str]
    tag_value: NotRequired[str]
    tag_key_comparison_type: NotRequired[TagKeyComparisonTypeOrStr]
    tag_value_comparison_type: NotRequired[TagValueComparisonTypeOrStr]
