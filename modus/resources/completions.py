"""Generate text completions."""
from modus._generated.resources.consumption.completions import (
    _AsyncCompletionsResourceBase,
    _CompletionsResourceBase,
)


class CompletionsResource(_CompletionsResourceBase):
    """Generate text completions."""

class AsyncCompletionsResource(_AsyncCompletionsResourceBase):
    """Generate text completions asynchronously."""
