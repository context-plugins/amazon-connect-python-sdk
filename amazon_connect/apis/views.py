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
from ..errors.create_view_error import CreateViewErrorBody, create_view_error_mapper
from ..errors.delete_view_error import DeleteViewErrorBody, delete_view_error_mapper
from ..errors.describe_view2_error import DescribeView2ErrorBody, describe_view2_error_mapper
from ..errors.list_views_error import ListViewsErrorBody, list_views_error_mapper
from ..errors.update_view_content_error import UpdateViewContentErrorBody, update_view_content_error_mapper
from ..models.create_view_response import CreateViewResponse
from ..models.describe_view_response import DescribeViewResponse
from ..models.enums.type_list_views import TypeListViewsOrStr
from ..models.list_views_response import ListViewsResponse
from ..models.update_view_content_response import UpdateViewContentResponse
from ..models.views_request import ViewsRequest, ViewsRequestDict
from ..models.views_request_update_view_content import ViewsRequestUpdateViewContent, ViewsRequestUpdateViewContentDict
from ..server.server import Server


class Views:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ViewsWithRawResponse(client, server, auth)

    def create_view(
        self,
        instance_id: str,
        *,
        body: ViewsRequest | ViewsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateViewResponse:
        """Creates a new view with the possible status of SAVED or PUBLISHED. The views will have a unique name for each
        connect instance. It performs basic content validation if the status is SAVED or full content validation if the
        status is set to PUBLISHED. An error is returned if validation fails. It associates either the $SAVED qualifier
        or both of the $SAVED and $LATEST qualifiers with the provided view content based on the status. The view is
        idempotent if ClientToken is provided.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException; ResourceInUseException InternalServiceException
                InvalidParameterException; InvalidRequestException ResourceNotFoundException
                ServiceQuotaExceededException TooManyRequestsException ``error`` is ``InvalidParameterException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                DuplicateResourceException | TooManyRequestsException | InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.create_view(instance_id, body=body, request_options=request_options))

    def delete_view(
        self, instance_id: str, view_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the view entirely. It deletes the view and all associated qualifiers (versions and aliases).

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            view_id: The identifier of the view. Both ViewArn and ViewId can be used.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceInUseException ResourceNotFoundException TooManyRequestsException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | ResourceInUseException
                | TooManyRequestsException | InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.delete_view(instance_id, view_id, request_options=request_options))

    def describe_view2(
        self, instance_id: str, view_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeViewResponse:
        """Retrieves the view for the specified Connect Customer instance and view identifier. The view identifier can
        be supplied as a ViewId or ARN. $SAVED needs to be supplied if a view is unpublished. The view identifier can
        contain an optional qualifier, for example, :$SAVED, which is either an actual version number or an Connect
        Customer managed qualifier $SAVED | $LATEST. If it is not supplied, then $LATEST is assumed for customer managed
        views and an error is returned if there is no published content available. Version 1 is assumed for Amazon Web
        Services managed views.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            view_id: The ViewId of the view. This must be an ARN for Amazon Web Services managed views.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | TooManyRequestsException | InternalServiceException
                | RawError``."""
        return unwrap(self._with_raw_response.describe_view2(instance_id, view_id, request_options=request_options))

    def list_views(
        self,
        instance_id: str,
        *,
        type_: TypeListViewsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListViewsResponse:
        """Returns views in the given instance. Results are sorted primarily by type, and secondarily by name.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            type_: The type of the view.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | TooManyRequestsException | InternalServiceException
                | RawError``."""
        return unwrap(
            self._with_raw_response.list_views(
                instance_id,
                type_=type_,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def update_view_content(
        self,
        instance_id: str,
        view_id: str,
        *,
        body: ViewsRequestUpdateViewContent | ViewsRequestUpdateViewContentDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateViewContentResponse:
        """Updates the view content of the given view identifier in the specified Connect Customer instance. It performs
        content validation if Status is set to SAVED and performs full content validation if Status is PUBLISHED. Note
        that the $SAVED alias' content will always be updated, but the $LATEST alias' content will only be updated if
        Status is PUBLISHED.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            view_id: The identifier of the view. Both ViewArn and ViewId can be used.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceInUseException ResourceNotFoundException TooManyRequestsException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | ResourceInUseException
                | TooManyRequestsException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_view_content(
                instance_id, view_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ViewsWithRawResponse:
        return self._with_raw_response


class AsyncViews:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncViewsWithRawResponse(client, server, auth)

    async def create_view(
        self,
        instance_id: str,
        *,
        body: ViewsRequest | ViewsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateViewResponse:
        """Creates a new view with the possible status of SAVED or PUBLISHED. The views will have a unique name for each
        connect instance. It performs basic content validation if the status is SAVED or full content validation if the
        status is set to PUBLISHED. An error is returned if validation fails. It associates either the $SAVED qualifier
        or both of the $SAVED and $LATEST qualifiers with the provided view content based on the status. The view is
        idempotent if ClientToken is provided.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException; ResourceInUseException InternalServiceException
                InvalidParameterException; InvalidRequestException ResourceNotFoundException
                ServiceQuotaExceededException TooManyRequestsException ``error`` is ``InvalidParameterException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                DuplicateResourceException | TooManyRequestsException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_view(instance_id, body=body, request_options=request_options)
        )

    async def delete_view(
        self, instance_id: str, view_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the view entirely. It deletes the view and all associated qualifiers (versions and aliases).

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            view_id: The identifier of the view. Both ViewArn and ViewId can be used.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceInUseException ResourceNotFoundException TooManyRequestsException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | ResourceInUseException
                | TooManyRequestsException | InternalServiceException | RawError``."""
        return unwrap(await self._with_raw_response.delete_view(instance_id, view_id, request_options=request_options))

    async def describe_view2(
        self, instance_id: str, view_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeViewResponse:
        """Retrieves the view for the specified Connect Customer instance and view identifier. The view identifier can
        be supplied as a ViewId or ARN. $SAVED needs to be supplied if a view is unpublished. The view identifier can
        contain an optional qualifier, for example, :$SAVED, which is either an actual version number or an Connect
        Customer managed qualifier $SAVED | $LATEST. If it is not supplied, then $LATEST is assumed for customer managed
        views and an error is returned if there is no published content available. Version 1 is assumed for Amazon Web
        Services managed views.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            view_id: The ViewId of the view. This must be an ARN for Amazon Web Services managed views.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | TooManyRequestsException | InternalServiceException
                | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_view2(instance_id, view_id, request_options=request_options)
        )

    async def list_views(
        self,
        instance_id: str,
        *,
        type_: TypeListViewsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListViewsResponse:
        """Returns views in the given instance. Results are sorted primarily by type, and secondarily by name.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            type_: The type of the view.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | TooManyRequestsException | InternalServiceException
                | RawError``."""
        return unwrap(
            await self._with_raw_response.list_views(
                instance_id,
                type_=type_,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def update_view_content(
        self,
        instance_id: str,
        view_id: str,
        *,
        body: ViewsRequestUpdateViewContent | ViewsRequestUpdateViewContentDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateViewContentResponse:
        """Updates the view content of the given view identifier in the specified Connect Customer instance. It performs
        content validation if Status is set to SAVED and performs full content validation if Status is PUBLISHED. Note
        that the $SAVED alias' content will always be updated, but the $LATEST alias' content will only be updated if
        Status is PUBLISHED.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            view_id: The identifier of the view. Both ViewArn and ViewId can be used.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceInUseException ResourceNotFoundException TooManyRequestsException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | ResourceInUseException
                | TooManyRequestsException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_view_content(
                instance_id, view_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncViewsWithRawResponse:
        return self._with_raw_response


class ViewsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_view(
        self,
        instance_id: str,
        *,
        body: ViewsRequest | ViewsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateViewResponse, CreateViewErrorBody]:
        """Creates a new view with the possible status of SAVED or PUBLISHED. The views will have a unique name for each
        connect instance. It performs basic content validation if the status is SAVED or full content validation if the
        status is set to PUBLISHED. An error is returned if validation fails. It associates either the $SAVED qualifier
        or both of the $SAVED and $LATEST qualifiers with the provided view content based on the status. The view is
        idempotent if ClientToken is provided.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/views/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ViewsRequest | ViewsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateViewResponse],
            error_mapper=create_view_error_mapper,
            request_options=request_options,
        )

    def delete_view(
        self, instance_id: str, view_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteViewErrorBody]:
        """Deletes the view entirely. It deletes the view and all associated qualifiers (versions and aliases).

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            view_id: The identifier of the view. Both ViewArn and ViewId can be used.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/views/{InstanceId}/{ViewId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ViewId", view_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_view_error_mapper,
            request_options=request_options,
        )

    def describe_view2(
        self, instance_id: str, view_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeViewResponse, DescribeView2ErrorBody]:
        """Retrieves the view for the specified Connect Customer instance and view identifier. The view identifier can
        be supplied as a ViewId or ARN. $SAVED needs to be supplied if a view is unpublished. The view identifier can
        contain an optional qualifier, for example, :$SAVED, which is either an actual version number or an Connect
        Customer managed qualifier $SAVED | $LATEST. If it is not supplied, then $LATEST is assumed for customer managed
        views and an error is returned if there is no published content available. Version 1 is assumed for Amazon Web
        Services managed views.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            view_id: The ViewId of the view. This must be an ARN for Amazon Web Services managed views.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/views/{InstanceId}/{ViewId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ViewId", view_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeViewResponse],
            error_mapper=describe_view2_error_mapper,
            request_options=request_options,
        )

    def list_views(
        self,
        instance_id: str,
        *,
        type_: TypeListViewsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListViewsResponse, ListViewsErrorBody]:
        """Returns views in the given instance. Results are sorted primarily by type, and secondarily by name.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            type_: The type of the view.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/views/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[
                param[TypeListViewsOrStr | None]("type", type_),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListViewsResponse],
            error_mapper=list_views_error_mapper,
            request_options=request_options,
        )

    def update_view_content(
        self,
        instance_id: str,
        view_id: str,
        *,
        body: ViewsRequestUpdateViewContent | ViewsRequestUpdateViewContentDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateViewContentResponse, UpdateViewContentErrorBody]:
        """Updates the view content of the given view identifier in the specified Connect Customer instance. It performs
        content validation if Status is set to SAVED and performs full content validation if Status is PUBLISHED. Note
        that the $SAVED alias' content will always be updated, but the $LATEST alias' content will only be updated if
        Status is PUBLISHED.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            view_id: The identifier of the view. Both ViewArn and ViewId can be used.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/views/{InstanceId}/{ViewId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ViewId", view_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ViewsRequestUpdateViewContent | ViewsRequestUpdateViewContentDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateViewContentResponse],
            error_mapper=update_view_content_error_mapper,
            request_options=request_options,
        )


class AsyncViewsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_view(
        self,
        instance_id: str,
        *,
        body: ViewsRequest | ViewsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateViewResponse, CreateViewErrorBody]:
        """Creates a new view with the possible status of SAVED or PUBLISHED. The views will have a unique name for each
        connect instance. It performs basic content validation if the status is SAVED or full content validation if the
        status is set to PUBLISHED. An error is returned if validation fails. It associates either the $SAVED qualifier
        or both of the $SAVED and $LATEST qualifiers with the provided view content based on the status. The view is
        idempotent if ClientToken is provided.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/views/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ViewsRequest | ViewsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateViewResponse],
            error_mapper=create_view_error_mapper,
            request_options=request_options,
        )

    async def delete_view(
        self, instance_id: str, view_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteViewErrorBody]:
        """Deletes the view entirely. It deletes the view and all associated qualifiers (versions and aliases).

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            view_id: The identifier of the view. Both ViewArn and ViewId can be used.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/views/{InstanceId}/{ViewId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ViewId", view_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_view_error_mapper,
            request_options=request_options,
        )

    async def describe_view2(
        self, instance_id: str, view_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeViewResponse, DescribeView2ErrorBody]:
        """Retrieves the view for the specified Connect Customer instance and view identifier. The view identifier can
        be supplied as a ViewId or ARN. $SAVED needs to be supplied if a view is unpublished. The view identifier can
        contain an optional qualifier, for example, :$SAVED, which is either an actual version number or an Connect
        Customer managed qualifier $SAVED | $LATEST. If it is not supplied, then $LATEST is assumed for customer managed
        views and an error is returned if there is no published content available. Version 1 is assumed for Amazon Web
        Services managed views.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            view_id: The ViewId of the view. This must be an ARN for Amazon Web Services managed views.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/views/{InstanceId}/{ViewId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ViewId", view_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeViewResponse],
            error_mapper=describe_view2_error_mapper,
            request_options=request_options,
        )

    async def list_views(
        self,
        instance_id: str,
        *,
        type_: TypeListViewsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListViewsResponse, ListViewsErrorBody]:
        """Returns views in the given instance. Results are sorted primarily by type, and secondarily by name.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            type_: The type of the view.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/views/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[
                param[TypeListViewsOrStr | None]("type", type_),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListViewsResponse],
            error_mapper=list_views_error_mapper,
            request_options=request_options,
        )

    async def update_view_content(
        self,
        instance_id: str,
        view_id: str,
        *,
        body: ViewsRequestUpdateViewContent | ViewsRequestUpdateViewContentDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateViewContentResponse, UpdateViewContentErrorBody]:
        """Updates the view content of the given view identifier in the specified Connect Customer instance. It performs
        content validation if Status is set to SAVED and performs full content validation if Status is PUBLISHED. Note
        that the $SAVED alias' content will always be updated, but the $LATEST alias' content will only be updated if
        Status is PUBLISHED.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            view_id: The identifier of the view. Both ViewArn and ViewId can be used.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/views/{InstanceId}/{ViewId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ViewId", view_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ViewsRequestUpdateViewContent | ViewsRequestUpdateViewContentDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateViewContentResponse],
            error_mapper=update_view_content_error_mapper,
            request_options=request_options,
        )
