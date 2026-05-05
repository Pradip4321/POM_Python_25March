from playwright.sync_api import sync_playwright, expect
import pytest
from pages.home import homePage

# In pytest we have page fixture which has below commands
# def page():
    # with sync_playwright() as p:
        # browser = p.chromium.launch(headless=False)
        # context = browser.new_context()
        # page = context.new_page()

@pytest.mark.test1
def test_validatingTheUIOfHomeScreen(page):
        page.goto("https://www.amazon.in/")
        homePageObj = homePage(page)
        homePageObj.validateTheVisibilityOfSearchBar()
        homePageObj.validateAccountsNdListVisibility()
       

@pytest.mark.test1
def test_validatingCartVisibility(page):
        page.goto("https://www.amazon.in/")
        homePageObj = homePage(page)
        homePageObj.validateTheVisibilityOfSearchBar()
        homePageObj.validateTheVisilityOfCartIcon()

@pytest.mark.test1
def test_iphoneSearch(page):
        page.goto("https://www.amazon.in/")
        homePageObj = homePage(page)
        homePageObj.enterSearchText("iphone")
        page.wait_for_timeout(4000)

@pytest.mark.test12
def test_iphoneSearch(page):
        page.goto("https://www.amazon.in/")
        homePageObj = homePage(page)
        homePageObj.enterSearchText("Samsung S24")
        page.wait_for_timeout(4000)