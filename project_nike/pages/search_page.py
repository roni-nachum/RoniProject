


class searchPage():

    def __init__(self, page):
        print("Into SearchPage init")
        self.page = page

    def get_first_product(self):
        print('getting the first price of product')
        search = self.page.locator("[id='gn-search-input']")


    def women_category(self):
        print('women category')
        women = self.page.query_selector_all("[class='menu-hover-trigger-link']")




