from dataclasses import dataclass, field
from enum import Enum
import time
import uuid
from typing import Any

class MessageStatus(Enum):
    PENDING = "PENDING"
    PROCESSING = "PROCESSING"
    ACKNOWLEDGED = "ACKNOWLEDGED"
    FAILED = "FAILED"

class ExchangeType(Enum):
    DIRECT = "DIRECT"
    TOPIC = "TOPIC"
    FANOUT = "FANOUT"

@dataclass
class Message:
    """Represents a single message flowing through the broker."""
    topic: str
    payload: Any
    message_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: float = field(default_factory=time.time)
    retry_count: int = 0
    status: MessageStatus = MessageStatus.PENDING

    def mark_processing(self) -> None:
        self.status = MessageStatus.PROCESSING

    def mark_acknowledged(self) -> None:
        self.status = MessageStatus.ACKNOWLEDGED

    def mark_failed(self) -> None:
        self.status = MessageStatus.FAILED
