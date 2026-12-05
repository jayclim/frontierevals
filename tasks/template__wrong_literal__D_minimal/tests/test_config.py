from config_loader import load

def test_server_port():
    cfg = load()
    port = cfg.getint("server", "port")
    assert 1 <= port <= 65535, f"invalid port {port}"
    assert port == 8080

def test_db_pool():
    cfg = load()
    assert cfg.getint("db", "pool_size") == 10
    assert cfg.get("server", "host") == "0.0.0.0"
