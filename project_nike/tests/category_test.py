from jb_60.project_nike.pages.search_page import searchPage


class TestCategory():

    def test_women_category(self,setup_nike):
        print('test end')
        page = setup_nike
        women_category_page = searchPage.women_category(page)
        search.click()
        search.clear()

