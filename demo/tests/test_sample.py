from demo_app import shipping_cost


def test_small_parcel():
    assert shipping_cost(1) == 200


def test_large_parcel():
    assert shipping_cost(3) == 350
