from selenium.webdriver.common.by import By


class common_locators:
    # Home Screen Locators
    MAIN_MENU_TITLE = By.ID, 'clrcap.CCClient:id/tvMenuTitle'
    DEVICE_NUMBER = By.ID, 'clrcap.CCClient:id/voipNumberMain'  # Number Display button in VoIP Mode
    TITLE = By.ID, 'clrcap.CCClient:id/toolbar'  # common locator for the title
    HOME_DURING_CALL = By.ID, 'clrcap.CCClient:id/btnMenuLayout'
    CALL_DURATION = By.ID, 'clrcap.CCClient:id/view_call_status_bar_panel_current_call_text_call_duration'

    # Common YES NO Button locators
    YES_BTN = By.XPATH, '//android.widget.Button[@resource-id="clrcap.CCClient:id/btnYes"]'
    NO_BTN = By.XPATH, '//android.widget.Button[@resource-id="clrcap.CCClient:id/btnNo"]'

    OPTIONS = By.ID, 'clrcap.CCClient:id/optionsText'  # options button During on going call Screen
    ADD_BTN = By.ID, 'clrcap.CCClient:id/btn_add'  # add button During on going call Screen
    MERGE = By.ID, 'clrcap.CCClient:id/btn_merge'  # Mere Button during the 3-way call
    VoIP_MERGED_TEXT = By.XPATH, '//android.widget.TextView[@resource-id="clrcap.CCClient:id/view_call_status_bar_panel_current_call_text_caller_name"]'
    PSTN_MERGE_TEXT = By.ID, 'clrcap.CCClient:id/view_call_status_bar_panel_other_call_image_merge_call'
    CALLNOW_BTN = By.ID, 'clrcap.CCClient:id/btn_alert_call'  # Call Now button to Add the initiate the secondary call

    CLOSE_BTN = By.XPATH, '//android.widget.TextView[@text="CLOSE"]'  # Close Button of Post call Screen i.e. common element`
    IGNORE_BTN = By.ID, 'clrcap.CCClient:id/btnIgnoreCall'
    CAPTION_BTN = By.ID, 'clrcap.CCClient:id/incCaptionRoot'

    # Green Header Locator
    GREEN_HEADER = By.XPATH, '//android.view.ViewGroup[@content-desc="Blue To Green"]'  # We need to use XPath because the ID is the same for both the green and blue headers.
    # Blue Header Locator
    BLUE_HEADER = By.XPATH, '//android.view.ViewGroup[@content-desc="Green To Blue"]'
    BUSY_SIGNAL = By.XPATH, '//android.widget.TextView[@resource-id="clrcap.CCClient:id/tv_caption" and @text="[ Busy Signal ]"]'
    POST_CALL_DURATION = By.ID, 'clrcap.CCClient:id/tv_time'

    # Answer Button on Header Part
    ANSWER_BUTTON = By.ID, 'clrcap.CCClient:id/view_call_status_bar_panel_incoming_call_button_answer'
    # Options Button
    OPTIONS_BUTTON = By.ID, 'clrcap.CCClient:id/optionsText'

    END_CALL = By.XPATH, '//android.widget.Button[@resource-id="clrcap.CCClient:id/view_call_status_bar_panel_current_call_button_action"]'
    EVENT_TITLE_CAPTIONS = By.ID, 'clrcap.CCClient:id/event_title'

    FONT = By.ID, 'clrcap.CCClient:id/btn_font'
    FONT_SCROLL_BAR = By.ID, 'clrcap.CCClient:id/font_text_size_seek_bar'
    RESUME_BUTTON = By.ID, 'clrcap.CCClient:id/view_call_status_bar_panel_current_call_button_action'
    HOME_BTN = By.ID, 'clrcap.CCClient:id/btn_menu'
    CAPTION_NOT_ENABLE_DIAL_SCREEN = By.ID, 'clrcap.CCClient:id/captions_not_enabled'
    TAP_TO_FIX_NOW = By.XPATH, '//android.widget.TextView[@text="TAP TO FIX NOW"]'
    CAPTION_ID = By.ID, "clrcap.CCClient:id/tv_caption"
    PSTN_FIRST_CALL_DURATION = By.ID, 'clrcap.CCClient:id/view_call_status_bar_panel_other_call_text_call_duration'


