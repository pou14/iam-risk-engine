"""Data models for IAM entities and events."""

from dataclasses import dataclass
from datetime import datetime
from typing import List, Optional


@dataclass
class Principal:
    id: str
    roles: List[str]
    last_seen: Optional[datetime] = None


@dataclass
class ActionEvent:
    principal_id: str
    action: str
    resource: str
    timestamp: datetime
