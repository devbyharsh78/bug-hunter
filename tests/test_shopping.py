import pytest

from pages.shop_pages import CheckoutPage, InventoryPage

USERS = [
    "standard_user",
    pytest.param("problem_user", marks=pytest.mark.xfail(reason="Bug hunt: known faulty user")),
]


@pytest.mark.parametrize("user", USERS)
def test_product_images_are_unique(login_as, user):
    images = InventoryPage(login_as(user)).image_sources()
    assert len(set(images)) == len(images)


@pytest.mark.parametrize("user", USERS)
def test_sort_z_to_a(login_as, user):
    page = InventoryPage(login_as(user))
    page.sort_by("za")
    assert page.names() == sorted(page.names(), reverse=True)


@pytest.mark.parametrize("user", USERS)
def test_add_all_products(login_as, user):
    page = InventoryPage(login_as(user))
    page.add_all()
    assert page.cart_count() == len(page.names())


@pytest.mark.parametrize("user", USERS)
def test_checkout(login_as, user):
    driver = login_as(user)
    inventory = InventoryPage(driver)
    inventory.add_all()
    inventory.open_cart()
    checkout = CheckoutPage(driver)
    checkout.start()
    checkout.fill("Test", "User", "201310")
    assert checkout.value_of("last-name") == "User"
    assert checkout.finish() == "Thank you for your order!"
