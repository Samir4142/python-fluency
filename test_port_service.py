from port_service import PORT_SERVICES, map_ports


def test_dict_has_at_least_ten_ports():
    assert len(PORT_SERVICES) >= 10


def test_known_ports_map_to_service_names():
    assert map_ports([22, 80, 443]) == ["SSH", "HTTP", "HTTPS"]


def test_unknown_ports_return_unknown():
    assert map_ports([8080, 9999, 22]) == ["Unknown", "Unknown", "SSH"]


def test_empty_port_list():
    assert map_ports([]) == []