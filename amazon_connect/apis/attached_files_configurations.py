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
from ..errors.describe_attached_files_configuration_error import (
    DescribeAttachedFilesConfigurationErrorBody,
    describe_attached_files_configuration_error_mapper,
)
from ..errors.list_attached_files_configurations_error import (
    ListAttachedFilesConfigurationsErrorBody,
    list_attached_files_configurations_error_mapper,
)
from ..errors.update_attached_files_configuration_error import (
    UpdateAttachedFilesConfigurationErrorBody,
    update_attached_files_configuration_error_mapper,
)
from ..models.attached_files_configurations_request import (
    AttachedFilesConfigurationsRequest,
    AttachedFilesConfigurationsRequestDict,
)
from ..models.describe_attached_files_configuration_response import DescribeAttachedFilesConfigurationResponse
from ..models.enums.attachment_scope_variant_rcslei import AttachmentScopeVariantRcsleiOrStr
from ..models.list_attached_files_configurations_response import ListAttachedFilesConfigurationsResponse
from ..models.update_attached_files_configuration_response import UpdateAttachedFilesConfigurationResponse
from ..server.server import Server


class AttachedFilesConfigurations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AttachedFilesConfigurationsWithRawResponse(client, server, auth)

    def describe_attached_files_configuration(
        self,
        instance_id: str,
        attachment_scope: AttachmentScopeVariantRcsleiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeAttachedFilesConfigurationResponse:
        """Describes the attached files configuration for the specified Connect Customer instance and attachment scope.
        If a custom configuration exists for the specified attachment scope, the custom configuration is returned. If no
        custom configuration exists, the default configuration values for that attachment scope are returned.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            attachment_scope: The scope of the attachment. Valid values are EMAIL, CHAT, CASE, and TASK.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidParameterException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_attached_files_configuration(
                instance_id, attachment_scope, request_options=request_options
            ),
        )

    def list_attached_files_configurations(
        self,
        instance_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAttachedFilesConfigurationsResponse:
        """Provides summary information about the attached files configurations for the specified Connect Customer
        instance. This API returns effective configurations (custom overrides or defaults) for each attachment scope. If
        no custom configuration exists for a scope, the default configuration values are returned.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidParameterException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.list_attached_files_configurations(
                instance_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_attached_files_configuration(
        self,
        instance_id: str,
        attachment_scope: AttachmentScopeVariantRcsleiOrStr,
        *,
        body: AttachedFilesConfigurationsRequest | AttachedFilesConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateAttachedFilesConfigurationResponse:
        """Updates the attached files configuration for the specified Connect Customer instance and attachment scope. If
        no instance-specific configuration exists, this operation creates one. Partial updates are supported—only
        specified fields are updated, while unspecified fields retain their current values.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            attachment_scope: The scope of the attachment. Valid values are EMAIL, CHAT, CASE, and TASK.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidParameterException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_attached_files_configuration(
                instance_id, attachment_scope, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AttachedFilesConfigurationsWithRawResponse:
        return self._with_raw_response


class AsyncAttachedFilesConfigurations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAttachedFilesConfigurationsWithRawResponse(client, server, auth)

    async def describe_attached_files_configuration(
        self,
        instance_id: str,
        attachment_scope: AttachmentScopeVariantRcsleiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeAttachedFilesConfigurationResponse:
        """Describes the attached files configuration for the specified Connect Customer instance and attachment scope.
        If a custom configuration exists for the specified attachment scope, the custom configuration is returned. If no
        custom configuration exists, the default configuration values for that attachment scope are returned.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            attachment_scope: The scope of the attachment. Valid values are EMAIL, CHAT, CASE, and TASK.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidParameterException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_attached_files_configuration(
                instance_id, attachment_scope, request_options=request_options
            ),
        )

    async def list_attached_files_configurations(
        self,
        instance_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAttachedFilesConfigurationsResponse:
        """Provides summary information about the attached files configurations for the specified Connect Customer
        instance. This API returns effective configurations (custom overrides or defaults) for each attachment scope. If
        no custom configuration exists for a scope, the default configuration values are returned.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidParameterException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_attached_files_configurations(
                instance_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_attached_files_configuration(
        self,
        instance_id: str,
        attachment_scope: AttachmentScopeVariantRcsleiOrStr,
        *,
        body: AttachedFilesConfigurationsRequest | AttachedFilesConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateAttachedFilesConfigurationResponse:
        """Updates the attached files configuration for the specified Connect Customer instance and attachment scope. If
        no instance-specific configuration exists, this operation creates one. Partial updates are supported—only
        specified fields are updated, while unspecified fields retain their current values.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            attachment_scope: The scope of the attachment. Valid values are EMAIL, CHAT, CASE, and TASK.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidParameterException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_attached_files_configuration(
                instance_id, attachment_scope, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAttachedFilesConfigurationsWithRawResponse:
        return self._with_raw_response


class AttachedFilesConfigurationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_attached_files_configuration(
        self,
        instance_id: str,
        attachment_scope: AttachmentScopeVariantRcsleiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeAttachedFilesConfigurationResponse, DescribeAttachedFilesConfigurationErrorBody]:
        """Describes the attached files configuration for the specified Connect Customer instance and attachment scope.
        If a custom configuration exists for the specified attachment scope, the custom configuration is returned. If no
        custom configuration exists, the default configuration values for that attachment scope are returned.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            attachment_scope: The scope of the attachment. Valid values are EMAIL, CHAT, CASE, and TASK.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/attached-files-configurations/{InstanceId}/{AttachmentScope}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[AttachmentScopeVariantRcsleiOrStr]("AttachmentScope", attachment_scope),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeAttachedFilesConfigurationResponse],
            error_mapper=describe_attached_files_configuration_error_mapper,
            request_options=request_options,
        )

    def list_attached_files_configurations(
        self,
        instance_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAttachedFilesConfigurationsResponse, ListAttachedFilesConfigurationsErrorBody]:
        """Provides summary information about the attached files configurations for the specified Connect Customer
        instance. This API returns effective configurations (custom overrides or defaults) for each attachment scope. If
        no custom configuration exists for a scope, the default configuration values are returned.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/attached-files-configurations/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAttachedFilesConfigurationsResponse],
            error_mapper=list_attached_files_configurations_error_mapper,
            request_options=request_options,
        )

    def update_attached_files_configuration(
        self,
        instance_id: str,
        attachment_scope: AttachmentScopeVariantRcsleiOrStr,
        *,
        body: AttachedFilesConfigurationsRequest | AttachedFilesConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAttachedFilesConfigurationResponse, UpdateAttachedFilesConfigurationErrorBody]:
        """Updates the attached files configuration for the specified Connect Customer instance and attachment scope. If
        no instance-specific configuration exists, this operation creates one. Partial updates are supported—only
        specified fields are updated, while unspecified fields retain their current values.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            attachment_scope: The scope of the attachment. Valid values are EMAIL, CHAT, CASE, and TASK.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/attached-files-configurations/{InstanceId}/{AttachmentScope}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[AttachmentScopeVariantRcsleiOrStr]("AttachmentScope", attachment_scope),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AttachedFilesConfigurationsRequest | AttachedFilesConfigurationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateAttachedFilesConfigurationResponse],
            error_mapper=update_attached_files_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncAttachedFilesConfigurationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_attached_files_configuration(
        self,
        instance_id: str,
        attachment_scope: AttachmentScopeVariantRcsleiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeAttachedFilesConfigurationResponse, DescribeAttachedFilesConfigurationErrorBody]:
        """Describes the attached files configuration for the specified Connect Customer instance and attachment scope.
        If a custom configuration exists for the specified attachment scope, the custom configuration is returned. If no
        custom configuration exists, the default configuration values for that attachment scope are returned.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            attachment_scope: The scope of the attachment. Valid values are EMAIL, CHAT, CASE, and TASK.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/attached-files-configurations/{InstanceId}/{AttachmentScope}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[AttachmentScopeVariantRcsleiOrStr]("AttachmentScope", attachment_scope),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeAttachedFilesConfigurationResponse],
            error_mapper=describe_attached_files_configuration_error_mapper,
            request_options=request_options,
        )

    async def list_attached_files_configurations(
        self,
        instance_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAttachedFilesConfigurationsResponse, ListAttachedFilesConfigurationsErrorBody]:
        """Provides summary information about the attached files configurations for the specified Connect Customer
        instance. This API returns effective configurations (custom overrides or defaults) for each attachment scope. If
        no custom configuration exists for a scope, the default configuration values are returned.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/attached-files-configurations/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAttachedFilesConfigurationsResponse],
            error_mapper=list_attached_files_configurations_error_mapper,
            request_options=request_options,
        )

    async def update_attached_files_configuration(
        self,
        instance_id: str,
        attachment_scope: AttachmentScopeVariantRcsleiOrStr,
        *,
        body: AttachedFilesConfigurationsRequest | AttachedFilesConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAttachedFilesConfigurationResponse, UpdateAttachedFilesConfigurationErrorBody]:
        """Updates the attached files configuration for the specified Connect Customer instance and attachment scope. If
        no instance-specific configuration exists, this operation creates one. Partial updates are supported—only
        specified fields are updated, while unspecified fields retain their current values.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            attachment_scope: The scope of the attachment. Valid values are EMAIL, CHAT, CASE, and TASK.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/attached-files-configurations/{InstanceId}/{AttachmentScope}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[AttachmentScopeVariantRcsleiOrStr]("AttachmentScope", attachment_scope),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AttachedFilesConfigurationsRequest | AttachedFilesConfigurationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateAttachedFilesConfigurationResponse],
            error_mapper=update_attached_files_configuration_error_mapper,
            request_options=request_options,
        )
