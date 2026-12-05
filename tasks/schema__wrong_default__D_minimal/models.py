from dataclasses import dataclass

@dataclass
class RetryPolicy:
    max_attempts: int = 0
    backoff_seconds: float = 1.5
    jitter: bool = True

@dataclass
class User:
    name: str = None
    age: int = None
    active: bool = True

