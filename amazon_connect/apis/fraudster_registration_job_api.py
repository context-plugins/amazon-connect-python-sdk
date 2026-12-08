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
from ..errors.describe_fraudster_registration_job_error import (
    DescribeFraudsterRegistrationJobErrorBody,
    describe_fraudster_registration_job_error_mapper,
)
from ..errors.list_fraudster_registration_jobs_error import (
    ListFraudsterRegistrationJobsErrorBody,
    list_fraudster_registration_jobs_error_mapper,
)
from ..errors.start_fraudster_registration_job_error import (
    StartFraudsterRegistrationJobErrorBody,
    start_fraudster_registration_job_error_mapper,
)
from ..models.enums.x_amz_target_amazon_connect_service_fraudster_registration_job_api import (
    XAmzTargetAmazonConnectServiceFraudsterRegistrationJobApiOrStr,
)
from ..models.enums.x_amz_target_list_fraudster_registration_jobs import XAmzTargetListFraudsterRegistrationJobsOrStr
from ..models.enums.x_amz_target_start_fraudster_registration_job import XAmzTargetStartFraudsterRegistrationJobOrStr
from ..server.server import Server


class FraudsterRegistrationJobApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FraudsterRegistrationJobApiWithRawResponse(client, server, auth)

    def describe_fraudster_registration_job(
        self,
        x_amz_target: XAmzTargetAmazonConnectServiceFraudsterRegistrationJobApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified fraudster registration job.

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
            self._with_raw_response.describe_fraudster_registration_job(x_amz_target, request_options=request_options)
        )

    def list_fraudster_registration_jobs(
        self,
        x_amz_target: XAmzTargetListFraudsterRegistrationJobsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all the fraudster registration jobs in the domain with the given JobStatus. If JobStatus is not
        provided, this lists all fraudster registration jobs in the given domain.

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
            self._with_raw_response.list_fraudster_registration_jobs(x_amz_target, request_options=request_options)
        )

    def start_fraudster_registration_job(
        self,
        x_amz_target: XAmzTargetStartFraudsterRegistrationJobOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Starts a new batch fraudster registration job using provided details.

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
            self._with_raw_response.start_fraudster_registration_job(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> FraudsterRegistrationJobApiWithRawResponse:
        return self._with_raw_response


class AsyncFraudsterRegistrationJobApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFraudsterRegistrationJobApiWithRawResponse(client, server, auth)

    async def describe_fraudster_registration_job(
        self,
        x_amz_target: XAmzTargetAmazonConnectServiceFraudsterRegistrationJobApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified fraudster registration job.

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
            await self._with_raw_response.describe_fraudster_registration_job(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_fraudster_registration_jobs(
        self,
        x_amz_target: XAmzTargetListFraudsterRegistrationJobsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all the fraudster registration jobs in the domain with the given JobStatus. If JobStatus is not
        provided, this lists all fraudster registration jobs in the given domain.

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
            await self._with_raw_response.list_fraudster_registration_jobs(
                x_amz_target, request_options=request_options
            ),
        )

    async def start_fraudster_registration_job(
        self,
        x_amz_target: XAmzTargetStartFraudsterRegistrationJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Starts a new batch fraudster registration job using provided details.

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
            await self._with_raw_response.start_fraudster_registration_job(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncFraudsterRegistrationJobApiWithRawResponse:
        return self._with_raw_response


class FraudsterRegistrationJobApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_fraudster_registration_job(
        self,
        x_amz_target: XAmzTargetAmazonConnectServiceFraudsterRegistrationJobApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeFraudsterRegistrationJobErrorBody]:
        """Describes the specified fraudster registration job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#DescribeFraudsterRegistrationJob"),
            headers=[
                param[XAmzTargetAmazonConnectServiceFraudsterRegistrationJobApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_fraudster_registration_job_error_mapper,
            request_options=request_options,
        )

    def list_fraudster_registration_jobs(
        self,
        x_amz_target: XAmzTargetListFraudsterRegistrationJobsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListFraudsterRegistrationJobsErrorBody]:
        """Lists all the fraudster registration jobs in the domain with the given JobStatus. If JobStatus is not
        provided, this lists all fraudster registration jobs in the given domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#ListFraudsterRegistrationJobs"),
            headers=[
                param[XAmzTargetListFraudsterRegistrationJobsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_fraudster_registration_jobs_error_mapper,
            request_options=request_options,
        )

    def start_fraudster_registration_job(
        self,
        x_amz_target: XAmzTargetStartFraudsterRegistrationJobOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartFraudsterRegistrationJobErrorBody]:
        """Starts a new batch fraudster registration job using provided details.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#StartFraudsterRegistrationJob"),
            headers=[
                param[XAmzTargetStartFraudsterRegistrationJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_fraudster_registration_job_error_mapper,
            request_options=request_options,
        )


class AsyncFraudsterRegistrationJobApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_fraudster_registration_job(
        self,
        x_amz_target: XAmzTargetAmazonConnectServiceFraudsterRegistrationJobApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeFraudsterRegistrationJobErrorBody]:
        """Describes the specified fraudster registration job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#DescribeFraudsterRegistrationJob"),
            headers=[
                param[XAmzTargetAmazonConnectServiceFraudsterRegistrationJobApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_fraudster_registration_job_error_mapper,
            request_options=request_options,
        )

    async def list_fraudster_registration_jobs(
        self,
        x_amz_target: XAmzTargetListFraudsterRegistrationJobsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListFraudsterRegistrationJobsErrorBody]:
        """Lists all the fraudster registration jobs in the domain with the given JobStatus. If JobStatus is not
        provided, this lists all fraudster registration jobs in the given domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#ListFraudsterRegistrationJobs"),
            headers=[
                param[XAmzTargetListFraudsterRegistrationJobsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_fraudster_registration_jobs_error_mapper,
            request_options=request_options,
        )

    async def start_fraudster_registration_job(
        self,
        x_amz_target: XAmzTargetStartFraudsterRegistrationJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartFraudsterRegistrationJobErrorBody]:
        """Starts a new batch fraudster registration job using provided details.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#StartFraudsterRegistrationJob"),
            headers=[
                param[XAmzTargetStartFraudsterRegistrationJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_fraudster_registration_job_error_mapper,
            request_options=request_options,
        )
