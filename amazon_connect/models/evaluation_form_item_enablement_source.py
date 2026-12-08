from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EvaluationFormItemEnablementSource(SdkBaseModel):
    type_: Literal["QUESTION_REF_ID"] = Field(default="QUESTION_REF_ID", alias="Type")
    """A type of source item."""

    ref_id: Optional[str] = Field(default=UNSET, alias="RefId")
    """A referenceId of the source item."""


class EvaluationFormItemEnablementSourceDict(TypedDict):
    type_: Literal["QUESTION_REF_ID"]
    ref_id: NotRequired[str]
