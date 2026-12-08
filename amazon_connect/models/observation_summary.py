from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ObservationSummary(SdkBaseModel):
    total_observations: Optional[int] = Field(default=UNSET, alias="TotalObservations")
    """The total number of observations in the test case."""

    observations_passed: Optional[int] = Field(default=UNSET, alias="ObservationsPassed")
    """The number of observations that passed during execution."""

    observations_failed: Optional[int] = Field(default=UNSET, alias="ObservationsFailed")
    """The number of observations that failed during execution."""


class ObservationSummaryDict(TypedDict):
    total_observations: NotRequired[int]
    observations_passed: NotRequired[int]
    observations_failed: NotRequired[int]
