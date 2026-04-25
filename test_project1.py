import log_analysis

def test_invalid_login_counts():
    result = log_analysis.get_invalid_logins()
    assert isinstance(result, dict)
    assert len(result) > 0

def test_compare_invalid_ips():
    ips = log_analysis.compare_invalid_IPs()
    assert isinstance(ips, set)
    assert len(ips) > 0

def test_auth_times_format():
    times = log_analysis.get_user_auth_times("root")
    if len(times) > 0:
        assert isinstance(times[0], str)
