from __future__ import annotations

from typing import Any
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
from ..errors.create_upload_job_error import CreateUploadJobErrorBody, create_upload_job_error_mapper
from ..errors.get_upload_job_error import GetUploadJobErrorBody, get_upload_job_error_mapper
from ..errors.list_upload_jobs_error import ListUploadJobsErrorBody, list_upload_jobs_error_mapper
from ..errors.start_upload_job_error import StartUploadJobErrorBody, start_upload_job_error_mapper
from ..models.create_upload_job_response import CreateUploadJobResponse
from ..models.domains_upload_jobs_request import DomainsUploadJobsRequest, DomainsUploadJobsRequestDict
from ..models.get_upload_job_response import GetUploadJobResponse
from ..models.list_upload_jobs_response import ListUploadJobsResponse
from ..server.server import Server


class UploadJobs:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UploadJobsWithRawResponse(client, server, auth)

    def create_upload_job(
        self,
        domain_name: str,
        *,
        body: DomainsUploadJobsRequest | DomainsUploadJobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateUploadJobResponse:
        """Creates an Upload job to ingest data for segment imports. The metadata is created for the job with the
        provided field mapping and unique key.

        Args:
            domain_name: The unique name of the domain. Domain should be exists for the upload job to be created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_upload_job(domain_name, body=body, request_options=request_options)
        )

    def get_upload_job(
        self, domain_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetUploadJobResponse:
        """This API retrieves the details of a specific upload job.

        Args:
            domain_name: The unique name of the domain containing the upload job.
            job_id: The unique identifier of the upload job to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_upload_job(domain_name, job_id, request_options=request_options))

    def list_upload_jobs(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListUploadJobsResponse:
        """This API retrieves a list of upload jobs for the specified domain.

        Args:
            domain_name: The unique name of the domain to list upload jobs for.
            max_results: The maximum number of upload jobs to return per page.
            next_token: The pagination token from the previous call to retrieve the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_upload_jobs(
                domain_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def start_upload_job(
        self, domain_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """This API starts the processing of an upload job to ingest profile data.

        Args:
            domain_name: The unique name of the domain containing the upload job to start.
            job_id: The unique identifier of the upload job to start.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.start_upload_job(domain_name, job_id, request_options=request_options))

    @property
    def with_raw_response(self) -> UploadJobsWithRawResponse:
        return self._with_raw_response


