from selenium.webdriver.common.by import By


class settingsPage_locators:
    # SETTINGS LOCATORS
    AMPLIFY_RESET = By.ID, 'clrcap.CCClient:id/csv_boost'
    CONSENT_FORM_CLOSE = By.ID, 'clrcap.CCClient:id/activity_setup_prompt_button_no'
    HANDSET_VOL = By.XPATH, '(//android.widget.ImageView[@resource-id="clrcap.CCClient:id/ivUp"])[3]'
    SETTINGS_APP = By.XPATH, '//android.widget.TextView[@resource-id="clrcap.CCClient:id/textViewCustom" and @text="SETTINGS"]'
    PHONE = By.XPATH, '//android.widget.TextView[@resource-id="clrcap.CCClient:id/text_view_standart" and @text="Phone"]'
    MY_ACCOUNT = By.XPATH, '//android.widget.TextView[@resource-id="clrcap.CCClient:id/text_view_standart" and @text="My Account"]'
    NETWORK = By.XPATH, '//android.widget.TextView[@resource-id="clrcap.CCClient:id/text_view_standart" and @text="Network"]'
    DISPLAY = By.XPATH, '//android.widget.TextView[@resource-id="clrcap.CCClient:id/text_view_standart" and @text="Display"]'
    SOUNDS = By.XPATH, '//android.widget.TextView[@resource-id="clrcap.CCClient:id/text_view_standart" and @text="Sounds"]'
    FLASHER = By.XPATH, '//android.widget.TextView[@resource-id="clrcap.CCClient:id/text_view_standart" and @text="Flasher"]'
    DATE_AND_TIME = By.XPATH, '//android.widget.TextView[@resource-id="clrcap.CCClient:id/text_view_standart" and @text="Date & Time"]'
    SETTINGS_SETUP_WIZARD = By.XPATH, '//android.widget.TextView[@resource-id="clrcap.CCClient:id/text_view_standart" and @text="Setup Wizard"]'
    CONSENT_FORM = By.XPATH, '//android.widget.TextView[@resource-id="clrcap.CCClient:id/text_view_standart" and @text="Consent Forms"]'
    RESET_PHONE = By.XPATH, '//android.widget.TextView[@resource-id="clrcap.CCClient:id/text_view_standart" and @text="Reset Phone"]'
    SOFTWARE_UPDATE = By.XPATH, '//android.widget.TextView[@resource-id="clrcap.CCClient:id/text_view_standart" and @text="Software Update"]'
    ABOUT = By.XPATH, '//android.widget.TextView[@resource-id="clrcap.CCClient:id/text_view_standart" and @text="About"]'
    SETUP_WIZARD_MESSAGE = By.ID, 'clrcap.CCClient:id/tvMessage'
    CHECKING_SOFTWARE_UPDATE = By.XPATH, '//android.widget.TextView[@text="Checking software…"]'
    CANCEL_BTN = By.ID, 'clrcap.CCClient:id/btnNo'
    SOFTWARE_UPDATE_CANCEL = By.XPATH, '//android.widget.Button[@resource-id="clrcap.CCClient:id/btn_cancel"]'
    EMERGENCY_ALERT = By.XPATH, '//android.widget.TextView[@resource-id="clrcap.CCClient:id/text_view_standart" and @text="Emergency Alerts"]'
    WIFI_NETWORKS = By.XPATH, '//android.widget.TextView[@resource-id="clrcap.CCClient:id/text_view_standart" and @text="WiFi Network"]'
    WIFI_NAMES = By.ID, 'clrcap.CCClient:id/tv_wifi_name'
    TIME = By.ID, 'clrcap.CCClient:id/tvValue'
    ONE_MINUTE = By.XPATH, '//android.widget.TextView[@resource-id="android:id/text1" and @text="1 Minute"]'
    BRIGHTNESS = By.ID, 'clrcap.CCClient:id/sb_brightness'
    SETTINGS_APP_MENU = By.ID, 'clrcap.CCClient:id/text_view_standart'
    EXIT = By.ID, 'clrcap.CCClient:id/btn_no'
    HIDDEN_MENU = By.XPATH, '//android.widget.TextView[@resource-id="clrcap.CCClient:id/text_view_standart" and @text="Hidden menu"]'
    SOUNDS_SETTINGS = By.XPATH, '(//android.widget.TextView[@resource-id="clrcap.CCClient:id/text_view_standart" and @text="Sounds"])'

    HOME = By.ID, 'clrcap.CCClient:id/btn_menu'  # Home Button on Setting Screen
    # Under the Settin   gs-->Phone--->Captions
    CAPTION_SETTING = By.XPATH, '//android.widget.TextView[@resource-id="clrcap.CCClient:id/text_view_standart" and @text="Caption Settings"]'
    CAPTION_SETTINGS_TOGGLE = By.XPATH, "//android.widget.TextView[@resource-id='clrcap.CCClient:id/text_view_standart' and @text='Default Settings']/following-sibling::android.view.View[@resource-id='clrcap.CCClient:id/switch_on_off']"
    VOIP_MODE_TOGGLE = By.ID, 'clrcap.CCClient:id/voip_switch_on_off'

    ACTIVE_DAIL_SCREEN = By.ID, 'clrcap.CCClient:id/view_call_status_bar_panel_dialing_call'
    POST_CALL_REVIEW_TOOGLE = By.XPATH, "//android.widget.TextView[@resource-id='clrcap.CCClient:id/text_view_standart' and @text='Post-call Review']/following-sibling::android.view.View[@resource-id='clrcap.CCClient:id/switch_on_off']"

    # Debug Menu Locators
    CLEARECAPTIONS_TEXT = By.ID, 'clrcap.CCClient:id/logo'  # Clear Caption Text under settings--> About
    MENUCONTANT = By.ID, 'clrcap.CCClient:id/btnMenuContent'
    ACCESS_CODE = By.ID, 'clrcap.CCClient:id/access_code'  # Access code Screen appears post enabling debug menu

    NEXT_BUTTON = By.ID, 'clrcap.CCClient:id/enter'  # Next Button
    TESTMODE_VoIP_BTN = By.XPATH, '//android.widget.TextView[@text="VoIP"]'
    VOIP_SAVE_BTN = By.ID, 'clrcap.CCClient:id/btn_save_vvm_mode'
    ACCEPT = By.ID, 'clrcap.CCClient:id/activity_setup_prompt_button_yes'

    STREET_ADD = By.ID, 'clrcap.CCClient:id/address_street'
    ZIP_CODE = By.ID, 'clrcap.CCClient:id/address_zip'
    SWITCH = By.ID, 'clrcap.CCClient:id/btn_switch'
    TOOL_BAR_TITLE = By.ID, 'clrcap.CCClient:id/tv_toolbar_title'
    FIVE_MINUTE = By.XPATH, '//android.widget.TextView[@resource-id="android:id/text1" and @text="5 Minutes"]'
    TOOL_BAR_BACK_BTN = By.ID, 'clrcap.CCClient:id/ib_toolbar_back'
    SPEAKER_LEVEL_UP = By.XPATH, (
        "//android.widget.LinearLayout[@resource-id='clrcap.CCClient:id/scv_speakerphone_volume']//android.view.ViewGroup//android.widget.ImageView[@resource-id='clrcap.CCClient:id/ivUp']")
    # AMP_SPEAKERPHONE_VALUE = By.XPATH, "(//android.widget.EditText[@resource-id='clrcap.CCClient:id/etValue'])[3]"
    AMP_SPEAKERPHONE_VALUE = By.XPATH, (
        "//android.widget.LinearLayout[@resource-id='clrcap.CCClient:id/scv_speakerphone_volume']//android.view.ViewGroup//android.widget.EditText[@resource-id='clrcap.CCClient:id/etValue']")
    REMOVE_USER = By.XPATH, '//android.widget.LinearLayout[.//android.widget.TextView[@text="Remove User"]]//android.widget.ImageView[@resource-id="clrcap.CCClient:id/image_view_standart"]'
    # used to remove user profile from settings debug menu
    REMOVE_USER_PROFILE = By.XPATH, '//android.widget.TextView[@resource-id="android:id/text1" and @text="from user profile"]'
    OK_BUTTON = By.ID, 'android:id/button3'
    REGISTER = By.ID, 'clrcap.CCClient:id/activity_setup_prompt_button_yes'
    ENTER_ACCOUNT_PASSWORD = By.ID, 'clrcap.CCClient:id/et_password'
    LOGIN = By.ID, 'clrcap.CCClient:id/btn_login'
    START_BTN=By.ID,'clrcap.CCClient:id/btnNext'
    START_PROMPT_TOUR = By.ID, 'clrcap.CCClient:id/activity_setup_prompt_button_yes'
    SOFTWARE_VERSION = By.ID, 'clrcap.CCClient:id/tv_software_version'
