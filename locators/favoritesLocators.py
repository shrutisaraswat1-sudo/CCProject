from selenium.webdriver.common.by import By

class FavoritesLocators:

    FAVORITES_APP = By.XPATH, '//android.widget.TextView[@resource-id="clrcap.CCClient:id/textViewCustom" and @text="FAVORITES"]'

    # Favorite Contact Icon
    FAVORITES_CONTACT = By.ID, 'clrcap.CCClient:id/iv_avatar'
    YES_BTN = By.ID, "clrcap.CCClient:id/btnYes"
    ADD_FAVORITE_BTN = By.ID, 'clrcap.CCClient:id/btn_add'
    SEARCH_BAR = By.ID, 'clrcap.CCClient:id/et_search'
    # HOME = By.ID, 'clrcap.CCClient:id/btn_menu'
    # ADD_BUTTON = By.ID, 'clrcap.CCClient:id/btn_add'
    ADD_BTN_ADD_FAV_CONTACT = By.ID, 'clrcap.CCClient:id/fb_add'
    HEART_BUTTON = By.ID, 'clrcap.CCClient:id/cb_favorite'
    FAV_CONTACT_ADDING = By.ID, "clrcap.CCClient:id/textViewFullname"

    CALL_LOG_TITLE = By.ID, 'clrcap.CCClient:id/tv_toolbar_title'
    MAIN_MENU_TITLE = By.ID, 'clrcap.CCClient:id/tvMenuTitle'
    AVTAR = By.ID, 'clrcap.CCClient:id/iv_avatar'
    CONTACT_NAMES = By.ID, 'clrcap.CCClient:id/txt_fav_contact_name'
    EDIT_BTN_FAV = By.ID, 'clrcap.CCClient:id/btn_edit_fav_activity'
    RED_CROSS_ON_AVTAR = By.ID, 'clrcap.CCClient:id/iv_contact_favorite'
    YES_ALERT_BTN = By.ID, 'clrcap.CCClient:id/btn_alert_yes'
    NO_VOICEMAIL_MESSAGE = By.ID, 'clrcap.CCClient:id/audioRecordsEmpty'
    HOME = By.ID, 'clrcap.CCClient:id/btn_menu'
    ADD_BUTTON = By.ID, 'clrcap.CCClient:id/btn_add'

    SAVE_BTN = By.ID, 'clrcap.CCClient:id/btn_done'
    CONTINUE = By.XPATH, '(//android.view.View[@resource-id="clrcap.CCClient:id/dividerAudioRecordItem"])[5]'
    REMOVE_CONTACT = By.XPATH, '(//android.widget.ImageView[@resource-id="clrcap.CCClient:id/iv_contact_favorite"])[1]'
    ADD_FAVORITES_TEXT = By.ID, 'clrcap.CCClient:id/tv_empty_favorites_list'
    CONTACT_APP = By.ID, 'btnContacts'
    SELECT_NUMBER = By.ID, 'clrcap.CCClient:id/txt_avatar_letter'
    EDIT_BTN = By.ID, "clrcap.CCClient:id/btn_edit"
    DELETE_BTN = By.ID, 'clrcap.CCClient:id/ib_toolbar_delete'
    CLOSE = By.ID, 'clrcap.CCClient:id/ib_toolbar_cancel'
    FAV_USER1 = By.XPATH, '(//android.widget.TextView[@resource-id="clrcap.CCClient:id/txt_fav_contact_name" and @text="Test user1"])'