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
from ..errors.associate_instance_storage_config_error import (
    AssociateInstanceStorageConfigErrorBody,
    associate_instance_storage_config_error_mapper,
)
from ..errors.describe_instance_storage_config_error import (
    DescribeInstanceStorageConfigErrorBody,
    describe_instance_storage_config_error_mapper,
)
from ..errors.disassociate_instance_storage_config_error import (
    DisassociateInstanceStorageConfigErrorBody,
    disassociate_instance_storage_config_error_mapper,
)
from ..errors.list_instance_storage_configs2_error import (
    ListInstanceStorageConfigs2ErrorBody,
    list_instance_storage_configs2_error_mapper,
)
from ..errors.update_instance_storage_config_error import (
    UpdateInstanceStorageConfigErrorBody,
    update_instance_storage_config_error_mapper,
)
from ..models.associate_instance_storage_config_response import AssociateInstanceStorageConfigResponse
from ..models.describe_instance_storage_config_response import DescribeInstanceStorageConfigResponse
from ..models.enums.resource_type_variant_zypxlp import ResourceTypeVariantZypxlpOrStr
from ..models.instance_storage_config_request import InstanceStorageConfigRequest, InstanceStorageConfigRequestDict
from ..models.instance_storage_config_request_update_instance_storage_config import (
    InstanceStorageConfigRequestUpdateInstanceStorageConfig,
    InstanceStorageConfigRequestUpdateInstanceStorageConfigDict,
)
from ..models.list_instance_storage_configs_response import ListInstanceStorageConfigsResponse
from ..server.server import Server


