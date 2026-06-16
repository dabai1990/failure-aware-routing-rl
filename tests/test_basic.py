from src.data_generator import generate_topology

def test_topology():
    g = generate_topology(10)
    assert g.shape == (10,10)