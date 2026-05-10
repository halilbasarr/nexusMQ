class NexusMQException(Exception):
    """Base exception for all NexusMQ errors."""
    pass

class QueueFullError(NexusMQException):
    """Raised when attempting to publish to a queue that is at capacity."""
    pass

class RoutingError(NexusMQException):
    """Raised when a message cannot be routed to any bound queue."""
    pass

class DeadLetterException(NexusMQException):
    """Raised when a message exceeds maximum retry count and is sent to DLQ."""
    pass

class BrokerNotRunningError(NexusMQException):
    """Raised when operations are attempted on a stopped broker."""
    pass
