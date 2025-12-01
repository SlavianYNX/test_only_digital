from base_page import BasePage
from locators import Locators


class TestFooterJob:
    
    def test_footer_job_page(self, driver):
        base = BasePage(driver)
        base.wait_element_load(Locators.preload_page)
        base.wait_element_to_be_clickable(Locators.button_cookies)
        base.time_sleep(3)
        base.click_button(Locators.button_cookies)
        base.wait_element_to_be_clickable(Locators.link_job)
        base.click_button(Locators.link_job)
        base.wait_element_load(Locators.footer_job_page)
        base.scroll_to_element(Locators.footer_job_page)
        assert base.check_element(Locators.footer_job_page)
        print(f"Элемент 'footer' найден на странице вакансий")
        assert base.check_element_text(Locators.job_page) == 'Политика конфиденциальности'
        print(f"Элемент 'Политика конфиденциальности' найден на странице вакансий")
        assert base.check_element(Locators.element_text)
