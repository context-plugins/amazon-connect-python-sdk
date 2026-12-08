from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .diversity_config import DiversityConfig, DiversityConfigDict
from .events_config import EventsConfig, EventsConfigDict
from .inference_config import InferenceConfig, InferenceConfigDict


class ProfileRecommenderConfig(SdkBaseModel):
    events_config: Optional[EventsConfig] = Field(default=UNSET, alias="EventsConfig")
    training_frequency: Optional[int] = Field(default=UNSET, alias="TrainingFrequency")
    """How often the recommender should retrain its model with new data. If set to 0, automatic retraining will not be
    enabled."""

    inference_config: Optional[InferenceConfig] = Field(default=UNSET, alias="InferenceConfig")
    included_columns: Optional[dict[str, Any]] = Field(default=UNSET, alias="IncludedColumns")
    """A map of dataset type to a list of column names to train on. The _webAnalytics and _catalogItem keys are
    supported. The column names must be a subset of the columns defined in the recommender schema. If not specified, all
    columns in the schema are used for training. The following columns are always included in training and do not need
    to be specified: Item.Id, EventTimestamp, and EventType for _webAnalytics; Id for _catalogItem. Mutually exclusive
    with ExcludedColumns — both cannot be specified in the same request."""

    excluded_columns: Optional[dict[str, Any]] = Field(default=UNSET, alias="ExcludedColumns")
    """A map of dataset type to a list of column names to exclude from training. The _webAnalytics and _catalogItem keys
    are supported. The column names must be valid columns defined in the recommender schema. All columns in the schema
    except the listed columns will be used for training. The following columns are mandatory and cannot be excluded:
    Item.Id, EventTimestamp, and EventType for _webAnalytics; Id for _catalogItem. Mutually exclusive with
    IncludedColumns — both cannot be specified in the same request."""

    diversity_config: Optional[DiversityConfig] = Field(default=UNSET, alias="DiversityConfig")


class ProfileRecommenderConfigDict(TypedDict):
    events_config: NotRequired[EventsConfigDict]
    training_frequency: NotRequired[int]
    inference_config: NotRequired[InferenceConfigDict]
    included_columns: NotRequired[dict[str, Any]]
    excluded_columns: NotRequired[dict[str, Any]]
    diversity_config: NotRequired[DiversityConfigDict]
