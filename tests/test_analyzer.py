from src.analyzer import extract_ip, count_failures


def test_extract_ip_from_failed_login():
    line = "Dec 10 14:32:01 server sshd[1234]: Failed password for root from 203.0.113.5 port 52144 ssh2"
    assert extract_ip(line) == "203.0.113.5"


def test_extract_ip_from_invalid_user():
    line = "Dec 10 14:32:04 server sshd[1236]: Failed password for invalid user admin from 203.0.113.5 port 52150 ssh2"
    assert extract_ip(line) == "203.0.113.5"


def test_extract_ip_ignores_accepted_login():
    line = "Dec 10 14:35:10 server sshd[1301]: Accepted password for maria from 192.0.2.10 port 40022 ssh2"
    assert extract_ip(line) is None


def test_extract_ip_handles_empty_line():
    assert extract_ip("") is None


def test_count_failures(tmp_path):
    log = tmp_path / "test.log"
    log.write_text(
        "Dec 10 14:32:01 server sshd[1]: Failed password for root from 203.0.113.5 port 1 ssh2\n"
        "Dec 10 14:32:02 server sshd[2]: Failed password for root from 203.0.113.5 port 2 ssh2\n"
        "Dec 10 14:32:03 server sshd[3]: Failed password for root from 192.0.2.1 port 3 ssh2\n"
        "Dec 10 14:32:04 server sshd[4]: Accepted password for maria from 192.0.2.10 port 4 ssh2\n",
        encoding="utf-8",
    )
    assert count_failures(str(log)) == {"203.0.113.5": 2, "192.0.2.1": 1}