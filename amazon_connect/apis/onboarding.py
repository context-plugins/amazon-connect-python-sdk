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
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.delete_instance_onboarding_job1_error import (
    DeleteInstanceOnboardingJob1ErrorBody,
    delete_instance_onboarding_job1_error_mapper,
)
from ..errors.delete_instance_onboarding_job_error import (
    DeleteInstanceOnboardingJobErrorBody,
    delete_instance_onboarding_job_error_mapper,
)
from ..errors.get_instance_onboarding_job_status1_error import (
    GetInstanceOnboardingJobStatus1ErrorBody,
    get_instance_onboarding_job_status1_error_mapper,
)
from ..errors.get_instance_onboarding_job_status_error import (
    GetInstanceOnboardingJobStatusErrorBody,
    get_instance_onboarding_job_status_error_mapper,
)
from ..errors.start_instance_onboarding_job1_error import (
    StartInstanceOnboardingJob1ErrorBody,
    start_instance_onboarding_job1_error_mapper,
)
from ..errors.start_instance_onboarding_job_error import (
    StartInstanceOnboardingJobErrorBody,
    start_instance_onboarding_job_error_mapper,
)
from ..models.connect_instance_onboarding_request import (
    ConnectInstanceOnboardingRequest,
    ConnectInstanceOnboardingRequestDict,
)
from ..models.get_instance_onboarding_job_status_response import GetInstanceOnboardingJobStatusResponse
from ..models.start_instance_onboarding_job_response import StartInstanceOnboardingJobResponse
from ..models.v2_connect_instance_onboarding_request import (
    V2ConnectInstanceOnboardingRequest,
    V2ConnectInstanceOnboardingRequestDict,
)
from ..server.server import Server


