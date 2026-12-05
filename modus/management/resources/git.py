"""Manage the organization's Git connection."""

from modus._generated.resources.management.git import _AsyncGitResourceBase, _GitResourceBase


class GitResource(_GitResourceBase):
    """Manage the organization's Git connection."""


class AsyncGitResource(_AsyncGitResourceBase):
    """Manage the organization's Git connection asynchronously."""
