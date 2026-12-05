from dataclasses import dataclass

@dataclass
class RetryPolicy:
    max_attempts: int = 3
    backoff_seconds: float = 1.5
    jitter: bool = True

@dataclass
class User:
    name: str = None
    age: str = None
    active: bool = True

