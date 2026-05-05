from playwright.sync_api import sync_playwright, Page, expect
import pytest

@pytest.mark.results()
def test_validatingCartCount(page: Page, homePageObj, resultsPageObj):
    # page.goto("https://www.amazon.in/")
    # homePageObj = homePage(page)
    # resultsPageObj = resultsPage(page)
    homePageObj.enterSearchText("iPhone 17 pro")
    homePageObj.clickOnSearchBtn()
    page.wait_for_timeout(4000)
    count_beforeAdding = resultsPageObj.getCartCount()
    # page.pause()
    resultsPageObj.addAnItemToCart()
    page.wait_for_timeout(3000)
    count_afterAdding = resultsPageObj.getCartCount()
    assert int(count_afterAdding) > int(count_beforeAdding)

