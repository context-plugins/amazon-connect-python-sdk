from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fraudster import Fraudster, FraudsterDict


class DescribeFraudsterResponse(SdkBaseModel):
    fraudster: Optional[Fraudster] = Field(default=UNSET, alias="Fraudster")


class DescribeFraudsterResponseDict(TypedDict):
    fraudster: NotRequired[FraudsterDict]
