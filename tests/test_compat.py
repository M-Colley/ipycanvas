from ipycanvas.compat import Canvas


def test_initialize_is_a_no_op_for_a_regular_canvas():
    canvas = Canvas(width=200, height=200)

    assert canvas.initialize() is None
