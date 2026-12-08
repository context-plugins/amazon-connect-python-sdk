from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EvaluationFormItemEnablementSourceValue(SdkBaseModel):
    type_: Literal["OPTION_REF_ID"] = Field(default="OPTION_REF_ID", alias="Type")
    """A type of source item value."""

    ref_id: Optional[str] = Field(default=UNSET, alias="RefId")
    """A referenceId of the source value."""


class EvaluationFormItemEnablementSourceValueDict(TypedDict):
    type_: Literal["OPTION_REF_ID"]
    ref_id: NotRequired[str]
