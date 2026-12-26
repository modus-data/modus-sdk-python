Context
=======

Create and update context items (``mgmt.context``).

Context items can include ``data_classification`` with detected information types,
finding locations and inspection coverage. One sensitive finding is enough for the
Context item's "Contains sensitive data" badge. This is informational: it does not
change access or redact content. A sampled inspection with no findings does not
prove that the whole source is free of sensitive data.

Email matches from an exact, case-insensitive ``internal_domains`` entry are
non-sensitive; other domains are sensitive. Subdomains need their own entries.
Changing the domain list reapplies the policy to stored findings. Finding details
contain email domains, never full email addresses or matched text.

The ``data_classification`` organization setting accepts overrides for sampling,
detectors and budgets, for example ``{"maxBytes": 16000, "dailyBytes": 5000000}``.
Changing these settings requires ``security:write``. Classification inspects only
already-available text, including extracted file text; it does not fetch additional
source content.

.. autoclass:: modus.management.resources.context.context.ContextResource
   :members:
   :exclude-members: __init__

.. autoclass:: modus.management.resources.context.context.AsyncContextResource
   :members:
   :exclude-members: __init__

.. autoclass:: modus.management.resources.context.items.ContextItemsResource
   :members:
   :exclude-members: __init__

.. autoclass:: modus.management.resources.context.items.AsyncContextItemsResource
   :members:
   :exclude-members: __init__

.. autoclass:: modus.management.resources.context.custom_items.CustomContextItemsResource
   :members:
   :exclude-members: __init__

.. autoclass:: modus.management.resources.context.custom_items.AsyncCustomContextItemsResource
   :members:
   :exclude-members: __init__

.. autoclass:: modus.management.resources.context.files.ContextFilesResource
   :members:
   :exclude-members: __init__

.. autoclass:: modus.management.resources.context.files.AsyncContextFilesResource
   :members:
   :exclude-members: __init__

Typed item actions
------------------

Use ``mgmt.context.item_actions`` for validated content patches and confirmed tree deletion.

.. autoclass:: modus.management.resources.context.context.ContextItemActionsResource
   :members:
   :inherited-members:
   :exclude-members: __init__

.. autoclass:: modus.management.resources.context.context.AsyncContextItemActionsResource
   :members:
   :inherited-members:
   :exclude-members: __init__