class StorageConfig:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StorageConfigWithRawResponse(client, server, auth)

    def associate_instance_storage_config(
        self,
        instance_id: str,
        *,
        body: InstanceStorageConfigRequest | InstanceStorageConfigRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AssociateInstanceStorageConfigResponse:
        """This API is in preview release for Connect Customer and is subject to change. Associates a storage resource
        type for the first time. You can only associate one type of storage configuration in a single call. This means,
        for example, that you can't define an instance with multiple S3 buckets for storing chat transcripts. This API
        does not create a resource that doesn't exist. It only associates it to the instance. Ensure that the resource
        being specified in the storage configuration, like an S3 bucket, exists when being used for association.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceConflictException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | ResourceConflictException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.associate_instance_storage_config(
                instance_id, body=body, request_options=request_options
            ),
        )

    def describe_instance_storage_config(
        self,
        instance_id: str,
        association_id: str,
        resource_type: ResourceTypeVariantZypxlpOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeInstanceStorageConfigResponse:
        """This API is in preview release for Connect Customer and is subject to change. Retrieves the current storage
        configurations for the specified resource type, association ID, and instance ID.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            association_id: The existing association identifier that uniquely identifies the resource type and storage
                config for the given instance ID.
            resource_type: A valid resource type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_instance_storage_config(
                instance_id, association_id, resource_type, request_options=request_options
            ),
        )

    def disassociate_instance_storage_config(
        self,
        instance_id: str,
        association_id: str,
        resource_type: ResourceTypeVariantZypxlpOrStr,
        *,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """This API is in preview release for Connect Customer and is subject to change. Removes the storage type
        configurations for the specified resource type and association ID.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            association_id: The existing association identifier that uniquely identifies the resource type and storage
                config for the given instance ID.
            resource_type: A valid resource type.
            client_token: A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
                If not provided, the Amazon Web Services SDK populates this field. For more information about
                idempotency, see Making retries safe with idempotent APIs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_instance_storage_config(
                instance_id, association_id, resource_type, client_token=client_token, request_options=request_options
            ),
        )

    def list_instance_storage_configs2(
        self,
        instance_id: str,
        resource_type: ResourceTypeVariantZypxlpOrStr,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListInstanceStorageConfigsResponse:
        """This API is in preview release for Connect Customer and is subject to change. Returns a paginated list of
        storage configs for the identified instance and resource type.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            resource_type: A valid resource type.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.list_instance_storage_configs2(
                instance_id,
                resource_type,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def update_instance_storage_config(
        self,
        instance_id: str,
        association_id: str,
        resource_type: ResourceTypeVariantZypxlpOrStr,
        *,
        body: (
            InstanceStorageConfigRequestUpdateInstanceStorageConfig
            | InstanceStorageConfigRequestUpdateInstanceStorageConfigDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """This API is in preview release for Connect Customer and is subject to change. Updates an existing
        configuration for a resource type. This API is idempotent.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            association_id: The existing association identifier that uniquely identifies the resource type and storage
                config for the given instance ID.
            resource_type: A valid resource type.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_instance_storage_config(
                instance_id, association_id, resource_type, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> StorageConfigWithRawResponse:
        return self._with_raw_response


class AsyncStorageConfig:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStorageConfigWithRawResponse(client, server, auth)

    async def associate_instance_storage_config(
        self,
        instance_id: str,
        *,
        body: InstanceStorageConfigRequest | InstanceStorageConfigRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AssociateInstanceStorageConfigResponse:
        """This API is in preview release for Connect Customer and is subject to change. Associates a storage resource
        type for the first time. You can only associate one type of storage configuration in a single call. This means,
        for example, that you can't define an instance with multiple S3 buckets for storing chat transcripts. This API
        does not create a resource that doesn't exist. It only associates it to the instance. Ensure that the resource
        being specified in the storage configuration, like an S3 bucket, exists when being used for association.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceConflictException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | ResourceConflictException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.associate_instance_storage_config(
                instance_id, body=body, request_options=request_options
            ),
        )

    async def describe_instance_storage_config(
        self,
        instance_id: str,
        association_id: str,
        resource_type: ResourceTypeVariantZypxlpOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeInstanceStorageConfigResponse:
        """This API is in preview release for Connect Customer and is subject to change. Retrieves the current storage
        configurations for the specified resource type, association ID, and instance ID.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            association_id: The existing association identifier that uniquely identifies the resource type and storage
                config for the given instance ID.
            resource_type: A valid resource type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_instance_storage_config(
                instance_id, association_id, resource_type, request_options=request_options
            ),
        )

    async def disassociate_instance_storage_config(
        self,
        instance_id: str,
        association_id: str,
        resource_type: ResourceTypeVariantZypxlpOrStr,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """This API is in preview release for Connect Customer and is subject to change. Removes the storage type
        configurations for the specified resource type and association ID.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            association_id: The existing association identifier that uniquely identifies the resource type and storage
                config for the given instance ID.
            resource_type: A valid resource type.
            client_token: A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
                If not provided, the Amazon Web Services SDK populates this field. For more information about
                idempotency, see Making retries safe with idempotent APIs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_instance_storage_config(
                instance_id, association_id, resource_type, client_token=client_token, request_options=request_options
            ),
        )

    async def list_instance_storage_configs2(
        self,
        instance_id: str,
        resource_type: ResourceTypeVariantZypxlpOrStr,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListInstanceStorageConfigsResponse:
        """This API is in preview release for Connect Customer and is subject to change. Returns a paginated list of
        storage configs for the identified instance and resource type.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            resource_type: A valid resource type.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_instance_storage_configs2(
                instance_id,
                resource_type,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def update_instance_storage_config(
        self,
        instance_id: str,
        association_id: str,
        resource_type: ResourceTypeVariantZypxlpOrStr,
        *,
        body: (
            InstanceStorageConfigRequestUpdateInstanceStorageConfig
            | InstanceStorageConfigRequestUpdateInstanceStorageConfigDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """This API is in preview release for Connect Customer and is subject to change. Updates an existing
        configuration for a resource type. This API is idempotent.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            association_id: The existing association identifier that uniquely identifies the resource type and storage
                config for the given instance ID.
            resource_type: A valid resource type.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_instance_storage_config(
                instance_id, association_id, resource_type, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncStorageConfigWithRawResponse:
        return self._with_raw_response


class StorageConfigWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_instance_storage_config(
        self,
        instance_id: str,
        *,
        body: InstanceStorageConfigRequest | InstanceStorageConfigRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateInstanceStorageConfigResponse, AssociateInstanceStorageConfigErrorBody]:
        """This API is in preview release for Connect Customer and is subject to change. Associates a storage resource
        type for the first time. You can only associate one type of storage configuration in a single call. This means,
        for example, that you can't define an instance with multiple S3 buckets for storing chat transcripts. This API
        does not create a resource that doesn't exist. It only associates it to the instance. Ensure that the resource
        being specified in the storage configuration, like an S3 bucket, exists when being used for association.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/instance/{InstanceId}/storage-config"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InstanceStorageConfigRequest | InstanceStorageConfigRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AssociateInstanceStorageConfigResponse],
            error_mapper=associate_instance_storage_config_error_mapper,
            request_options=request_options,
        )

    def describe_instance_storage_config(
        self,
        instance_id: str,
        association_id: str,
        resource_type: ResourceTypeVariantZypxlpOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeInstanceStorageConfigResponse, DescribeInstanceStorageConfigErrorBody]:
        """This API is in preview release for Connect Customer and is subject to change. Retrieves the current storage
        configurations for the specified resource type, association ID, and instance ID.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            association_id: The existing association identifier that uniquely identifies the resource type and storage
                config for the given instance ID.
            resource_type: A valid resource type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/instance/{InstanceId}/storage-config/{AssociationId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("AssociationId", association_id)],
            query_params=[param[ResourceTypeVariantZypxlpOrStr]("resourceType", resource_type)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeInstanceStorageConfigResponse],
            error_mapper=describe_instance_storage_config_error_mapper,
            request_options=request_options,
        )

    def disassociate_instance_storage_config(
        self,
        instance_id: str,
        association_id: str,
        resource_type: ResourceTypeVariantZypxlpOrStr,
        *,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DisassociateInstanceStorageConfigErrorBody]:
        """This API is in preview release for Connect Customer and is subject to change. Removes the storage type
        configurations for the specified resource type and association ID.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            association_id: The existing association identifier that uniquely identifies the resource type and storage
                config for the given instance ID.
            resource_type: A valid resource type.
            client_token: A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
                If not provided, the Amazon Web Services SDK populates this field. For more information about
                idempotency, see Making retries safe with idempotent APIs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/instance/{InstanceId}/storage-config/{AssociationId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("AssociationId", association_id)],
            query_params=[
                param[ResourceTypeVariantZypxlpOrStr]("resourceType", resource_type),
                param[str | None]("clientToken", client_token),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=disassociate_instance_storage_config_error_mapper,
            request_options=request_options,
        )

    def list_instance_storage_configs2(
        self,
        instance_id: str,
        resource_type: ResourceTypeVariantZypxlpOrStr,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInstanceStorageConfigsResponse, ListInstanceStorageConfigs2ErrorBody]:
        """This API is in preview release for Connect Customer and is subject to change. Returns a paginated list of
        storage configs for the identified instance and resource type.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            resource_type: A valid resource type.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/instance/{InstanceId}/storage-configs"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[
                param[ResourceTypeVariantZypxlpOrStr]("resourceType", resource_type),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListInstanceStorageConfigsResponse],
            error_mapper=list_instance_storage_configs2_error_mapper,
            request_options=request_options,
        )

    def update_instance_storage_config(
        self,
        instance_id: str,
        association_id: str,
        resource_type: ResourceTypeVariantZypxlpOrStr,
        *,
        body: (
            InstanceStorageConfigRequestUpdateInstanceStorageConfig
            | InstanceStorageConfigRequestUpdateInstanceStorageConfigDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateInstanceStorageConfigErrorBody]:
        """This API is in preview release for Connect Customer and is subject to change. Updates an existing
        configuration for a resource type. This API is idempotent.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            association_id: The existing association identifier that uniquely identifies the resource type and storage
                config for the given instance ID.
            resource_type: A valid resource type.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/instance/{InstanceId}/storage-config/{AssociationId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("AssociationId", association_id)],
            query_params=[param[ResourceTypeVariantZypxlpOrStr]("resourceType", resource_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    InstanceStorageConfigRequestUpdateInstanceStorageConfig
                    | InstanceStorageConfigRequestUpdateInstanceStorageConfigDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_instance_storage_config_error_mapper,
            request_options=request_options,
        )


class AsyncStorageConfigWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_instance_storage_config(
        self,
        instance_id: str,
        *,
        body: InstanceStorageConfigRequest | InstanceStorageConfigRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateInstanceStorageConfigResponse, AssociateInstanceStorageConfigErrorBody]:
        """This API is in preview release for Connect Customer and is subject to change. Associates a storage resource
        type for the first time. You can only associate one type of storage configuration in a single call. This means,
        for example, that you can't define an instance with multiple S3 buckets for storing chat transcripts. This API
        does not create a resource that doesn't exist. It only associates it to the instance. Ensure that the resource
        being specified in the storage configuration, like an S3 bucket, exists when being used for association.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/instance/{InstanceId}/storage-config"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InstanceStorageConfigRequest | InstanceStorageConfigRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AssociateInstanceStorageConfigResponse],
            error_mapper=associate_instance_storage_config_error_mapper,
            request_options=request_options,
        )

    async def describe_instance_storage_config(
        self,
        instance_id: str,
        association_id: str,
        resource_type: ResourceTypeVariantZypxlpOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeInstanceStorageConfigResponse, DescribeInstanceStorageConfigErrorBody]:
        """This API is in preview release for Connect Customer and is subject to change. Retrieves the current storage
        configurations for the specified resource type, association ID, and instance ID.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            association_id: The existing association identifier that uniquely identifies the resource type and storage
                config for the given instance ID.
            resource_type: A valid resource type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/instance/{InstanceId}/storage-config/{AssociationId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("AssociationId", association_id)],
            query_params=[param[ResourceTypeVariantZypxlpOrStr]("resourceType", resource_type)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeInstanceStorageConfigResponse],
            error_mapper=describe_instance_storage_config_error_mapper,
            request_options=request_options,
        )

    async def disassociate_instance_storage_config(
        self,
        instance_id: str,
        association_id: str,
        resource_type: ResourceTypeVariantZypxlpOrStr,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DisassociateInstanceStorageConfigErrorBody]:
        """This API is in preview release for Connect Customer and is subject to change. Removes the storage type
        configurations for the specified resource type and association ID.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            association_id: The existing association identifier that uniquely identifies the resource type and storage
                config for the given instance ID.
            resource_type: A valid resource type.
            client_token: A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
                If not provided, the Amazon Web Services SDK populates this field. For more information about
                idempotency, see Making retries safe with idempotent APIs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/instance/{InstanceId}/storage-config/{AssociationId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("AssociationId", association_id)],
            query_params=[
                param[ResourceTypeVariantZypxlpOrStr]("resourceType", resource_type),
                param[str | None]("clientToken", client_token),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=disassociate_instance_storage_config_error_mapper,
            request_options=request_options,
        )

    async def list_instance_storage_configs2(
        self,
        instance_id: str,
        resource_type: ResourceTypeVariantZypxlpOrStr,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInstanceStorageConfigsResponse, ListInstanceStorageConfigs2ErrorBody]:
        """This API is in preview release for Connect Customer and is subject to change. Returns a paginated list of
        storage configs for the identified instance and resource type.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            resource_type: A valid resource type.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/instance/{InstanceId}/storage-configs"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[
                param[ResourceTypeVariantZypxlpOrStr]("resourceType", resource_type),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListInstanceStorageConfigsResponse],
            error_mapper=list_instance_storage_configs2_error_mapper,
            request_options=request_options,
        )

    async def update_instance_storage_config(
        self,
        instance_id: str,
        association_id: str,
        resource_type: ResourceTypeVariantZypxlpOrStr,
        *,
        body: (
            InstanceStorageConfigRequestUpdateInstanceStorageConfig
            | InstanceStorageConfigRequestUpdateInstanceStorageConfigDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateInstanceStorageConfigErrorBody]:
        """This API is in preview release for Connect Customer and is subject to change. Updates an existing
        configuration for a resource type. This API is idempotent.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            association_id: The existing association identifier that uniquely identifies the resource type and storage
                config for the given instance ID.
            resource_type: A valid resource type.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/instance/{InstanceId}/storage-config/{AssociationId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("AssociationId", association_id)],
            query_params=[param[ResourceTypeVariantZypxlpOrStr]("resourceType", resource_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    InstanceStorageConfigRequestUpdateInstanceStorageConfig
                    | InstanceStorageConfigRequestUpdateInstanceStorageConfigDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_instance_storage_config_error_mapper,
            request_options=request_options,
        )
