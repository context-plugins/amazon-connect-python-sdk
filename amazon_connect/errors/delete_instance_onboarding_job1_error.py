from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.connect_campaigns_access_denied_exception import ConnectCampaignsAccessDeniedException
from ..models.connect_campaigns_internal_server_exception import ConnectCampaignsInternalServerException
from ..models.connect_campaigns_resource_not_found_exception import ConnectCampaignsResourceNotFoundException
from ..models.connect_campaigns_validation_exception import ConnectCampaignsValidationException
from ..models.invalid_state_exception import InvalidStateException

DeleteInstanceOnboardingJob1ErrorBody: TypeAlias = (
    ConnectCampaignsValidationException
    | ConnectCampaignsAccessDeniedException
    | ConnectCampaignsResourceNotFoundException
    | InvalidStateException
    | ConnectCampaignsInternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _DeleteInstanceOnboardingJob1Error:
    def map(self, status_code: int, content: bytes) -> DeleteInstanceOnboardingJob1ErrorBody:
        match status_code:
            case 400:
                return decode_json[ConnectCampaignsValidationException](content)
            case 403:
                return decode_json[ConnectCampaignsAccessDeniedException](content)
            case 404:
                return decode_json[ConnectCampaignsResourceNotFoundException](content)
            case 409:
                return decode_json[InvalidStateException](content)
            case 500:
                return decode_json[ConnectCampaignsInternalServerException](content)
            case _:
                return RawError(status_code, content)


delete_instance_onboarding_job1_error_mapper: Final[
    ErrorMapper[DeleteInstanceOnboardingJob1ErrorBody]
] = _DeleteInstanceOnboardingJob1Error()
