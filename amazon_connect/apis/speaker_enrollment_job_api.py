from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.describe_speaker_enrollment_job_error import (
    DescribeSpeakerEnrollmentJobErrorBody,
    describe_speaker_enrollment_job_error_mapper,
)
from ..errors.list_speaker_enrollment_jobs_error import (
    ListSpeakerEnrollmentJobsErrorBody,
    list_speaker_enrollment_jobs_error_mapper,
)
from ..errors.start_speaker_enrollment_job_error import (
    StartSpeakerEnrollmentJobErrorBody,
    start_speaker_enrollment_job_error_mapper,
)
from ..models.enums.x_amz_target_amazon_connect_service_speaker_enrollment_job_api import (
    XAmzTargetAmazonConnectServiceSpeakerEnrollmentJobApiOrStr,
)
from ..models.enums.x_amz_target_list_speaker_enrollment_jobs import XAmzTargetListSpeakerEnrollmentJobsOrStr
from ..models.enums.x_amz_target_start_speaker_enrollment_job import XAmzTargetStartSpeakerEnrollmentJobOrStr
from ..server.server import Server


class SpeakerEnrollmentJobApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SpeakerEnrollmentJobApiWithRawResponse(client, server, auth)

    def describe_speaker_enrollment_job(
        self,
        x_amz_target: XAmzTargetAmazonConnectServiceSpeakerEnrollmentJobApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified speaker enrollment job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_speaker_enrollment_job(x_amz_target, request_options=request_options)
        )

    def list_speaker_enrollment_jobs(
        self,
        x_amz_target: XAmzTargetListSpeakerEnrollmentJobsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all the speaker enrollment jobs in the domain with the specified JobStatus. If JobStatus is not
        provided, this lists all jobs with all possible speaker enrollment job statuses.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_speaker_enrollment_jobs(x_amz_target, request_options=request_options)
        )

    def start_speaker_enrollment_job(
        self,
        x_amz_target: XAmzTargetStartSpeakerEnrollmentJobOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Starts a new batch speaker enrollment job using specified details.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.start_speaker_enrollment_job(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> SpeakerEnrollmentJobApiWithRawResponse:
        return self._with_raw_response


class AsyncSpeakerEnrollmentJobApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSpeakerEnrollmentJobApiWithRawResponse(client, server, auth)

    async def describe_speaker_enrollment_job(
        self,
        x_amz_target: XAmzTargetAmazonConnectServiceSpeakerEnrollmentJobApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified speaker enrollment job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_speaker_enrollment_job(x_amz_target, request_options=request_options)
        )

    async def list_speaker_enrollment_jobs(
        self,
        x_amz_target: XAmzTargetListSpeakerEnrollmentJobsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all the speaker enrollment jobs in the domain with the specified JobStatus. If JobStatus is not
        provided, this lists all jobs with all possible speaker enrollment job statuses.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_speaker_enrollment_jobs(x_amz_target, request_options=request_options)
        )

    async def start_speaker_enrollment_job(
        self,
        x_amz_target: XAmzTargetStartSpeakerEnrollmentJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Starts a new batch speaker enrollment job using specified details.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.start_speaker_enrollment_job(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncSpeakerEnrollmentJobApiWithRawResponse:
        return self._with_raw_response


class SpeakerEnrollmentJobApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_speaker_enrollment_job(
        self,
        x_amz_target: XAmzTargetAmazonConnectServiceSpeakerEnrollmentJobApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeSpeakerEnrollmentJobErrorBody]:
        """Describes the specified speaker enrollment job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#DescribeSpeakerEnrollmentJob"),
            headers=[
                param[XAmzTargetAmazonConnectServiceSpeakerEnrollmentJobApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_speaker_enrollment_job_error_mapper,
            request_options=request_options,
        )

    def list_speaker_enrollment_jobs(
        self,
        x_amz_target: XAmzTargetListSpeakerEnrollmentJobsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListSpeakerEnrollmentJobsErrorBody]:
        """Lists all the speaker enrollment jobs in the domain with the specified JobStatus. If JobStatus is not
        provided, this lists all jobs with all possible speaker enrollment job statuses.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#ListSpeakerEnrollmentJobs"),
            headers=[
                param[XAmzTargetListSpeakerEnrollmentJobsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_speaker_enrollment_jobs_error_mapper,
            request_options=request_options,
        )

    def start_speaker_enrollment_job(
        self,
        x_amz_target: XAmzTargetStartSpeakerEnrollmentJobOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartSpeakerEnrollmentJobErrorBody]:
        """Starts a new batch speaker enrollment job using specified details.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#StartSpeakerEnrollmentJob"),
            headers=[
                param[XAmzTargetStartSpeakerEnrollmentJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_speaker_enrollment_job_error_mapper,
            request_options=request_options,
        )


class AsyncSpeakerEnrollmentJobApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_speaker_enrollment_job(
        self,
        x_amz_target: XAmzTargetAmazonConnectServiceSpeakerEnrollmentJobApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeSpeakerEnrollmentJobErrorBody]:
        """Describes the specified speaker enrollment job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#DescribeSpeakerEnrollmentJob"),
            headers=[
                param[XAmzTargetAmazonConnectServiceSpeakerEnrollmentJobApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_speaker_enrollment_job_error_mapper,
            request_options=request_options,
        )

    async def list_speaker_enrollment_jobs(
        self,
        x_amz_target: XAmzTargetListSpeakerEnrollmentJobsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListSpeakerEnrollmentJobsErrorBody]:
        """Lists all the speaker enrollment jobs in the domain with the specified JobStatus. If JobStatus is not
        provided, this lists all jobs with all possible speaker enrollment job statuses.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#ListSpeakerEnrollmentJobs"),
            headers=[
                param[XAmzTargetListSpeakerEnrollmentJobsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_speaker_enrollment_jobs_error_mapper,
            request_options=request_options,
        )

    async def start_speaker_enrollment_job(
        self,
        x_amz_target: XAmzTargetStartSpeakerEnrollmentJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartSpeakerEnrollmentJobErrorBody]:
        """Starts a new batch speaker enrollment job using specified details.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#StartSpeakerEnrollmentJob"),
            headers=[
                param[XAmzTargetStartSpeakerEnrollmentJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_speaker_enrollment_job_error_mapper,
            request_options=request_options,
        )
