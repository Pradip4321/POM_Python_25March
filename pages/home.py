from playwright.sync_api import sync_playwright, expect
# seachBar = "#twotabsearchtextbox"

class homePage:
    def __init__(self,page):
        self.seachBar = page.locator("#twotabsearchtextbox")
        self.accountsNdListBtn = page.get_by_text("Account & Lists")
        self.cartIcon = page.locator("#nav-cart-text-container")
        self.searchBtn = page.locator("#nav-search-submit-button")

    def validateTheVisibilityOfSearchBar(self):
        self.seachBar.wait_for(state = "visible")


    def validateAccountsNdListVisibility(self):
        expect(self.accountsNdListBtn).to_be_visible()

    def validateTheVisilityOfCartIcon(self):
        expect(self.cartIcon).to_be_visible()

    def enterSearchText(self, product):
        self.seachBar.wait_for(state = 'visible')
        self.seachBar.fill(product)
    
    def clickOnSearchBtn(self):
        self.searchBtn.click()