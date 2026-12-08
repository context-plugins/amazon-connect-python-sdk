from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.connect_campaigns_access_denied_exception import ConnectCampaignsAccessDeniedException
from ..models.connect_campaigns_internal_server_exception import ConnectCampaignsInternalServerException
from ..models.connect_campaigns_resource_not_found_exception import ConnectCampaignsResourceNotFoundException
from ..models.connect_campaigns_validation_exception import ConnectCampaignsValidationException

GetInstanceOnboardingJobStatus1ErrorBody: TypeAlias = (
    ConnectCampaignsValidationException
    | ConnectCampaignsAccessDeniedException
    | ConnectCampaignsResourceNotFoundException
    | ConnectCampaignsInternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _GetInstanceOnboardingJobStatus1Error:
    def map(self, status_code: int, content: bytes) -> GetInstanceOnboardingJobStatus1ErrorBody:
        match status_code:
            case 400:
                return decode_json[ConnectCampaignsValidationException](content)
            case 403:
                return decode_json[ConnectCampaignsAccessDeniedException](content)
            case 404:
                return decode_json[ConnectCampaignsResourceNotFoundException](content)
            case 500:
                return decode_json[ConnectCampaignsInternalServerException](content)
            case _:
                return RawError(status_code, content)


get_instance_onboarding_job_status1_error_mapper: Final[
    ErrorMapper[GetInstanceOnboardingJobStatus1ErrorBody]
] = _GetInstanceOnboardingJobStatus1Error()
