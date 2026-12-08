from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enrollment_job_fraud_detection_config import (
    EnrollmentJobFraudDetectionConfig,
    EnrollmentJobFraudDetectionConfigDict,
)


class EnrollmentConfig(SdkBaseModel):
    existing_enrollment_action: Optional[str] = Field(default=UNSET, alias="ExistingEnrollmentAction")
    """The action to take when the specified speaker is already enrolled in the specified domain. The default value is
    SKIP, which skips the enrollment for the existing speaker. Setting the value to OVERWRITE replaces the existing
    voice prints and enrollment audio stored for that speaker with new data generated from the latest audio."""

    fraud_detection_config: Optional[EnrollmentJobFraudDetectionConfig] = Field(
        default=UNSET, alias="FraudDetectionConfig"
    )


class EnrollmentConfigDict(TypedDict):
    existing_enrollment_action: NotRequired[str]
    fraud_detection_config: NotRequired[EnrollmentJobFraudDetectionConfigDict]
