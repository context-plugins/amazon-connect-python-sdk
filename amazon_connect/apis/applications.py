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
from ..errors.create_application_error import CreateApplicationErrorBody, create_application_error_mapper
from ..errors.delete_application_error import DeleteApplicationErrorBody, delete_application_error_mapper
from ..errors.get_application_error import GetApplicationErrorBody, get_application_error_mapper
from ..errors.list_applications_error import ListApplicationsErrorBody, list_applications_error_mapper
from ..errors.update_application_error import UpdateApplicationErrorBody, update_application_error_mapper
from ..models.applications_request import ApplicationsRequest, ApplicationsRequestDict
from ..models.applications_request_update_application import (
    ApplicationsRequestUpdateApplication,
    ApplicationsRequestUpdateApplicationDict,
)
from ..models.create_application_response import CreateApplicationResponse
from ..models.enums.application_type_list_applications import ApplicationTypeListApplicationsOrStr
from ..models.get_application_response import GetApplicationResponse
from ..models.list_applications_response import ListApplicationsResponse
from ..server.server import Server


class Applications:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ApplicationsWithRawResponse(client, server, auth)

    def create_application(
        self,
        *,
        body: ApplicationsRequest | ApplicationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateApplicationResponse:
        """Creates and persists an Application resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException InternalServiceError InvalidRequestException;
                UnsupportedOperationException ResourceQuotaExceededException; ThrottlingException ``error`` is
                ``AppIntegrationsInvalidRequestException | AccessDeniedException | DuplicateResourceException |
                ResourceQuotaExceededException | InternalServiceError | RawError``."""
        return unwrap(self._with_raw_response.create_application(body=body, request_options=request_options))

    def delete_application(
        self, arn: str, *, force: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an application. If the application has associations, you must delete them first. Alternatively, use
        the force option to delete the application and remove its associations.

        Args:
            arn: The Amazon Resource Name (ARN) of the Application.
            force: Specifies whether to delete the application even if it still has application associations. If true,
                the operation removes the application and its associations. If false or absent, the delete fails when
                associations exist. Setting this parameter to true permanently removes all of the application's
                associations. Doing so might impact other resources that rely on and reference the application. This
                action can't be undone.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceError InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``AppIntegrationsInvalidRequestException | AccessDeniedException |
                AppIntegrationsResourceNotFoundException | ThrottlingException | InternalServiceError | RawError``."""
        return unwrap(self._with_raw_response.delete_application(arn, force=force, request_options=request_options))

    def get_application(
        self, arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetApplicationResponse:
        """Get an Application resource.

        Args:
            arn: The Amazon Resource Name (ARN) of the Application.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceError InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``AppIntegrationsInvalidRequestException | AccessDeniedException |
                AppIntegrationsResourceNotFoundException | ThrottlingException | InternalServiceError | RawError``."""
        return unwrap(self._with_raw_response.get_application(arn, request_options=request_options))

    def list_applications(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        application_type: ApplicationTypeListApplicationsOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListApplicationsResponse:
        """Lists applications in the account.

        Args:
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            application_type: The type of application.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceError InvalidRequestException ThrottlingException ``error``
                is ``AppIntegrationsInvalidRequestException | AccessDeniedException | ThrottlingException |
                InternalServiceError | RawError``."""
        return unwrap(
            self._with_raw_response.list_applications(
                next_token=next_token,
                max_results=max_results,
                application_type=application_type,
                request_options=request_options,
            ),
        )

    def update_application(
        self,
        arn: str,
        *,
        body: ApplicationsRequestUpdateApplication | ApplicationsRequestUpdateApplicationDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates and persists an Application resource.

        Args:
            arn: The Amazon Resource Name (ARN) of the Application.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServiceError InvalidRequestException;
                UnsupportedOperationException ResourceNotFoundException ThrottlingException ``error`` is
                ``AppIntegrationsInvalidRequestException | AccessDeniedException |
                AppIntegrationsResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServiceError | RawError``."""
        return unwrap(self._with_raw_response.update_application(arn, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ApplicationsWithRawResponse:
        return self._with_raw_response


class AsyncApplications:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncApplicationsWithRawResponse(client, server, auth)

    async def create_application(
        self,
        *,
        body: ApplicationsRequest | ApplicationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateApplicationResponse:
        """Creates and persists an Application resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException InternalServiceError InvalidRequestException;
                UnsupportedOperationException ResourceQuotaExceededException; ThrottlingException ``error`` is
                ``AppIntegrationsInvalidRequestException | AccessDeniedException | DuplicateResourceException |
                ResourceQuotaExceededException | InternalServiceError | RawError``."""
        return unwrap(await self._with_raw_response.create_application(body=body, request_options=request_options))

    async def delete_application(
        self, arn: str, *, force: bool | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an application. If the application has associations, you must delete them first. Alternatively, use
        the force option to delete the application and remove its associations.

        Args:
            arn: The Amazon Resource Name (ARN) of the Application.
            force: Specifies whether to delete the application even if it still has application associations. If true,
                the operation removes the application and its associations. If false or absent, the delete fails when
                associations exist. Setting this parameter to true permanently removes all of the application's
                associations. Doing so might impact other resources that rely on and reference the application. This
                action can't be undone.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceError InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``AppIntegrationsInvalidRequestException | AccessDeniedException |
                AppIntegrationsResourceNotFoundException | ThrottlingException | InternalServiceError | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_application(arn, force=force, request_options=request_options)
        )

    async def get_application(
        self, arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetApplicationResponse:
        """Get an Application resource.

        Args:
            arn: The Amazon Resource Name (ARN) of the Application.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceError InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``AppIntegrationsInvalidRequestException | AccessDeniedException |
                AppIntegrationsResourceNotFoundException | ThrottlingException | InternalServiceError | RawError``."""
        return unwrap(await self._with_raw_response.get_application(arn, request_options=request_options))

    async def list_applications(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        application_type: ApplicationTypeListApplicationsOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListApplicationsResponse:
        """Lists applications in the account.

        Args:
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            application_type: The type of application.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceError InvalidRequestException ThrottlingException ``error``
                is ``AppIntegrationsInvalidRequestException | AccessDeniedException | ThrottlingException |
                InternalServiceError | RawError``."""
        return unwrap(
            await self._with_raw_response.list_applications(
                next_token=next_token,
                max_results=max_results,
                application_type=application_type,
                request_options=request_options,
            ),
        )

    async def update_application(
        self,
        arn: str,
        *,
        body: ApplicationsRequestUpdateApplication | ApplicationsRequestUpdateApplicationDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates and persists an Application resource.

        Args:
            arn: The Amazon Resource Name (ARN) of the Application.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServiceError InvalidRequestException;
                UnsupportedOperationException ResourceNotFoundException ThrottlingException ``error`` is
                ``AppIntegrationsInvalidRequestException | AccessDeniedException |
                AppIntegrationsResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServiceError | RawError``."""
        return unwrap(await self._with_raw_response.update_application(arn, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncApplicationsWithRawResponse:
        return self._with_raw_response


class ApplicationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_application(
        self,
        *,
        body: ApplicationsRequest | ApplicationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateApplicationResponse, CreateApplicationErrorBody]:
        """Creates and persists an Application resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_applications_api("/applications"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApplicationsRequest | ApplicationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateApplicationResponse],
            error_mapper=create_application_error_mapper,
            request_options=request_options,
        )

    def delete_application(
        self, arn: str, *, force: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteApplicationErrorBody]:
        """Deletes an application. If the application has associations, you must delete them first. Alternatively, use
        the force option to delete the application and remove its associations.

        Args:
            arn: The Amazon Resource Name (ARN) of the Application.
            force: Specifies whether to delete the application even if it still has application associations. If true,
                the operation removes the application and its associations. If false or absent, the delete fails when
                associations exist. Setting this parameter to true permanently removes all of the application's
                associations. Doing so might impact other resources that rely on and reference the application. This
                action can't be undone.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_applications_api("/applications/{Arn}"),
            path_params=[param[str]("Arn", arn)],
            query_params=[param[bool | None]("force", force)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_application_error_mapper,
            request_options=request_options,
        )

    def get_application(
        self, arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetApplicationResponse, GetApplicationErrorBody]:
        """Get an Application resource.

        Args:
            arn: The Amazon Resource Name (ARN) of the Application.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_applications_api("/applications/{Arn}"),
            path_params=[param[str]("Arn", arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetApplicationResponse],
            error_mapper=get_application_error_mapper,
            request_options=request_options,
        )

    def list_applications(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        application_type: ApplicationTypeListApplicationsOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListApplicationsResponse, ListApplicationsErrorBody]:
        """Lists applications in the account.

        Args:
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            application_type: The type of application.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_applications_api("/applications"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[ApplicationTypeListApplicationsOrStr | None]("applicationType", application_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListApplicationsResponse],
            error_mapper=list_applications_error_mapper,
            request_options=request_options,
        )

    def update_application(
        self,
        arn: str,
        *,
        body: ApplicationsRequestUpdateApplication | ApplicationsRequestUpdateApplicationDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateApplicationErrorBody]:
        """Updates and persists an Application resource.

        Args:
            arn: The Amazon Resource Name (ARN) of the Application.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_connect_service_applications_api("/applications/{Arn}"),
            path_params=[param[str]("Arn", arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApplicationsRequestUpdateApplication | ApplicationsRequestUpdateApplicationDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_application_error_mapper,
            request_options=request_options,
        )


class AsyncApplicationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_application(
        self,
        *,
        body: ApplicationsRequest | ApplicationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateApplicationResponse, CreateApplicationErrorBody]:
        """Creates and persists an Application resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_applications_api("/applications"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApplicationsRequest | ApplicationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateApplicationResponse],
            error_mapper=create_application_error_mapper,
            request_options=request_options,
        )

    async def delete_application(
        self, arn: str, *, force: bool | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteApplicationErrorBody]:
        """Deletes an application. If the application has associations, you must delete them first. Alternatively, use
        the force option to delete the application and remove its associations.

        Args:
            arn: The Amazon Resource Name (ARN) of the Application.
            force: Specifies whether to delete the application even if it still has application associations. If true,
                the operation removes the application and its associations. If false or absent, the delete fails when
                associations exist. Setting this parameter to true permanently removes all of the application's
                associations. Doing so might impact other resources that rely on and reference the application. This
                action can't be undone.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_applications_api("/applications/{Arn}"),
            path_params=[param[str]("Arn", arn)],
            query_params=[param[bool | None]("force", force)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_application_error_mapper,
            request_options=request_options,
        )

    async def get_application(
        self, arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetApplicationResponse, GetApplicationErrorBody]:
        """Get an Application resource.

        Args:
            arn: The Amazon Resource Name (ARN) of the Application.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_applications_api("/applications/{Arn}"),
            path_params=[param[str]("Arn", arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetApplicationResponse],
            error_mapper=get_application_error_mapper,
            request_options=request_options,
        )

    async def list_applications(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        application_type: ApplicationTypeListApplicationsOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListApplicationsResponse, ListApplicationsErrorBody]:
        """Lists applications in the account.

        Args:
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            application_type: The type of application.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_applications_api("/applications"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[ApplicationTypeListApplicationsOrStr | None]("applicationType", application_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListApplicationsResponse],
            error_mapper=list_applications_error_mapper,
            request_options=request_options,
        )

    async def update_application(
        self,
        arn: str,
        *,
        body: ApplicationsRequestUpdateApplication | ApplicationsRequestUpdateApplicationDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateApplicationErrorBody]:
        """Updates and persists an Application resource.

        Args:
            arn: The Amazon Resource Name (ARN) of the Application.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_connect_service_applications_api("/applications/{Arn}"),
            path_params=[param[str]("Arn", arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApplicationsRequestUpdateApplication | ApplicationsRequestUpdateApplicationDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_application_error_mapper,
            request_options=request_options,
        )
