from selenium.webdriver.common.by import By


class Locators:
    
    preload_page = (By.CSS_SELECTOR, ".Preloader_root__YJpRG.Preloader_show-text__tnaCl")
    footer = (By.CSS_SELECTOR, ".Footer_root___6Q28")
    footer_job_page = (By.CSS_SELECTOR, ".FooterDark_root__78jjk")
    element_text = (By.XPATH, "//span[normalize-space()='creative']")
    footer_contacts_page = (By.CSS_SELECTOR, '.FooterDark_copyrightsWrapper__xRPf8')
    link_projects = (By.XPATH, "//a[@class='Header_linkItem__AqdrQ '][contains(text(),'Проекты')]")
    link_company = (By.XPATH, "//a[contains(@class,'Header_linkItem__AqdrQ')][contains(text(),'Компания')]")
    link_fields = (By.XPATH, "//a[contains(@class,'Header_linkItem__AqdrQ')][contains(text(),'Направления')]")
    link_contacts = (By.XPATH, "//a[contains(@class,'Header_linkItem__AqdrQ')][contains(text(),'Контакты')]")
    link_job = (By.XPATH, "//a[contains(@class,'Header_linkItem__AqdrQ')][contains(text(),'Карьера')]")
    link_blog = (By.XPATH, "//a[contains(@class,'Header_linkItem__AqdrQ')][contains(text(),'Блог')]")
    button_cookies = (By.XPATH, "//button[contains(text(),'Окей')]")
    email_in_page = (By.XPATH, "//a[@class='TextLink_link__8n_Xi TextLink_regular__MLL6a text1'][normalize-space()='hello@only.digital']")
    phone_number = (By.XPATH, "//a[@class='TextLink_link__8n_Xi TextLink_regular__MLL6a text1'][normalize-space()='+7 (495) 740 99 79']")
    telegram_link = (By.XPATH, "//a[@class='TextLink_link__8n_Xi TextLink_regular__MLL6a text1'][normalize-space()='@onlydigitalagency']")
    contacts_page = (By.XPATH, "//a[contains(text(),'Политика конфиденциальности')]")
    job_page = (By.XPATH, "//a[contains(text(),'Политика конфиденциальности')]")

class Urls: 
    
    main_page = "https://only.digital/"
    projects_page = "https://only.digital/projects"
    company_page = "https://only.digital/company"
    fields_page = "https://only.digital/fields"
    contacts_page = "https://only.digital/contacts"
    job_page = "https://only.digital/job"
    blog_page = "https://only.digital/blog"
   