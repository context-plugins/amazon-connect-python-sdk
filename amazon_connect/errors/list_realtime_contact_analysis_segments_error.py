from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.contact_lens_access_denied_exception import ContactLensAccessDeniedException
from ..models.contact_lens_internal_service_exception import ContactLensInternalServiceException
from ..models.contact_lens_invalid_request_exception import ContactLensInvalidRequestException
from ..models.contact_lens_resource_not_found_exception import ContactLensResourceNotFoundException
from ..models.contact_lens_throttling_exception import ContactLensThrottlingException

ListRealtimeContactAnalysisSegmentsErrorBody: TypeAlias = (
    ContactLensInvalidRequestException
    | ContactLensAccessDeniedException
    | ContactLensResourceNotFoundException
    | ContactLensThrottlingException
    | ContactLensInternalServiceException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _ListRealtimeContactAnalysisSegmentsError:
    def map(self, status_code: int, content: bytes) -> ListRealtimeContactAnalysisSegmentsErrorBody:
        match status_code:
            case 400:
                return decode_json[ContactLensInvalidRequestException](content)
            case 403:
                return decode_json[ContactLensAccessDeniedException](content)
            case 404:
                return decode_json[ContactLensResourceNotFoundException](content)
            case 429:
                return decode_json[ContactLensThrottlingException](content)
            case 500:
                return decode_json[ContactLensInternalServiceException](content)
            case _:
                return RawError(status_code, content)


list_realtime_contact_analysis_segments_error_mapper: Final[
    ErrorMapper[ListRealtimeContactAnalysisSegmentsErrorBody]
] = _ListRealtimeContactAnalysisSegmentsError()
