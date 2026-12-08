from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .calculation_component import CalculationComponent, CalculationComponentDict


class MetricCalculation(SdkBaseModel):
    calculation_components: list[CalculationComponent] = Field(alias="CalculationComponents")
    """The list of component metrics referenced in the calculation formula. Each component has an alias used in the
    formula expression."""

    calculation: str = Field(alias="Calculation")
    """The formula expression that defines how the metric is calculated. Uses component aliases (for example, 100 *
    SUM(M1) / SUM(M2))."""


class MetricCalculationDict(TypedDict):
    calculation_components: list[CalculationComponentDict]
    calculation: str
