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
from ..errors.get_auto_merging_preview_error import (
    GetAutoMergingPreviewErrorBody,
    get_auto_merging_preview_error_mapper,
)
from ..errors.get_identity_resolution_job_error import (
    GetIdentityResolutionJobErrorBody,
    get_identity_resolution_job_error_mapper,
)
from ..errors.list_identity_resolution_jobs_error import (
    ListIdentityResolutionJobsErrorBody,
    list_identity_resolution_jobs_error_mapper,
)
from ..models.domains_identity_resolution_jobs_auto_merging_preview_request import (
    DomainsIdentityResolutionJobsAutoMergingPreviewRequest,
    DomainsIdentityResolutionJobsAutoMergingPreviewRequestDict,
)
from ..models.get_auto_merging_preview_response import GetAutoMergingPreviewResponse
from ..models.get_identity_resolution_job_response import GetIdentityResolutionJobResponse
from ..models.list_identity_resolution_jobs_response import ListIdentityResolutionJobsResponse
from ..server.server import Server


class IdentityResolutionJobs:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IdentityResolutionJobsWithRawResponse(client, server, auth)

    def get_auto_merging_preview(
        self,
        domain_name: str,
        *,
        body: (
            DomainsIdentityResolutionJobsAutoMergingPreviewRequest
            | DomainsIdentityResolutionJobsAutoMergingPreviewRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetAutoMergingPreviewResponse:
        """Tests the auto-merging settings of your Identity Resolution Job without merging your data. It randomly
        selects a sample of matching groups from the existing matching results, and applies the automerging settings
        that you provided. You can then view the number of profiles in the sample, the number of matches, and the number
        of profiles identified to be merged. This enables you to evaluate the accuracy of the attributes in your
        matching list. You can't view which profiles are matched and would be merged. We strongly recommend you use this
        API to do a dry run of the automerging process before running the Identity Resolution Job. Include at least two
        matching attributes. If your matching list includes too few attributes (such as only FirstName or only
        LastName), there may be a large number of matches. This increases the chances of erroneous merges.

        Args:
            domain_name: The unique name of the domain.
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
            self._with_raw_response.get_auto_merging_preview(domain_name, body=body, request_options=request_options)
        )

    def get_identity_resolution_job(
        self, domain_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetIdentityResolutionJobResponse:
        """Returns information about an Identity Resolution Job in a specific domain. Identity Resolution Jobs are set
        up using the Amazon Connect admin console. For more information, see Use Identity Resolution to consolidate
        similar profiles.

        Args:
            domain_name: The unique name of the domain.
            job_id: The unique identifier of the Identity Resolution Job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_identity_resolution_job(domain_name, job_id, request_options=request_options)
        )

    def list_identity_resolution_jobs(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListIdentityResolutionJobsResponse:
        """Lists all of the Identity Resolution Jobs in your domain. The response sorts the list by JobStartTime.

        Args:
            domain_name: The unique name of the domain.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_identity_resolution_jobs(
                domain_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> IdentityResolutionJobsWithRawResponse:
        return self._with_raw_response


class AsyncIdentityResolutionJobs:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIdentityResolutionJobsWithRawResponse(client, server, auth)

    async def get_auto_merging_preview(
        self,
        domain_name: str,
        *,
        body: (
            DomainsIdentityResolutionJobsAutoMergingPreviewRequest
            | DomainsIdentityResolutionJobsAutoMergingPreviewRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetAutoMergingPreviewResponse:
        """Tests the auto-merging settings of your Identity Resolution Job without merging your data. It randomly
        selects a sample of matching groups from the existing matching results, and applies the automerging settings
        that you provided. You can then view the number of profiles in the sample, the number of matches, and the number
        of profiles identified to be merged. This enables you to evaluate the accuracy of the attributes in your
        matching list. You can't view which profiles are matched and would be merged. We strongly recommend you use this
        API to do a dry run of the automerging process before running the Identity Resolution Job. Include at least two
        matching attributes. If your matching list includes too few attributes (such as only FirstName or only
        LastName), there may be a large number of matches. This increases the chances of erroneous merges.

        Args:
            domain_name: The unique name of the domain.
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
            await self._with_raw_response.get_auto_merging_preview(
                domain_name, body=body, request_options=request_options
            ),
        )

    async def get_identity_resolution_job(
        self, domain_name: str, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetIdentityResolutionJobResponse:
        """Returns information about an Identity Resolution Job in a specific domain. Identity Resolution Jobs are set
        up using the Amazon Connect admin console. For more information, see Use Identity Resolution to consolidate
        similar profiles.

        Args:
            domain_name: The unique name of the domain.
            job_id: The unique identifier of the Identity Resolution Job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_identity_resolution_job(
                domain_name, job_id, request_options=request_options
            ),
        )

    async def list_identity_resolution_jobs(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListIdentityResolutionJobsResponse:
        """Lists all of the Identity Resolution Jobs in your domain. The response sorts the list by JobStartTime.

        Args:
            domain_name: The unique name of the domain.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_identity_resolution_jobs(
                domain_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncIdentityResolutionJobsWithRawResponse:
        return self._with_raw_response


class IdentityResolutionJobsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_auto_merging_preview(
        self,
        domain_name: str,
        *,
        body: (
            DomainsIdentityResolutionJobsAutoMergingPreviewRequest
            | DomainsIdentityResolutionJobsAutoMergingPreviewRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAutoMergingPreviewResponse, GetAutoMergingPreviewErrorBody]:
        """Tests the auto-merging settings of your Identity Resolution Job without merging your data. It randomly
        selects a sample of matching groups from the existing matching results, and applies the automerging settings
        that you provided. You can then view the number of profiles in the sample, the number of matches, and the number
        of profiles identified to be merged. This enables you to evaluate the accuracy of the attributes in your
        matching list. You can't view which profiles are matched and would be merged. We strongly recommend you use this
        API to do a dry run of the automerging process before running the Identity Resolution Job. Include at least two
        matching attributes. If your matching list includes too few attributes (such as only FirstName or only
        LastName), there may be a large number of matches. This increases the chances of erroneous merges.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/identity-resolution-jobs/auto-merging-preview"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DomainsIdentityResolutionJobsAutoMergingPreviewRequest
                    | DomainsIdentityResolutionJobsAutoMergingPreviewRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAutoMergingPreviewResponse],
            error_mapper=get_auto_merging_preview_error_mapper,
            request_options=request_options,
        )

    def get_identity_resolution_job(
        self, domain_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetIdentityResolutionJobResponse, GetIdentityResolutionJobErrorBody]:
        """Returns information about an Identity Resolution Job in a specific domain. Identity Resolution Jobs are set
        up using the Amazon Connect admin console. For more information, see Use Identity Resolution to consolidate
        similar profiles.

        Args:
            domain_name: The unique name of the domain.
            job_id: The unique identifier of the Identity Resolution Job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/identity-resolution-jobs/{JobId}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("JobId", job_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetIdentityResolutionJobResponse],
            error_mapper=get_identity_resolution_job_error_mapper,
            request_options=request_options,
        )

    def list_identity_resolution_jobs(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIdentityResolutionJobsResponse, ListIdentityResolutionJobsErrorBody]:
        """Lists all of the Identity Resolution Jobs in your domain. The response sorts the list by JobStartTime.

        Args:
            domain_name: The unique name of the domain.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/identity-resolution-jobs"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListIdentityResolutionJobsResponse],
            error_mapper=list_identity_resolution_jobs_error_mapper,
            request_options=request_options,
        )


class AsyncIdentityResolutionJobsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_auto_merging_preview(
        self,
        domain_name: str,
        *,
        body: (
            DomainsIdentityResolutionJobsAutoMergingPreviewRequest
            | DomainsIdentityResolutionJobsAutoMergingPreviewRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAutoMergingPreviewResponse, GetAutoMergingPreviewErrorBody]:
        """Tests the auto-merging settings of your Identity Resolution Job without merging your data. It randomly
        selects a sample of matching groups from the existing matching results, and applies the automerging settings
        that you provided. You can then view the number of profiles in the sample, the number of matches, and the number
        of profiles identified to be merged. This enables you to evaluate the accuracy of the attributes in your
        matching list. You can't view which profiles are matched and would be merged. We strongly recommend you use this
        API to do a dry run of the automerging process before running the Identity Resolution Job. Include at least two
        matching attributes. If your matching list includes too few attributes (such as only FirstName or only
        LastName), there may be a large number of matches. This increases the chances of erroneous merges.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/identity-resolution-jobs/auto-merging-preview"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DomainsIdentityResolutionJobsAutoMergingPreviewRequest
                    | DomainsIdentityResolutionJobsAutoMergingPreviewRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAutoMergingPreviewResponse],
            error_mapper=get_auto_merging_preview_error_mapper,
            request_options=request_options,
        )

    async def get_identity_resolution_job(
        self, domain_name: str, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetIdentityResolutionJobResponse, GetIdentityResolutionJobErrorBody]:
        """Returns information about an Identity Resolution Job in a specific domain. Identity Resolution Jobs are set
        up using the Amazon Connect admin console. For more information, see Use Identity Resolution to consolidate
        similar profiles.

        Args:
            domain_name: The unique name of the domain.
            job_id: The unique identifier of the Identity Resolution Job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/identity-resolution-jobs/{JobId}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("JobId", job_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetIdentityResolutionJobResponse],
            error_mapper=get_identity_resolution_job_error_mapper,
            request_options=request_options,
        )

    async def list_identity_resolution_jobs(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIdentityResolutionJobsResponse, ListIdentityResolutionJobsErrorBody]:
        """Lists all of the Identity Resolution Jobs in your domain. The response sorts the list by JobStartTime.

        Args:
            domain_name: The unique name of the domain.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/identity-resolution-jobs"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListIdentityResolutionJobsResponse],
            error_mapper=list_identity_resolution_jobs_error_mapper,
            request_options=request_options,
        )
