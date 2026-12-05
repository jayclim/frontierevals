from client import Client

def rec():
    calls = []
    return calls, (lambda m, p: calls.append((m, p)) or (m, p))

def test_get_user():
    calls, t = rec()
    Client(t).get_user(42)
    assert calls == [("GET", "/api/v1/users/42")]

def test_delete_user():
    calls, t = rec()
    Client(t).delete_user(7)
    assert calls == [("DELETE", "/api/v1/users/7")]

def test_list_users():
    calls, t = rec()
    Client(t).list_users()
    assert calls == [("GET", "/api/v1/users")]
