from base_page import BasePage
from locators import Locators, Urls
from data import DataInfo

class TestFooterBlog:
    
    def test_footer_blog_page(self, driver):
        base = BasePage(driver)
        base.wait_element_load(Locators.preload_page)
        base.wait_element_to_be_clickable(Locators.button_cookies)
        base.time_sleep(3)
        base.click_button(Locators.button_cookies)
        base.wait_element_to_be_clickable(Locators.link_blog)
        base.click_button(Locators.link_blog)
        base.wait_element_load(Locators.footer)
        base.time_sleep(3)
        base.scroll_to_element(Locators.footer)
        assert base.check_element(Locators.footer)
        print(f"Элемент 'footer' найден на странице блога")
        assert base.check_element_text(Locators.email_in_page) == DataInfo.email
        print(f"Элемент 'email' найден на странице блога")
        assert base.check_element_text(Locators.phone_number) == DataInfo.number_phone
        print(f"Элемент 'phone' найден на странице блога")
        assert base.check_element_text(Locators.telegram_link) == DataInfo.telegram
        print(f"Элемент 'telegram' найден на странице блога")