from playwright.sync_api import sync_playwright, expect, Page

class resultsPage:
    def __init__(self, page:Page):
        self.addToCartBtn = page.locator("((//span[contains(text(),'iPhone 17 Pro 256 GB')])/ancestor::div[@class='puisg-col-inner']//button[@aria-label = 'Add to cart'])[1]")
        # self.addToCartBtn = lambda product : page.locator(f"(//span[contains(text(),'{product}')]/ancestor::div[@class='puisg-col-inner']//button[@aria-label='Add to cart'])[1]")
        self.cartCount = page.locator("span#nav-cart-count")
        

    def addAnItemToCart(self):
        self.addToCartBtn.click()

    def getCartCount(self):
        return self.cartCount.text_content()