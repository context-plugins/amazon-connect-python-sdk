from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.connect_campaigns_access_denied_exception import ConnectCampaignsAccessDeniedException
from ..models.connect_campaigns_conflict_exception import ConnectCampaignsConflictException
from ..models.connect_campaigns_internal_server_exception import ConnectCampaignsInternalServerException
from ..models.connect_campaigns_resource_not_found_exception import ConnectCampaignsResourceNotFoundException
from ..models.connect_campaigns_throttling_exception import ConnectCampaignsThrottlingException
from ..models.connect_campaigns_validation_exception import ConnectCampaignsValidationException

StartInstanceOnboardingJob1ErrorBody: TypeAlias = (
    ConnectCampaignsValidationException
    | ConnectCampaignsAccessDeniedException
    | ConnectCampaignsResourceNotFoundException
    | ConnectCampaignsConflictException
    | ConnectCampaignsThrottlingException
    | ConnectCampaignsInternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _StartInstanceOnboardingJob1Error:
    def map(self, status_code: int, content: bytes) -> StartInstanceOnboardingJob1ErrorBody:
        match status_code:
            case 400:
                return decode_json[ConnectCampaignsValidationException](content)
            case 403:
                return decode_json[ConnectCampaignsAccessDeniedException](content)
            case 404:
                return decode_json[ConnectCampaignsResourceNotFoundException](content)
            case 409:
                return decode_json[ConnectCampaignsConflictException](content)
            case 429:
                return decode_json[ConnectCampaignsThrottlingException](content)
            case 500:
                return decode_json[ConnectCampaignsInternalServerException](content)
            case _:
                return RawError(status_code, content)


start_instance_onboarding_job1_error_mapper: Final[
    ErrorMapper[StartInstanceOnboardingJob1ErrorBody]
] = _StartInstanceOnboardingJob1Error()
