from base_page import BasePage
from locators import Locators


class TestFooterContacts:
    
    def test_footer_contacts_page(self, driver):
        base = BasePage(driver)
        base.wait_element_load(Locators.preload_page)
        base.wait_element_to_be_clickable(Locators.button_cookies)
        base.time_sleep(3)
        base.click_button(Locators.button_cookies)
        base.wait_element_to_be_clickable(Locators.link_contacts)
        base.click_button(Locators.link_contacts)
        base.wait_element_load(Locators.footer_contacts_page)
        base.scroll_to_element(Locators.footer_contacts_page)
        assert base.check_element(Locators.footer_contacts_page)
        print(f"Элемент 'footer' найден на странице контактов")
        assert base.check_element_text(Locators.contacts_page) == 'Политика конфиденциальности'
        print(f"Текст 'Политики конфиденциальности' найден на странице контактов")
        assert base.check_element(Locators.element_text)
        print(f"Элемент 'creative' найден на странице контактов")
    