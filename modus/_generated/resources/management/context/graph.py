# Auto-generated from the Modus API schema. Do not edit by hand.

from __future__ import annotations

from typing import List as _List
from typing import Optional

from modus._config import ModusConfig
from modus._http import AsyncHttpClient, HttpClient
from modus._openapi_invoke import invoke_operation, invoke_operation_async
from modus._retry import async_with_retry, with_retry
from modus.management.types.context_operations import (
    ContextGraphCypherRequest,
    ContextGraphCypherResponse,
    ContextGraphNodeRelationsResponse,
    ContextGraphViewResponse,
)


class _ContextGraphResourceBase:
    """Generated base for the management ``context.graph`` resource."""

    def __init__(self, http: HttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    def get_node_relations(
        self,
        *,
        uid: str,
        include_entities: Optional[bool] = None,
    ) -> ContextGraphNodeRelationsResponse:
        """
        Get relations for a Context graph node.

        **Requires:** ``context:read``

        Example:
            >>> mgmt.context.graph.get_node_relations(uid='ITEM_ID')
        """
        query: dict = {"uid": uid}
        if include_entities is not None:
            query["includeEntities"] = include_entities
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ContextGraphController_getNodeRelations",
                query=query,
            ),
            self._config.max_retries,
        )
        return ContextGraphNodeRelationsResponse.model_validate(raw)

    def get(
        self,
        *,
        platforms: Optional[_List[str]] = None,
        object_types: Optional[_List[str]] = None,
        relationship_types: Optional[_List[str]] = None,
        entity_types: Optional[_List[str]] = None,
        include_entities: Optional[bool] = None,
        include_facets: Optional[bool] = None,
        node_limit: Optional[int] = None,
    ) -> ContextGraphViewResponse:
        """
        Get a filtered Context graph.

        **Requires:** ``context:read``

        Example:
            >>> mgmt.context.graph.get()
        """
        query: dict = {}
        if platforms is not None:
            query["platforms"] = platforms
        if object_types is not None:
            query["objectTypes"] = object_types
        if relationship_types is not None:
            query["relationshipTypes"] = relationship_types
        if entity_types is not None:
            query["entityTypes"] = entity_types
        if include_entities is not None:
            query["includeEntities"] = include_entities
        if include_facets is not None:
            query["includeFacets"] = include_facets
        if node_limit is not None:
            query["nodeLimit"] = node_limit
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ContextGraphController_getGraph",
                query=query,
            ),
            self._config.max_retries,
        )
        return ContextGraphViewResponse.model_validate(raw)

    def query(self, query: ContextGraphCypherRequest) -> ContextGraphCypherResponse:
        """
        Query the Context graph with openCypher.

        Runs a read-only query in your organization’s graph. Returns result rows and a graph
        visualization. Queries are limited to 20 seconds and bounded result sizes. Invalid queries
        and writes return 400; timeouts return 422.

        **Requires:** ``context:read``

        Args:
            query: Request body; see :class:`ContextGraphCypherRequest`.

        Example:
            >>> mgmt.context.graph.query(ContextGraphCypherRequest(cypher="MATCH p=(:DataAsset)-[:READS]->(:DataAsset) RETURN p LIMIT 20"))
        """
        body = query.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ContextGraphController_queryGraph",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ContextGraphCypherResponse.model_validate(raw)


class _AsyncContextGraphResourceBase:
    """Generated base for the management ``context.graph`` resource."""

    def __init__(self, http: AsyncHttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    async def get_node_relations(
        self,
        *,
        uid: str,
        include_entities: Optional[bool] = None,
    ) -> ContextGraphNodeRelationsResponse:
        """
        Get relations for a Context graph node.

        **Requires:** ``context:read``
        """
        query: dict = {"uid": uid}
        if include_entities is not None:
            query["includeEntities"] = include_entities
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ContextGraphController_getNodeRelations",
                query=query,
            ),
            self._config.max_retries,
        )
        return ContextGraphNodeRelationsResponse.model_validate(raw)

    async def get(
        self,
        *,
        platforms: Optional[_List[str]] = None,
        object_types: Optional[_List[str]] = None,
        relationship_types: Optional[_List[str]] = None,
        entity_types: Optional[_List[str]] = None,
        include_entities: Optional[bool] = None,
        include_facets: Optional[bool] = None,
        node_limit: Optional[int] = None,
    ) -> ContextGraphViewResponse:
        """
        Get a filtered Context graph.

        **Requires:** ``context:read``
        """
        query: dict = {}
        if platforms is not None:
            query["platforms"] = platforms
        if object_types is not None:
            query["objectTypes"] = object_types
        if relationship_types is not None:
            query["relationshipTypes"] = relationship_types
        if entity_types is not None:
            query["entityTypes"] = entity_types
        if include_entities is not None:
            query["includeEntities"] = include_entities
        if include_facets is not None:
            query["includeFacets"] = include_facets
        if node_limit is not None:
            query["nodeLimit"] = node_limit
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ContextGraphController_getGraph",
                query=query,
            ),
            self._config.max_retries,
        )
        return ContextGraphViewResponse.model_validate(raw)

    async def query(self, query: ContextGraphCypherRequest) -> ContextGraphCypherResponse:
        """
        Query the Context graph with openCypher.

        Runs a read-only query in your organization’s graph. Returns result rows and a graph
        visualization. Queries are limited to 20 seconds and bounded result sizes. Invalid queries
        and writes return 400; timeouts return 422.

        **Requires:** ``context:read``

        Args:
            query: Request body; see :class:`ContextGraphCypherRequest`.
        """
        body = query.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ContextGraphController_queryGraph",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ContextGraphCypherResponse.model_validate(raw)