class AsyncUploadJobs:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUploadJobsWithRawResponse(client, server, auth)

    async def create_upload_job(
        self,
        domain_name: str,
        *,
        body: DomainsUploadJobsRequest | DomainsUploadJobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateUploadJobResponse:
        """Creates an Upload job to ingest data for segment imports. The metadata is created for the job with the
        provided field mapping and unique key.

        Args:
            domain_name: The unique name of the domain. Domain should be exists for the upload job to be created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_upload_job(domain_name, body=body, request_options=request_options)
        )

    async def get_upload_job(
        self, domain_name: str, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetUploadJobResponse:
        """This API retrieves the details of a specific upload job.

        Args:
            domain_name: The unique name of the domain containing the upload job.
            job_id: The unique identifier of the upload job to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_upload_job(domain_name, job_id, request_options=request_options)
        )

    async def list_upload_jobs(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListUploadJobsResponse:
        """This API retrieves a list of upload jobs for the specified domain.

        Args:
            domain_name: The unique name of the domain to list upload jobs for.
            max_results: The maximum number of upload jobs to return per page.
            next_token: The pagination token from the previous call to retrieve the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_upload_jobs(
                domain_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def start_upload_job(
        self, domain_name: str, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """This API starts the processing of an upload job to ingest profile data.

        Args:
            domain_name: The unique name of the domain containing the upload job to start.
            job_id: The unique identifier of the upload job to start.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_upload_job(domain_name, job_id, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncUploadJobsWithRawResponse:
        return self._with_raw_response


class UploadJobsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_upload_job(
        self,
        domain_name: str,
        *,
        body: DomainsUploadJobsRequest | DomainsUploadJobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateUploadJobResponse, CreateUploadJobErrorBody]:
        """Creates an Upload job to ingest data for segment imports. The metadata is created for the job with the
        provided field mapping and unique key.

        Args:
            domain_name: The unique name of the domain. Domain should be exists for the upload job to be created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/upload-jobs"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsUploadJobsRequest | DomainsUploadJobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateUploadJobResponse],
            error_mapper=create_upload_job_error_mapper,
            request_options=request_options,
        )

    def get_upload_job(
        self, domain_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetUploadJobResponse, GetUploadJobErrorBody]:
        """This API retrieves the details of a specific upload job.

        Args:
            domain_name: The unique name of the domain containing the upload job.
            job_id: The unique identifier of the upload job to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/upload-jobs/{JobId}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("JobId", job_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetUploadJobResponse],
            error_mapper=get_upload_job_error_mapper,
            request_options=request_options,
        )

    def list_upload_jobs(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListUploadJobsResponse, ListUploadJobsErrorBody]:
        """This API retrieves a list of upload jobs for the specified domain.

        Args:
            domain_name: The unique name of the domain to list upload jobs for.
            max_results: The maximum number of upload jobs to return per page.
            next_token: The pagination token from the previous call to retrieve the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/upload-jobs"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[int | None]("max-results", max_results), param[str | None]("next-token", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListUploadJobsResponse],
            error_mapper=list_upload_jobs_error_mapper,
            request_options=request_options,
        )

    def start_upload_job(
        self, domain_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StartUploadJobErrorBody]:
        """This API starts the processing of an upload job to ingest profile data.

        Args:
            domain_name: The unique name of the domain containing the upload job to start.
            job_id: The unique identifier of the upload job to start.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/domains/{DomainName}/upload-jobs/{JobId}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("JobId", job_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=start_upload_job_error_mapper,
            request_options=request_options,
        )


class AsyncUploadJobsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_upload_job(
        self,
        domain_name: str,
        *,
        body: DomainsUploadJobsRequest | DomainsUploadJobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateUploadJobResponse, CreateUploadJobErrorBody]:
        """Creates an Upload job to ingest data for segment imports. The metadata is created for the job with the
        provided field mapping and unique key.

        Args:
            domain_name: The unique name of the domain. Domain should be exists for the upload job to be created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/upload-jobs"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsUploadJobsRequest | DomainsUploadJobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateUploadJobResponse],
            error_mapper=create_upload_job_error_mapper,
            request_options=request_options,
        )

    async def get_upload_job(
        self, domain_name: str, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetUploadJobResponse, GetUploadJobErrorBody]:
        """This API retrieves the details of a specific upload job.

        Args:
            domain_name: The unique name of the domain containing the upload job.
            job_id: The unique identifier of the upload job to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/upload-jobs/{JobId}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("JobId", job_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetUploadJobResponse],
            error_mapper=get_upload_job_error_mapper,
            request_options=request_options,
        )

    async def list_upload_jobs(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListUploadJobsResponse, ListUploadJobsErrorBody]:
        """This API retrieves a list of upload jobs for the specified domain.

        Args:
            domain_name: The unique name of the domain to list upload jobs for.
            max_results: The maximum number of upload jobs to return per page.
            next_token: The pagination token from the previous call to retrieve the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/upload-jobs"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[int | None]("max-results", max_results), param[str | None]("next-token", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListUploadJobsResponse],
            error_mapper=list_upload_jobs_error_mapper,
            request_options=request_options,
        )

    async def start_upload_job(
        self, domain_name: str, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StartUploadJobErrorBody]:
        """This API starts the processing of an upload job to ingest profile data.

        Args:
            domain_name: The unique name of the domain containing the upload job to start.
            job_id: The unique identifier of the upload job to start.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/domains/{DomainName}/upload-jobs/{JobId}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("JobId", job_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=start_upload_job_error_mapper,
            request_options=request_options,
        )
