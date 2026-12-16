from w1_ports import map_ports

def test_ports_with_port_number():
    assert map_ports.get(22, "Unknown") == "SSH"
    assert map_ports.get(80, "Unknown") == "HTTP"
    assert map_ports.get(443, "Unknown") == "HTTPS"

def test_unknown_port_number():
    assert map_ports.get(139, "Unknown") == "Unknown"

# def test_empty_port_number():
#     assert map_ports.get({}) == {}

def test_dict_get_mix_known_and_unknown_keeps_order():
    ports = [443, 9999, 22, 8080, 53]
    mapped = [map_ports.get(port, "Unknown") for port in ports]
    assert mapped == ["HTTPS", "Unknown", "SSH", "Unknown", "DNS"]


def test_dict_get_repeated_ports_keep_order():
    ports = [80, 9999, 80, 22, 9999]
    mapped = [map_ports.get(port, "Unknown") for port in ports]
    assert mapped == ["HTTP", "Unknown", "HTTP", "SSH", "Unknown"]


def test_dict_get_default_none_for_unknown():
    assert map_ports.get(9999) is None