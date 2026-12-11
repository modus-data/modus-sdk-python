Scopes
======

Create, update, deploy, and configure scopes (``mgmt.scopes``).

Request Use or Manage access from a scope owner with ``mgmt.scopes.access_requests(scope_id)``.
The owner can grant individual access immediately on any scope, choosing Use or Manage
independently of the request. Existing access for other people and groups is preserved.

.. autoclass:: modus.management.resources.scopes.access_requests.ScopeAccessRequestsResource
   :members:
   :inherited-members:
   :exclude-members: __init__

.. autoclass:: modus.management.resources.scopes.access_requests.AsyncScopeAccessRequestsResource
   :members:
   :inherited-members:
   :exclude-members: __init__

.. autoclass:: modus.management.resources.scopes.scopes.ScopesResource
   :members:
   :exclude-members: __init__

.. autoclass:: modus.management.resources.scopes.scopes.AsyncScopesResource
   :members:
   :exclude-members: __init__

.. autoclass:: modus.management.resources.scopes.conversations.ScopeConversationsResource
   :members:
   :exclude-members: __init__

.. autoclass:: modus.management.resources.scopes.memories.ScopeMemoriesResource
   :members:
   :exclude-members: __init__

.. autoclass:: modus.management.resources.scopes.evaluations.ScopeEvaluationsResource
   :members:
   :exclude-members: __init__

.. autoclass:: modus.management.resources.scopes.supervision.ScopeSupervisionResource
   :members:
   :exclude-members: __init__