class Onboarding:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OnboardingWithRawResponse(client, server, auth)

    def delete_instance_onboarding_job(
        self, connect_instance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Delete the Connect Campaigns onboarding job for the specified Amazon Connect instance.

        Args:
            connect_instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException InvalidStateException ResourceNotFoundException
                ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                InvalidStateException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_instance_onboarding_job(connect_instance_id, request_options=request_options)
        )

    def delete_instance_onboarding_job1(
        self, connect_instance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Delete the Connect Campaigns onboarding job for the specified Amazon Connect instance.

        Args:
            connect_instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException InvalidStateException ResourceNotFoundException
                ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                InvalidStateException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_instance_onboarding_job1(
                connect_instance_id, request_options=request_options
            ),
        )

    def get_instance_onboarding_job_status(
        self, connect_instance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetInstanceOnboardingJobStatusResponse:
        """Get the specific instance onboarding job status.

        Args:
            connect_instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ConnectCampaignsValidationException | ConnectCampaignsAccessDeniedException |
                ConnectCampaignsResourceNotFoundException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_instance_onboarding_job_status(
                connect_instance_id, request_options=request_options
            ),
        )

    def get_instance_onboarding_job_status1(
        self, connect_instance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetInstanceOnboardingJobStatusResponse:
        """Get the specific instance onboarding job status.

        Args:
            connect_instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ConnectCampaignsValidationException | ConnectCampaignsAccessDeniedException |
                ConnectCampaignsResourceNotFoundException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_instance_onboarding_job_status1(
                connect_instance_id, request_options=request_options
            ),
        )

    def start_instance_onboarding_job(
        self,
        connect_instance_id: str,
        *,
        body: ConnectInstanceOnboardingRequest | ConnectInstanceOnboardingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartInstanceOnboardingJobResponse:
        """Onboard the specific Amazon Connect instance to Connect Campaigns.

        Args:
            connect_instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                ConnectCampaignsConflictException | ConnectCampaignsThrottlingException |
                ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.start_instance_onboarding_job(
                connect_instance_id, body=body, request_options=request_options
            ),
        )

    def start_instance_onboarding_job1(
        self,
        connect_instance_id: str,
        *,
        body: V2ConnectInstanceOnboardingRequest | V2ConnectInstanceOnboardingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartInstanceOnboardingJobResponse:
        """Onboard the specific Amazon Connect instance to Connect Campaigns.

        Args:
            connect_instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                ConnectCampaignsConflictException | ConnectCampaignsThrottlingException |
                ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.start_instance_onboarding_job1(
                connect_instance_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> OnboardingWithRawResponse:
        return self._with_raw_response


class AsyncOnboarding:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOnboardingWithRawResponse(client, server, auth)

    async def delete_instance_onboarding_job(
        self, connect_instance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Delete the Connect Campaigns onboarding job for the specified Amazon Connect instance.

        Args:
            connect_instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException InvalidStateException ResourceNotFoundException
                ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                InvalidStateException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_instance_onboarding_job(
                connect_instance_id, request_options=request_options
            ),
        )

    async def delete_instance_onboarding_job1(
        self, connect_instance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Delete the Connect Campaigns onboarding job for the specified Amazon Connect instance.

        Args:
            connect_instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException InvalidStateException ResourceNotFoundException
                ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                InvalidStateException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_instance_onboarding_job1(
                connect_instance_id, request_options=request_options
            ),
        )

    async def get_instance_onboarding_job_status(
        self, connect_instance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetInstanceOnboardingJobStatusResponse:
        """Get the specific instance onboarding job status.

        Args:
            connect_instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ConnectCampaignsValidationException | ConnectCampaignsAccessDeniedException |
                ConnectCampaignsResourceNotFoundException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_instance_onboarding_job_status(
                connect_instance_id, request_options=request_options
            ),
        )

    async def get_instance_onboarding_job_status1(
        self, connect_instance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetInstanceOnboardingJobStatusResponse:
        """Get the specific instance onboarding job status.

        Args:
            connect_instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ConnectCampaignsValidationException | ConnectCampaignsAccessDeniedException |
                ConnectCampaignsResourceNotFoundException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_instance_onboarding_job_status1(
                connect_instance_id, request_options=request_options
            ),
        )

    async def start_instance_onboarding_job(
        self,
        connect_instance_id: str,
        *,
        body: ConnectInstanceOnboardingRequest | ConnectInstanceOnboardingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartInstanceOnboardingJobResponse:
        """Onboard the specific Amazon Connect instance to Connect Campaigns.

        Args:
            connect_instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                ConnectCampaignsConflictException | ConnectCampaignsThrottlingException |
                ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_instance_onboarding_job(
                connect_instance_id, body=body, request_options=request_options
            ),
        )

    async def start_instance_onboarding_job1(
        self,
        connect_instance_id: str,
        *,
        body: V2ConnectInstanceOnboardingRequest | V2ConnectInstanceOnboardingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartInstanceOnboardingJobResponse:
        """Onboard the specific Amazon Connect instance to Connect Campaigns.

        Args:
            connect_instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                ConnectCampaignsConflictException | ConnectCampaignsThrottlingException |
                ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_instance_onboarding_job1(
                connect_instance_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncOnboardingWithRawResponse:
        return self._with_raw_response


class OnboardingWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_instance_onboarding_job(
        self, connect_instance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteInstanceOnboardingJobErrorBody]:
        """Delete the Connect Campaigns onboarding job for the specified Amazon Connect instance.

        Args:
            connect_instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/connect-instance/{connectInstanceId}/onboarding"
            ),
            path_params=[param[str]("connectInstanceId", connect_instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_instance_onboarding_job_error_mapper,
            request_options=request_options,
        )

    def delete_instance_onboarding_job1(
        self, connect_instance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteInstanceOnboardingJob1ErrorBody]:
        """Delete the Connect Campaigns onboarding job for the specified Amazon Connect instance.

        Args:
            connect_instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/v2/connect-instance/{connectInstanceId}/onboarding"
            ),
            path_params=[param[str]("connectInstanceId", connect_instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_instance_onboarding_job1_error_mapper,
            request_options=request_options,
        )

    def get_instance_onboarding_job_status(
        self, connect_instance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetInstanceOnboardingJobStatusResponse, GetInstanceOnboardingJobStatusErrorBody]:
        """Get the specific instance onboarding job status.

        Args:
            connect_instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/connect-instance/{connectInstanceId}/onboarding"
            ),
            path_params=[param[str]("connectInstanceId", connect_instance_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetInstanceOnboardingJobStatusResponse],
            error_mapper=get_instance_onboarding_job_status_error_mapper,
            request_options=request_options,
        )

    def get_instance_onboarding_job_status1(
        self, connect_instance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetInstanceOnboardingJobStatusResponse, GetInstanceOnboardingJobStatus1ErrorBody]:
        """Get the specific instance onboarding job status.

        Args:
            connect_instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/v2/connect-instance/{connectInstanceId}/onboarding"
            ),
            path_params=[param[str]("connectInstanceId", connect_instance_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetInstanceOnboardingJobStatusResponse],
            error_mapper=get_instance_onboarding_job_status1_error_mapper,
            request_options=request_options,
        )

    def start_instance_onboarding_job(
        self,
        connect_instance_id: str,
        *,
        body: ConnectInstanceOnboardingRequest | ConnectInstanceOnboardingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartInstanceOnboardingJobResponse, StartInstanceOnboardingJobErrorBody]:
        """Onboard the specific Amazon Connect instance to Connect Campaigns.

        Args:
            connect_instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/connect-instance/{connectInstanceId}/onboarding"
            ),
            path_params=[param[str]("connectInstanceId", connect_instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConnectInstanceOnboardingRequest | ConnectInstanceOnboardingRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartInstanceOnboardingJobResponse],
            error_mapper=start_instance_onboarding_job_error_mapper,
            request_options=request_options,
        )

    def start_instance_onboarding_job1(
        self,
        connect_instance_id: str,
        *,
        body: V2ConnectInstanceOnboardingRequest | V2ConnectInstanceOnboardingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartInstanceOnboardingJobResponse, StartInstanceOnboardingJob1ErrorBody]:
        """Onboard the specific Amazon Connect instance to Connect Campaigns.

        Args:
            connect_instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/v2/connect-instance/{connectInstanceId}/onboarding"
            ),
            path_params=[param[str]("connectInstanceId", connect_instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ConnectInstanceOnboardingRequest | V2ConnectInstanceOnboardingRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartInstanceOnboardingJobResponse],
            error_mapper=start_instance_onboarding_job1_error_mapper,
            request_options=request_options,
        )


class AsyncOnboardingWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_instance_onboarding_job(
        self, connect_instance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteInstanceOnboardingJobErrorBody]:
        """Delete the Connect Campaigns onboarding job for the specified Amazon Connect instance.

        Args:
            connect_instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/connect-instance/{connectInstanceId}/onboarding"
            ),
            path_params=[param[str]("connectInstanceId", connect_instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_instance_onboarding_job_error_mapper,
            request_options=request_options,
        )

    async def delete_instance_onboarding_job1(
        self, connect_instance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteInstanceOnboardingJob1ErrorBody]:
        """Delete the Connect Campaigns onboarding job for the specified Amazon Connect instance.

        Args:
            connect_instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/v2/connect-instance/{connectInstanceId}/onboarding"
            ),
            path_params=[param[str]("connectInstanceId", connect_instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_instance_onboarding_job1_error_mapper,
            request_options=request_options,
        )

    async def get_instance_onboarding_job_status(
        self, connect_instance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetInstanceOnboardingJobStatusResponse, GetInstanceOnboardingJobStatusErrorBody]:
        """Get the specific instance onboarding job status.

        Args:
            connect_instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/connect-instance/{connectInstanceId}/onboarding"
            ),
            path_params=[param[str]("connectInstanceId", connect_instance_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetInstanceOnboardingJobStatusResponse],
            error_mapper=get_instance_onboarding_job_status_error_mapper,
            request_options=request_options,
        )

    async def get_instance_onboarding_job_status1(
        self, connect_instance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetInstanceOnboardingJobStatusResponse, GetInstanceOnboardingJobStatus1ErrorBody]:
        """Get the specific instance onboarding job status.

        Args:
            connect_instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/v2/connect-instance/{connectInstanceId}/onboarding"
            ),
            path_params=[param[str]("connectInstanceId", connect_instance_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetInstanceOnboardingJobStatusResponse],
            error_mapper=get_instance_onboarding_job_status1_error_mapper,
            request_options=request_options,
        )

    async def start_instance_onboarding_job(
        self,
        connect_instance_id: str,
        *,
        body: ConnectInstanceOnboardingRequest | ConnectInstanceOnboardingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartInstanceOnboardingJobResponse, StartInstanceOnboardingJobErrorBody]:
        """Onboard the specific Amazon Connect instance to Connect Campaigns.

        Args:
            connect_instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/connect-instance/{connectInstanceId}/onboarding"
            ),
            path_params=[param[str]("connectInstanceId", connect_instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConnectInstanceOnboardingRequest | ConnectInstanceOnboardingRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartInstanceOnboardingJobResponse],
            error_mapper=start_instance_onboarding_job_error_mapper,
            request_options=request_options,
        )

    async def start_instance_onboarding_job1(
        self,
        connect_instance_id: str,
        *,
        body: V2ConnectInstanceOnboardingRequest | V2ConnectInstanceOnboardingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartInstanceOnboardingJobResponse, StartInstanceOnboardingJob1ErrorBody]:
        """Onboard the specific Amazon Connect instance to Connect Campaigns.

        Args:
            connect_instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/v2/connect-instance/{connectInstanceId}/onboarding"
            ),
            path_params=[param[str]("connectInstanceId", connect_instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ConnectInstanceOnboardingRequest | V2ConnectInstanceOnboardingRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartInstanceOnboardingJobResponse],
            error_mapper=start_instance_onboarding_job1_error_mapper,
            request_options=request_options,
        )
