from w1_ports import map_ports


def test_ports_with_port_number():
    assert map_ports([22, 80, 443]) == ["SSH", "HTTP", "HTTPS"]


def test_unknown_port_number():
    assert map_ports([139]) == ["Unknown"]


def test_empty_port_number():
    assert map_ports([]) == []


def test_dict_get_mix_known_and_unknown_keeps_order():
    ports = [443, 9999, 22, 8080, 53]
    assert map_ports(ports) == ["HTTPS", "Unknown", "SSH", "Unknown", "DNS"]


def test_dict_get_repeated_ports_keep_order():
    ports = [80, 9999, 80, 22, 9999]
    assert map_ports(ports) == ["HTTP", "Unknown", "HTTP", "SSH", "Unknown"]
