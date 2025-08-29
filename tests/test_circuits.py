from quantbench.circuits import make_ghz, make_qft, make_random, make_hardware_efficient


def test_ghz_shape():
    qc = make_ghz(4, measure=True)
    assert qc.num_qubits == 4
    assert qc.num_clbits == 4


def test_qft_min():
    qc = make_qft(3, measure=False)
    assert qc.num_qubits == 3
    assert qc.num_clbits == 0


def test_random_measure_all():
    qc = make_random(5, 10, measure=True)
    assert qc.num_clbits == 5


def test_he_depth():
    qc = make_hardware_efficient(3, depth=2, measure=True)
    assert qc.num_qubits == 3
    assert qc.num_clbits == 3