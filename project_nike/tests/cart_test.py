from jb_60.project_nike.pages import cart_page
from jb_60.project_nike.pages.cart_page import cartPage
from jb_60.project_nike.pages.product_page import productPage


class TestProduct():

    def test_add_dunk(self, setup_nike):
        print('dunk added to the cart')
        page = setup_nike
        search = page.locator("[id= 'gn-search-input']")
        cart_page = cartPage(page)
        search.click()
        search.clear()
        search.fill("dunk")
        search.press("Enter")
        dunk = page.wait_for_selector("a[aria-label='Nike Dunk Low Next Nature']")
        dunk.click()
        page.wait_for_selector("a[ data-testid=pdp-grid-selector-grid']")
        size = page.locator("a[id='grid-selector-input-']:not([aria-disabled])").first.click()
        #product.click()
        size_button = cart_page.get_size(size = 38)
        bag_button = cart_page.get_bag_button()
        cart = cart_page.get_cart()








