from constants import *  # noqa
import constants as c

def test_order_status_members():
    assert c.ORDER_STATUS_ALL == ("pending", "paid", "shipped", "cancelled")

def test_cancelled_spelling():
    assert c.ORDER_STATUS_CANCELLED == "cancelled"

def test_priority():
    assert c.PRIORITY_HIGH == 3
