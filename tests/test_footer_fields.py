from base_page import BasePage
from locators import Locators
from data import DataInfo


class TestFooterFields:
    
    def test_footer_fields_page(self, driver):
        base = BasePage(driver)
        base.wait_element_load(Locators.preload_page)
        base.wait_element_load(Locators.button_cookies)
        base.time_sleep(3)
        base.click_button(Locators.button_cookies)
        base.wait_element_to_be_clickable(Locators.link_fields)
        base.click_button(Locators.link_fields)
        base.wait_element_load(Locators.footer)
        base.scroll_to_element(Locators.footer)
        assert base.check_element(Locators.footer)
        print(f"Элемент 'footer' найден на странице направления")
        assert base.check_element_text(Locators.email_in_page) == DataInfo.email
        print(f"Элемент 'email' найден на странице направления")
        assert base.check_element_text(Locators.phone_number) == DataInfo.number_phone
        print(f"Элемент 'phone' найден на странице направления")
        assert base.check_element_text(Locators.telegram_link) == DataInfo.telegram
        print(f"Элемент 'telegram' найден на странице направления")