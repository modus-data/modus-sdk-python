Managed tables
==============

Use ``client.tables`` to create, query, edit, and export managed tables.
For exports, prepare a handle and redeem it with the same scope. Use
``result.csv`` when it is present. For file-backed revisions, download the
CSV from the short-lived ``result.url``.

.. autoclass:: modus.resources.tables.TablesResource
   :members:
   :inherited-members:
   :exclude-members: __init__

.. autoclass:: modus.resources.tables.AsyncTablesResource
   :members:
   :inherited-members:
   :exclude-members: __init__
