Scopes
======

Read and chat with scopes (``client.scopes``).

.. autoclass:: modus.resources.scopes.ScopesResource
   :members:
   :exclude-members: __init__

.. autoclass:: modus.resources.scopes.AsyncScopesResource
   :members:
   :exclude-members: __init__

Context items
-------------

Use ``client.scopes.context_items(scope_id)`` to create user content or custom context,
or to list, fetch, edit and delete items permitted by the caller’s access.
Newly created items are immediately usable in the same session. ``in_scope`` reports
inclusion in composed context only; creation does not change the scope selection.

.. autoclass:: modus.resources.scopes.context_items.ScopeContextItemsResource
   :members:
   :inherited-members:
   :exclude-members: __init__

.. autoclass:: modus.resources.scopes.context_items.AsyncScopeContextItemsResource
   :members:
   :inherited-members:
   :exclude-members: __init__
