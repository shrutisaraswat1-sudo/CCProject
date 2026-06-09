from selenium.webdriver.common.by import By

class HelpLocators:

    HELP_APP = By.XPATH, '//android.widget.TextView[@resource-id="clrcap.CCClient:id/textViewCustom" and @text="HELP VIDEOS"]'
    TOOL_BAR_BACK_BTN = By.ID, 'clrcap.CCClient:id/ib_toolbar_back'
    TOOL_BAR_ICON = By.ID, 'clrcap.CCClient:id/iv_toolbar_icon'
    TOOL_BAR_TITLE = By.ID, 'clrcap.CCClient:id/tv_toolbar_title'
    OVERVIEW = By.ID, 'clrcap.CCClient:id/btn_overview'
    USING_CAPTIONS = By.ID, 'clrcap.CCClient:id/btn_using_captions'
    CONTACTS_FAVORITES = By.ID, 'clrcap.CCClient:id/btn_contacts_favorites'
    CALL_LOG = By.ID, 'clrcap.CCClient:id/btn_call_log'
    VOICEMAIL = By.ID, 'clrcap.CCClient:id/btn_messages'
    SETTINGS = By.ID, 'clrcap.CCClient:id/btn_settings'
    ADJUSTING_VOLUME = By.ID, 'clrcap.CCClient:id/btn_adjusting_volume'
    HOME = By.ID, 'clrcap.CCClient:id/btn_menu'
    CALL_SUPPORT = By.ID, 'clrcap.CCClient:id/help_icon'
