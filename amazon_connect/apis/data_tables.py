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
from ..errors.create_data_table_error import CreateDataTableErrorBody, create_data_table_error_mapper
from ..errors.delete_data_table_error import DeleteDataTableErrorBody, delete_data_table_error_mapper
from ..errors.describe_data_table_error import DescribeDataTableErrorBody, describe_data_table_error_mapper
from ..errors.list_data_tables_error import ListDataTablesErrorBody, list_data_tables_error_mapper
from ..errors.update_data_table_metadata_error import (
    UpdateDataTableMetadataErrorBody,
    update_data_table_metadata_error_mapper,
)
from ..models.create_data_table_response import CreateDataTableResponse
from ..models.data_tables_request import DataTablesRequest, DataTablesRequestDict
from ..models.data_tables_request_update_data_table_metadata import (
    DataTablesRequestUpdateDataTableMetadata,
    DataTablesRequestUpdateDataTableMetadataDict,
)
from ..models.describe_data_table_response import DescribeDataTableResponse
from ..models.list_data_tables_response import ListDataTablesResponse
from ..models.update_data_table_metadata_response import UpdateDataTableMetadataResponse
from ..server.server import Server


class DataTables:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DataTablesWithRawResponse(client, server, auth)

    def create_data_table(
        self,
        instance_id: str,
        *,
        body: DataTablesRequest | DataTablesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDataTableResponse:
        """Creates a new data table with the specified properties. Supports the creation of all table properties except
        for attributes and values. A table with no attributes and values is a valid state for a table. The number of
        tables per instance is limited to 100 per instance. Customers can request an increase by using Amazon Web
        Services Service Quotas.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance where the data table will be created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; DuplicateResourceException InternalServiceException
                InvalidParameterException; InvalidRequestException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ``error`` is ``InvalidParameterException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.create_data_table(instance_id, body=body, request_options=request_options)
        )

    def delete_data_table(
        self, instance_id: str, data_table_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a data table and all associated attributes, versions, audits, and values. Does not update any
        references to the data table, even from other data tables. This includes dynamic values and conditional
        validations. System managed data tables are not deletable by customers. API users may delete the table at any
        time. When deletion is requested from the admin website, a warning is shown alerting the user of the most recent
        time the table and its values were accessed.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table to delete. Must also accept the table ARN. Fails
                with an error if the version is provided and is not $LATEST.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_data_table(instance_id, data_table_id, request_options=request_options)
        )

    def describe_data_table(
        self, instance_id: str, data_table_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeDataTableResponse:
        """Returns all properties for a data table except for attributes and values. All properties from CreateDataTable
        are returned as well as properties for region replication, versioning, and system tables. "Describe" is a
        deprecated term but is allowed to maintain consistency with existing operations.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias. If no alias is provided, the default behavior is identical to providing the $LATEST
                alias.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            self._with_raw_response.describe_data_table(instance_id, data_table_id, request_options=request_options)
        )

    def list_data_tables(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDataTablesResponse:
        """Lists all data tables for the specified Amazon Connect instance. Returns summary information for each table
        including basic metadata and modification details.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance whose data tables should be listed.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of data tables to return in one page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_data_tables(
                instance_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_data_table_metadata(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        body: DataTablesRequestUpdateDataTableMetadata | DataTablesRequestUpdateDataTableMetadataDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateDataTableMetadataResponse:
        """Updates the metadata properties of a data table. Accepts all fields similar to CreateDataTable, except for
        fields and tags. There are no other granular update endpoints. It does not act as a patch operation - all
        properties must be provided or defaults will be used. Fields follow the same requirements as CreateDataTable.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias. If the version is provided as part of the identifier or ARN, the version must be $LATEST.
                Providing any other alias fails with an error.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; DuplicateResourceException InternalServiceException
                InvalidParameterException; InvalidRequestException ResourceNotFoundException ThrottlingException
                ``error`` is ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException |
                ConflictException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_data_table_metadata(
                instance_id, data_table_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> DataTablesWithRawResponse:
        return self._with_raw_response


class AsyncDataTables:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDataTablesWithRawResponse(client, server, auth)

    async def create_data_table(
        self,
        instance_id: str,
        *,
        body: DataTablesRequest | DataTablesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDataTableResponse:
        """Creates a new data table with the specified properties. Supports the creation of all table properties except
        for attributes and values. A table with no attributes and values is a valid state for a table. The number of
        tables per instance is limited to 100 per instance. Customers can request an increase by using Amazon Web
        Services Service Quotas.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance where the data table will be created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; DuplicateResourceException InternalServiceException
                InvalidParameterException; InvalidRequestException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ``error`` is ``InvalidParameterException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_data_table(instance_id, body=body, request_options=request_options)
        )

    async def delete_data_table(
        self, instance_id: str, data_table_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a data table and all associated attributes, versions, audits, and values. Does not update any
        references to the data table, even from other data tables. This includes dynamic values and conditional
        validations. System managed data tables are not deletable by customers. API users may delete the table at any
        time. When deletion is requested from the admin website, a warning is shown alerting the user of the most recent
        time the table and its values were accessed.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table to delete. Must also accept the table ARN. Fails
                with an error if the version is provided and is not $LATEST.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_data_table(instance_id, data_table_id, request_options=request_options)
        )

    async def describe_data_table(
        self, instance_id: str, data_table_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeDataTableResponse:
        """Returns all properties for a data table except for attributes and values. All properties from CreateDataTable
        are returned as well as properties for region replication, versioning, and system tables. "Describe" is a
        deprecated term but is allowed to maintain consistency with existing operations.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias. If no alias is provided, the default behavior is identical to providing the $LATEST
                alias.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.describe_data_table(
                instance_id, data_table_id, request_options=request_options
            ),
        )

    async def list_data_tables(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDataTablesResponse:
        """Lists all data tables for the specified Amazon Connect instance. Returns summary information for each table
        including basic metadata and modification details.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance whose data tables should be listed.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of data tables to return in one page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_data_tables(
                instance_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_data_table_metadata(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        body: DataTablesRequestUpdateDataTableMetadata | DataTablesRequestUpdateDataTableMetadataDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateDataTableMetadataResponse:
        """Updates the metadata properties of a data table. Accepts all fields similar to CreateDataTable, except for
        fields and tags. There are no other granular update endpoints. It does not act as a patch operation - all
        properties must be provided or defaults will be used. Fields follow the same requirements as CreateDataTable.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias. If the version is provided as part of the identifier or ARN, the version must be $LATEST.
                Providing any other alias fails with an error.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; DuplicateResourceException InternalServiceException
                InvalidParameterException; InvalidRequestException ResourceNotFoundException ThrottlingException
                ``error`` is ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException |
                ConflictException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_data_table_metadata(
                instance_id, data_table_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDataTablesWithRawResponse:
        return self._with_raw_response


class DataTablesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_data_table(
        self,
        instance_id: str,
        *,
        body: DataTablesRequest | DataTablesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDataTableResponse, CreateDataTableErrorBody]:
        """Creates a new data table with the specified properties. Supports the creation of all table properties except
        for attributes and values. A table with no attributes and values is a valid state for a table. The number of
        tables per instance is limited to 100 per instance. Customers can request an increase by using Amazon Web
        Services Service Quotas.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance where the data table will be created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/data-tables/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataTablesRequest | DataTablesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDataTableResponse],
            error_mapper=create_data_table_error_mapper,
            request_options=request_options,
        )

    def delete_data_table(
        self, instance_id: str, data_table_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteDataTableErrorBody]:
        """Deletes a data table and all associated attributes, versions, audits, and values. Does not update any
        references to the data table, even from other data tables. This includes dynamic values and conditional
        validations. System managed data tables are not deletable by customers. API users may delete the table at any
        time. When deletion is requested from the admin website, a warning is shown alerting the user of the most recent
        time the table and its values were accessed.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table to delete. Must also accept the table ARN. Fails
                with an error if the version is provided and is not $LATEST.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/data-tables/{InstanceId}/{DataTableId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("DataTableId", data_table_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_data_table_error_mapper,
            request_options=request_options,
        )

    def describe_data_table(
        self, instance_id: str, data_table_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeDataTableResponse, DescribeDataTableErrorBody]:
        """Returns all properties for a data table except for attributes and values. All properties from CreateDataTable
        are returned as well as properties for region replication, versioning, and system tables. "Describe" is a
        deprecated term but is allowed to maintain consistency with existing operations.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias. If no alias is provided, the default behavior is identical to providing the $LATEST
                alias.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/data-tables/{InstanceId}/{DataTableId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("DataTableId", data_table_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeDataTableResponse],
            error_mapper=describe_data_table_error_mapper,
            request_options=request_options,
        )

    def list_data_tables(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataTablesResponse, ListDataTablesErrorBody]:
        """Lists all data tables for the specified Amazon Connect instance. Returns summary information for each table
        including basic metadata and modification details.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance whose data tables should be listed.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of data tables to return in one page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/data-tables/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDataTablesResponse],
            error_mapper=list_data_tables_error_mapper,
            request_options=request_options,
        )

    def update_data_table_metadata(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        body: DataTablesRequestUpdateDataTableMetadata | DataTablesRequestUpdateDataTableMetadataDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDataTableMetadataResponse, UpdateDataTableMetadataErrorBody]:
        """Updates the metadata properties of a data table. Accepts all fields similar to CreateDataTable, except for
        fields and tags. There are no other granular update endpoints. It does not act as a patch operation - all
        properties must be provided or defaults will be used. Fields follow the same requirements as CreateDataTable.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias. If the version is provided as part of the identifier or ARN, the version must be $LATEST.
                Providing any other alias fails with an error.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/data-tables/{InstanceId}/{DataTableId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("DataTableId", data_table_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DataTablesRequestUpdateDataTableMetadata | DataTablesRequestUpdateDataTableMetadataDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateDataTableMetadataResponse],
            error_mapper=update_data_table_metadata_error_mapper,
            request_options=request_options,
        )


class AsyncDataTablesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_data_table(
        self,
        instance_id: str,
        *,
        body: DataTablesRequest | DataTablesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDataTableResponse, CreateDataTableErrorBody]:
        """Creates a new data table with the specified properties. Supports the creation of all table properties except
        for attributes and values. A table with no attributes and values is a valid state for a table. The number of
        tables per instance is limited to 100 per instance. Customers can request an increase by using Amazon Web
        Services Service Quotas.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance where the data table will be created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/data-tables/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataTablesRequest | DataTablesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDataTableResponse],
            error_mapper=create_data_table_error_mapper,
            request_options=request_options,
        )

    async def delete_data_table(
        self, instance_id: str, data_table_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteDataTableErrorBody]:
        """Deletes a data table and all associated attributes, versions, audits, and values. Does not update any
        references to the data table, even from other data tables. This includes dynamic values and conditional
        validations. System managed data tables are not deletable by customers. API users may delete the table at any
        time. When deletion is requested from the admin website, a warning is shown alerting the user of the most recent
        time the table and its values were accessed.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table to delete. Must also accept the table ARN. Fails
                with an error if the version is provided and is not $LATEST.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/data-tables/{InstanceId}/{DataTableId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("DataTableId", data_table_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_data_table_error_mapper,
            request_options=request_options,
        )

    async def describe_data_table(
        self, instance_id: str, data_table_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeDataTableResponse, DescribeDataTableErrorBody]:
        """Returns all properties for a data table except for attributes and values. All properties from CreateDataTable
        are returned as well as properties for region replication, versioning, and system tables. "Describe" is a
        deprecated term but is allowed to maintain consistency with existing operations.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias. If no alias is provided, the default behavior is identical to providing the $LATEST
                alias.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/data-tables/{InstanceId}/{DataTableId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("DataTableId", data_table_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeDataTableResponse],
            error_mapper=describe_data_table_error_mapper,
            request_options=request_options,
        )

    async def list_data_tables(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataTablesResponse, ListDataTablesErrorBody]:
        """Lists all data tables for the specified Amazon Connect instance. Returns summary information for each table
        including basic metadata and modification details.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance whose data tables should be listed.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of data tables to return in one page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/data-tables/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDataTablesResponse],
            error_mapper=list_data_tables_error_mapper,
            request_options=request_options,
        )

    async def update_data_table_metadata(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        body: DataTablesRequestUpdateDataTableMetadata | DataTablesRequestUpdateDataTableMetadataDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDataTableMetadataResponse, UpdateDataTableMetadataErrorBody]:
        """Updates the metadata properties of a data table. Accepts all fields similar to CreateDataTable, except for
        fields and tags. There are no other granular update endpoints. It does not act as a patch operation - all
        properties must be provided or defaults will be used. Fields follow the same requirements as CreateDataTable.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias. If the version is provided as part of the identifier or ARN, the version must be $LATEST.
                Providing any other alias fails with an error.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/data-tables/{InstanceId}/{DataTableId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("DataTableId", data_table_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DataTablesRequestUpdateDataTableMetadata | DataTablesRequestUpdateDataTableMetadataDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateDataTableMetadataResponse],
            error_mapper=update_data_table_metadata_error_mapper,
            request_options=request_options,
        )
