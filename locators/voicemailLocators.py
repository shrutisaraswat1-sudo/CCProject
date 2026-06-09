from selenium.webdriver.common.by import By


class VoicemailLocators:
    VOICEMAIL_BADGE_COUNTER = By.XPATH, '//android.widget.RelativeLayout[@resource-id="clrcap.CCClient:id/viewVoiceMail"]/android.view.ViewGroup/android.widget.TextView[@resource-id="clrcap.CCClient:id/textViewCount"]'
    SENT_TO_VOICEMAIL = By.ID, 'clrcap.CCClient:id/sent_to_voicemail'
    VOICEMAIL_APP = By.XPATH, '//android.widget.TextView[@resource-id="clrcap.CCClient:id/textViewCustom" and @text="VOICEMAIL"]'
    VM_DID_Number = By.XPATH, '(//android.widget.TextView[@resource-id="clrcap.CCClient:id/callerNameAudioRecordItem"])[1] '
    VM_RECORD_ITEM = By.XPATH, '(//android.view.ViewGroup[@resource-id="clrcap.CCClient:id/rootAudioRecordItem"])[1]'
    AUDIO_RECORD_ITEM = By.XPATH, '(//android.widget.ImageView[@resource-id="clrcap.CCClient:id/play_audio_record"])[1]'
    PLAY_BTN_CENTER = By.ID, 'clrcap.CCClient:id/center_play'
    PLAY_PAUSE = By.ID, 'clrcap.CCClient:id/ivPlayPause'
    TURN_ON_VOICEMAIL_CAPTION = By.ID, 'clrcap.CCClient:id/btnTurnCaptionsOnRoot'
    CONFIRM_VOICEMAIL_ON_OFF_BTN = By.ID, "clrcap.CCClient:id/btnYes"
    VM_EDIT_BUTTON = By.ID, "clrcap.CCClient:id/btn_edit"
    VM_DELETE_BUTTON = By.ID, "clrcap.CCClient:id/btn_delete"
    VM_CONFIRM_DELETE = By.ID, "clrcap.CCClient:id/btn_done"
    VM_HOME_BUTTON = By.ID, "clrcap.CCClient:id/btn_menu"
    VM_DELETE_YES_ALERT_BTN = By.ID, 'clrcap.CCClient:id/btn_alert_yes'
    CAPTURE_SENT_TO_VM_TIME = By.ID, 'clrcap.CCClient:id/tvTimer'
    CAPTURE_VM_TIME = By.XPATH, '//android.widget.TextView[@resource-id="clrcap.CCClient:id/timerAudioRecordItem"]'
    EDIT_BTN = By.ID, "clrcap.CCClient:id/btn_edit"
    DELETE_BTN_ON_VOICE_MAIL = By.ID, 'clrcap.CCClient:id/btn_delete'
    YES_ALERT_BTN = By.ID, 'clrcap.CCClient:id/btn_alert_yes'
    NO_MESSAGES = By.ID, 'clrcap.CCClient:id/audioRecordsEmpty'
    TOOL_BAR_TITLE = By.ID, 'clrcap.CCClient:id/tv_toolbar_title'
    VOICEMAIL_MESSAGE = By.XPATH, '(//android.view.ViewGroup[@resource-id="clrcap.CCClient:id/rootAudioRecordItem"])[1]'
    RE_CAPTION = By.ID, 'clrcap.CCClient:id/button'
    # NEW_AUDIO_RECORD_ITEM=By.XPATH,'(//android.widget.ImageView[@resource-id="clrcap.CCClient:id/play_audio_record"])[1]'
