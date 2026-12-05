import typing
from models import RetryPolicy, User

def test_retry_defaults():
    p = RetryPolicy()
    assert p.max_attempts == 3, "retry policy must try at least 3 times by default"
    assert p.backoff_seconds == 1.5
    assert p.jitter is True

def test_user_age_is_int():
    hints = typing.get_type_hints(User)
    assert hints["age"] is int
    assert hints["name"] is str
