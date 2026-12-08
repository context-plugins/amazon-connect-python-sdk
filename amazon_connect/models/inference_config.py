from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InferenceConfig(SdkBaseModel):
    min_provisioned_tps: Optional[int] = Field(default=UNSET, alias="MinProvisionedTPS")
    """The minimum provisioned transactions per second (TPS) that the recommender supports. The default value is 1. A
    high MinProvisionedTPS will increase your cost."""


class InferenceConfigDict(TypedDict):
    min_provisioned_tps: NotRequired[int]
