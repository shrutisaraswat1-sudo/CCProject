from selenium.webdriver.common.by import By

class ContactsLocators:

    HOME_BTN = By.ID, 'clrcap.CCClient:id/btn_menu'
    MENU_TITLE = By.ID, 'clrcap.CCClient:id/tvMenuTitle'
    DEVICE_NUMBER = By.ID, 'clrcap.CCClient:id/my_number'
    BACK_BTN = By.ID, "ib_toolbar_back"
    CONTACT_APP = By.ID, 'btnContacts'
    SEARCH_BAR = By.ID, 'clrcap.CCClient:id/et_search'
    ADD_BUTTON = By.ID, 'clrcap.CCClient:id/btn_add_contact'
    ADD_NUMBER_BTN = By.XPATH, '//android.widget.TextView[@text="ADD NUMBER"]'
    FIRST_NAME = By.ID, 'clrcap.CCClient:id/et_first_name'
    LAST_NAME = By.ID, 'clrcap.CCClient:id/et_last_name'
    PHONE_NUMBER = By.ID, 'clrcap.CCClient:id/et_phone'
    SAVE_BTN = By.ID, 'clrcap.FlashKeyboard/bg_save'
    SAVED_PHONE_NUMBER = By.ID, 'clrcap.CCClient:id/textViewPhoneNumber'
    HEART_ICON = By.ID, 'clrcap.CCClient:id/cb_favorite'

    SAVED_NAME = By.ID, 'clrcap.CCClient:id/tv_full_name'
    EDIT_BTN = By.ID, "clrcap.CCClient:id/btn_edit"
    DELETE_BTN = By.ID, 'clrcap.CCClient:id/ib_toolbar_delete'
    YES_BTN = By.XPATH, '//android.widget.Button[@resource-id="clrcap.CCClient:id/btnYes"]'
    NO_BTN = By.ID, 'clrcap.CCClient:id/btnNo'
    NO_MATCH_FOUND = By.ID, 'clrcap.CCClient:id/tv_empty'
    CLEAR_BTN = By.ID, 'clrcap.CCClient:id/ib_clear'
    CLOSE_BTN = By.ID, 'clrcap.CCClient:id/ib_toolbar_cancel'
    TOOLBAR_TITLE = By.ID, 'clrcap.CCClient:id/tv_toolbar_title'
    DROP_DOWN = By.ID, 'clrcap.CCClient:id/spinner'
    WORK = By.XPATH, '//android.widget.CheckedTextView[@resource-id="android:id/text1" and @text="Mobile"]'
    HOME = By.XPATH, '//android.widget.CheckedTextView[@resource-id="android:id/text1" and @text="Home"]'
    OTHERS = By.XPATH, '//android.widget.CheckedTextView[@resource-id="android:id/text1" and @text="Other"]'
    AVTAR = By.ID, 'clrcap.CCClient:id/txt_avatar_letter'
    REDCROSS = By.ID, 'clrcap.CCClient:id/iv_cancel'
    FULLNAME = By.ID, 'clrcap.CCClient:id/textViewFullname'
    HEART_ON_AVTAR = By.ID, 'clrcap.CCClient:id/iv_contact_favorite'
    CALLING = By.ID, 'clrcap.CCClient:id/imgCall'
    CAPTION_PANEL = By.XPATH, '//android.widget.TextView[@resource-id="clrcap.CCClient:id/tv_caption" and @text="Connecting to Captioner…"]'
    CONTACT_LIST_LOCATOR = By.ID, 'clrcap.CCClient:id/textViewFullname'
    CONTACT_APP_HOME=By.XPATH,'//android.widget.TextView[@resource-id="clrcap.CCClient:id/textViewCustom" and @text="CONTACTS"]'

