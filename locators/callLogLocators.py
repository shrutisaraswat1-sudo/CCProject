from selenium.webdriver.common.by import By


class CallLogsLocators:
    CALL_LOG_APP = By.XPATH, '//android.widget.TextView[@resource-id="clrcap.CCClient:id/textViewCustom" and @text="CALL LOG"]'
    CALL_LOG_TITLE = By.ID, 'clrcap.CCClient:id/tv_toolbar_title'
    BACK_BTN_ON_CALL_LOG = By.ID, 'clrcap.CCClient:id/ib_toolbar_back'
    CANCEL_BUTTON = By.ID, "clrcap.CCClient:id/ib_toolbar_cancel"
    CALL_COUNT = By.ID, "clrcap.CCClient:id/count"
    CALL_LOG_ICON = By.ID, "clrcap.CCClient:id/iv_toolbar_icon"
    CC_ICON = By.ID, 'clrcap.CCClient:id/imageViewIcon'
    CALL_LOG_NAME = By.ID, 'clrcap.CCClient:id/tv_contact_name'
    CALL_LOG_DATE_AND_DURATION = By.ID, 'clrcap.CCClient:id/tv_caption_date'

    ALL_CALLS = By.ID, 'clrcap.CCClient:id/textViewDisplay'
    MISSED_CALL_TAB = By.ID, 'clrcap.CCClient:id/rb_missed_small'
    CALL_TYPES=By.XPATH,'(//android.widget.ImageView[@content-desc="MissedCallRead"])[1]'
    MISSED_CALL_TIME = By.ID, "clrcap.CCClient:id/tvTimer"
    MISSED_CALL_ARROW = By.ID, 'clrcap.CCClient:id/arrow_image'
    MISSED_CONTACT = By.ID, "clrcap.CCClient:id/tv_contact_name"
    MISSED_AVTAR = By.ID, 'clrcap.CCClient:id/iv_avatar'
    CALL_BACK_BTN = By.ID, 'clrcap.CCClient:id/iv_callback'
    TIME_DATE_OF_MISSED_CALL = By.ID, 'clrcap.CCClient:id/tv_caption_date'
    # Radio buttons
    RADIO_ALL_CALLS = By.ID, 'clrcap.CCClient:id/rb_all_small'
    RADIO_MISSED_CALLS = By.ID, 'clrcap.CCClient:id/rb_missed_small'
    CALL_LOG_CAPTIONED_TAB = By.ID, 'clrcap.CCClient:id/rb_captioned_small'

    # Button Inside the CALL_LOGS TAB
    NEXT_ARROW = By.ID, 'clrcap.CCClient:id/arrow_image'

    #CAPTIONER Container
    CAPTIONER_DURING_CALL = By.ID, 'clrcap.CCClient:id/tv_caption'

    # Bottom buttons
    HOME_BUTTON = By.ID, 'clrcap.CCClient:id/mBottomMenu'
    SEARCH_ICON = By.ID, 'clrcap.CCClient:id/btn_search'
    EDIT_BUTTON = By.ID, 'clrcap.CCClient:id/btn_edit'
    DONE_BUTTON = By.ID, "clrcap.CCClient:id/btn_done"
    DELETE_ALL_BUTTON = By.ID, "clrcap.CCClient:id/btn_delete"
    OPTION_BUTTON = By.ID, "clrcap.CCClient:id/optionsText"
    FONT_BUTTON = By.ID,"clrcap.CCClient:id/btn_font"
    CAPTION_DELETE=By.ID,"clrcap.CCClient:id/btn_extra_action"
    HOME_BUTTON_ON_DIALED_SCREEN=By.ID,"clrcap.CCClient:id/btnMenuLayout"

    # Call log container
    CALL_LOG_LIST = By.ID, "clrcap.CCClient:id/lvList"
    CALL_LOG_ITEM = By.ID, "clrcap.CCClient:id/cal_log_det_click_area"  # Clickable area for call log details
    DELETE_CALL_BUTTON = By.ID, "clrcap.CCClient:id/image_delete"
    INDIVIDUAL_DELETE_CALL=By.XPATH,'(//android.widget.ImageView[@content-desc="DeleteItem"])[1]'

    # Call details
    CALL_TYPE_IMAGE = By.ID, "clrcap.CCClient:id/ivCallType"
    CALL_DISPLAY_TEXT = By.ID, "clrcap.CCClient:id/textViewDisplay"
    CALL_TIME_TEXT = By.ID, "clrcap.CCClient:id/tvTimer"
    CALL_DURATION_TEXT = By.ID, "clrcap.CCClient:id/tv_duration"
    CALL_DAY_TEXT = By.ID,"clrcap.CCClient:id/text_header"

    # Alert dialog elements
    DELETE_ALERT_MSG = By.ID, "clrcap.CCClient:id/tv_alert_delete_title"  # Title of the delete confirmation alert
    YES_BUTTON = By.ID, "clrcap.CCClient:id/btn_alert_yes"  # Yes button in the delete confirmation alert
    NO_BUTTON = By.ID, "clrcap.CCClient:id/btn_alert_no"

    # Missed calls
    MISSED_CALL = By.ID, 'clrcap.CCClient:id/rb_missed_small'
    ARROW_BUTTON = By.XPATH, '(//android.widget.ImageView[@resource-id="clrcap.CCClient:id/arrow_image"])[1]'
    MISSED_CALL_TITLE_TOOLBAR = By.ID, 'clrcap.CCClient:id/tv_toolbar_title'
    MISSED_CALL_DATE_AND_TIME = By.ID, 'clrcap.CCClient:id/tv_caption_date'
    CALL_BACK_BUTTON = By.ID, 'clrcap.CCClient:id/iv_callback'
    HOME_BUTTON_ON_MISSED_CALL = By.ID, 'clrcap.CCClient:id/btnMenuLayout'
    CONTACT_NUMBER_OR_NAME = By.ID, 'clrcap.CCClient:id/tv_contact_name'
    AVTAR_ON_MISSED_CALL = By.ID, 'clrcap.CCClient:id/iv_avatar'
    ADD_BUTTON = By.ID, 'clrcap.CCClient:id/btn_add'  # add button in case of unknown number

    # NEW CONTACT SCREEN
    FIRST_NAME = By.ID, 'clrcap.CCClient:id/et_first_name'
    LAST_NAME = By.ID, 'clrcap.CCClient:id/et_last_name'
    ADD_NUMBER_WITH_ICON = By.ID, 'clrcap.CCClient:id/btn_add_field'
    PHONE = By.ID, 'clrcap.CCClient:id/et_phone'
    MOBILE = By.ID, 'clrcap.CCClient:id/spinner'
    CROSS_BUTTON_ICON = By.ID, 'clrcap.CCClient:id/iv_cancel'
    ADD_NUMBER_BUTTON = By.XPATH, '//android.widget.TextView[@text="ADD NUMBER"]'

    DropDown = By.ID, 'clrcap.CCClient:id/spinner'
    DropDown2 = By.XPATH, '(//android.widget.Spinner[@resource-id="clrcap.CCClient:id/spinner"])[2]'
    work = By.XPATH, '//android.widget.CheckedTextView[@resource-id="android:id/text1" and @text="Work"]'
    home = By.XPATH, '//android.widget.CheckedTextView[@resource-id="android:id/text1" and @text="Home"]'
    others = By.XPATH, '//android.widget.CheckedTextView[@resource-id="android:id/text1" and @text="Other"]'
    defaultOption = By.ID, 'android:id/text1'
    YES_BUTTON_ON_CANCEL=By.ID,'clrcap.CCClient:id/btnYes'
    NO_BUTTON_ON_CANCEL =By.ID,'clrcap.CCClient:id/btnNo'
    Delete_button=By.ID,'clrcap.CCClient:id/ib_toolbar_delete'
    CAPTIONED_CALLED=By.ID,'clrcap.CCClient:id/imageViewIcon'
    FONT = By.ID, 'clrcap.CCClient:id/btn_font'
    FONT_SCROLLBAR = By.ID, 'clrcap.CCClient:id/font_text_size_seek_bar'
    CALL_NUMBER_OR_NAME=By.XPATH,'(//android.widget.TextView[@resource-id="clrcap.CCClient:id/textViewDisplay"])[1]'
    CALL_NOW=By.ID,'clrcap.CCClient:id/btn_alert_call'
    SEARCH_BAR=By.ID,'clrcap.CCClient:id/et_search'
    NO_MATCHES_FOUND_TEXT=By.ID,'clrcap.CCClient:id/textPlaceholder'
    NO_MISSED_CALLS=By.ID,'clrcap.CCClient:id/placeholderView'
    THEME_BUTTON=By.ID,'clrcap.CCClient:id/btn_color'
    CAPTIONED_IMG=By.XPATH,'(//android.widget.ImageView[@content-desc="CaptionedCall"])[1]'
    DELETE_SINGLE_CALL=By.XPATH,'(//android.widget.ImageView[@content-desc="DeleteItem"])[1]'
    CAPTION_ICON= By.ID,'clrcap.CCClient:id/imageViewIcon'
    CAPTIONS_ALL = By.XPATH,"//android.view.ViewGroup/android.widget.TextView[@resource-id='clrcap.CCClient:id/tv_caption']"
    ARROW_ALL=By.XPATH,"(//android.view.ViewGroup[@resource-id='clrcap.CCClient:id/contraint_layout'])"
    CAPTIONS_DELETE=By.ID,"clrcap.CCClient:id/btn_extra_action"

    #clrcap.CCClient: id / arrow_imag
    SINGLE_delete=By.XPATH,'(//android.widget.ImageView[@content-desc="DeleteItem"])[1]'
    ARROW_IMAGE=By.XPATH,'(//android.widget.ImageView[@content-desc="NextArrow"])[1]'
    MISSED_CALL_NUMBER=By.XPATH,'(//android.view.ViewGroup[@resource-id="clrcap.CCClient:id/contraint_layout"])[1]'
    DropDown1 = By.ID, 'clrcap.CCClient:id/spinner'
    #common Locators
    MAIN_MENU_TITLE=By.ID,'clrcap.CCClient:id/tvMenuTitle'
    SPINNER = By.ID, 'clrcap.CCClient:id/spinner'
    CALLER_NUMBER=By.ID,'clrcap.CCClient:id/tvName'
    CALLER_TIMER=By.ID,'(//android.widget.TextView[@resource-id="clrcap.CCClient:id/tvTimer"])[1]'
    # Dropdown Options
    DROPDOWN_MOBILE = By.XPATH, '//android.widget.CheckedTextView[@resource-id="android:id/text1" and @text="Mobile"]'
    DROPDOWN_WORK = By.XPATH, '//android.widget.CheckedTextView[@resource-id="android:id/text1" and @text="Work"]'
    DROPDOWN_HOME = By.XPATH, '//android.widget.CheckedTextView[@resource-id="android:id/text1" and @text="Home"]'
    DROPDOWN_OTHER = By.XPATH, '//android.widget.CheckedTextView[@resource-id="android:id/text1" and @text="Other"]'
    CALL_LOG_ENTRY = (By.XPATH, "//android.view.ViewGroup[@resource-id='clrcap.CCClient:id/contraint_layout']")
    CALL_LOG_HOME = By.XPATH, '//android.widget.Button[@resource-id="clrcap.CCClient:id/mBottomMenu"]'
    EDIT_BTN = By.ID, "clrcap.CCClient:id/btn_edit"
    BTN_CALL_LOG = By.XPATH, '(//android.widget.RelativeLayout[@resource-id="clrcap.CCClient:id/btnCallLogs"]/android.view.ViewGroup/android.widget.LinearLayout)'
    CALL_CREATE_CONTACT = By.ID, 'clrcap.CCClient:id/btn_alert_create_new'
    FIRSTNAME = By.ID, 'clrcap.CCClient:id/et_first_name'
    LASTNAME = By.ID, 'clrcap.CCClient:id/et_last_name'
    CALL_NUMBER = By.XPATH, '(//android.widget.TextView[@resource-id="clrcap.CCClient:id/textViewDisplay"])[1]'

    @staticmethod
    def call_type_by_index(index: int):
        return (By.XPATH,
                f"(//android.view.ViewGroup[@resource-id='clrcap.CCClient:id/contraint_layout'])[{index}]/../android.widget.ImageView[@resource-id='clrcap.CCClient:id/ivCallType']")

    @staticmethod
    def phone_by_index(index: int):
        return (By.XPATH,
                f"(//android.view.ViewGroup[@resource-id='clrcap.CCClient:id/contraint_layout'])[{index}]/android.widget.TextView[@resource-id='clrcap.CCClient:id/textViewDisplay']")

    @staticmethod
    def time_by_index(index: int):
        return (By.XPATH,
                f"(//android.view.ViewGroup[@resource-id='clrcap.CCClient:id/contraint_layout'])[{index}]/android.widget.TextView[@resource-id='clrcap.CCClient:id/tvTimer']")

    # PhoneMaxLocators
    END_CALL_BUTTON=By.ID,'clrcap.CCClient:id/end_call_img'