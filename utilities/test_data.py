

base_url = 'https://the-internet.herokuapp.com/'

credentials = {
    "valid_username": "user",
    "valid_password": "admin",
    "invalid_username": "standard_user",
    "invalid_password": "secret_sauces"
}

class menu:
    basic_auth_menu = "a[href='/basic_auth']"
    challenging_dom_menu = "a[href='/challenging_dom']"
    context_menu = "a[href='/context_menu']"
    drag_and_drop_menu = "a[href='/drag_and_drop']"
    dynamic_controls_menu = "a[href='/dynamic_controls']"
    dynamic_loading_menu = "a[href='/dynamic_loading']"
    entry_ad_menu = "a[href='/entry_ad']"
    file_download_menu = "a[href='/download']"
    file_upload_menu = "a[href='/upload']"
    floating_menu_menu = "a[href='/floating_menu']"
    form_authentication_menu = "a[href='/login']"
    frames_menu = "a[href='/frames']"
    horizontal_slider_menu = "a[href='/horizontal_slider']"
    hovers_menu = "a[href='/hovers']"
    jquery_ui_menu_menu = "a[href='/jqueryui/menu']"

    java_script_alerts_menu = "a[href='/javascript_alerts']"
    key_presses_menu = "a[href='/key_presses']"
    multiple_windows_menu = "a[href='/windows']"
    status_codes_menu = "a[href='/status_codes']"


class challenging_dom:
    button_1 = "div.large-2.columns a.button"
    button_2 = "div.large-2.columns a.button.alert"
    button_3 = "div.large-2.columns a.button.success"
    canvas = "#canvas"
class context:
    hot_spot = "#hot-spot"

class drag_and_drop:
    source = "#column-a"
    target = "#column-b"

class dynamic_controls:
    button_one= "button[onclick='swapCheckbox()']"
    button_two= "button[onclick='swapInput()']"
    message = "#message"
    check_box = "#checkbox"
    input_field= "input[type='text']"
class dynamic_loading:
    dynamic_loading_1 = "a[href='/dynamic_loading/1']"
    dynamic_loading_2 = "a[href='/dynamic_loading/2']"
    start_btn = "div[id='start'] button"
    finish = "#finish"
    hello_world = "div[id='finish'] h4"
class entry_ad:
    modal = "#modal"
    close_btn = "div[class='modal-footer'] p"
    click_here = "#restart-ad"

class file_download:
    test_upload_txt= "a[href='download/test-upload.txt']"

class file_upload:
    choose_file = "#file-upload"
    uplaod_btn= "#file-submit"
    drag_drop_btn = "#drag-drop-upload"

class floating_menu:
    home = "a[href='#home']"
    news = "a[href='#news']"
    contact = "a[href='#contact']"
    about = "a[href='#about']"

class form_authentication:
    credentials = {
        "valid_username": "tomsmith",
        "valid_password": "SuperSecretPassword!",
        "invalid_username": "tomsmith!",
        "invalid_password": "SuperSecretPassword"
    }
    username = "#username"
    password = "#password"
    login_btn = ".fa.fa-2x.fa-sign-in"
    flash_message = "#flash"
    welcome_secure_area = ".subheader"

class frames:
    nested_frames = "a[href='/nested_frames']"
    left_frame = "//frame[@name='frame-left']"
    right_frame = "//frame[@name='frame-right']"
    middle_frame = "//frame[@name='frame-middle']"
    bottom_frame = "//frame[@name='frame-bottom']"
    body = "body"

class horizontal_slider:
    slider = "//input[@type='range']"
    range = "#range"
class hovers:
    image_1 = ".figure >> nth=0"
    image_2 = ".figure >> nth=1"
    image_3 = ".figure >> nth=2"

class jquery_ui_menu:
    enabled = "//a[text()='Enabled']"
    back_to_jquery = "//a[text()='Back to JQuery UI']"

class JavaScriptAlerts:
    js_alert = "button[onclick='jsAlert()']"
    js_confirm = "button[onclick='jsConfirm()']"
    js_prompt = "button[onclick='jsPrompt()']"
    result = "#result"


class KeyPresses:
    input_field = "#target"
    result = "#result"


class MultipleWindows:
    click_here = "a[href='/windows/new']"

class StatusCodes:
    status_200 = "a[href='status_codes/200']"
    status_301 = "a[href='status_codes/301']"
    status_404 = "a[href='status_codes/404']"
    status_500 = "a[href='status_codes/500']"
    home = "a[href='/status_codes']"




