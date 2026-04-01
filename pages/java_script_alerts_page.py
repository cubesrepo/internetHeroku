

from utilities import test_data
class JavaScriptAlertsPage:
    def __init__(self, page):
        self.page = page
        self.alert_message = ""
    def click_javascript_alerts_menu(self):
        self.page.click(test_data.menu.java_script_alerts_menu)

    def click_js_alert(self):
        self.page.click(test_data.JavaScriptAlerts.js_alert)

    def click_js_confirm(self):
        self.page.click(test_data.JavaScriptAlerts.js_confirm)

    def click_js_prompt(self):
        self.page.click(test_data.JavaScriptAlerts.js_prompt)

    def handle_dialog(self, dialog):
        self.alert_message = dialog.message
        dialog.accept()

    def handle_dialog_dismiss(self, dialog):
        self.alert_message = dialog.message
        dialog.dismiss()

    def handle_dialog_input(self, message, dialog_type="accept"):
        def handler(dialog):
            self.alert_message = dialog.message
            if dialog_type == "accept":
                dialog.accept(message)
            else:
                dialog.dismiss()
        return handler

    def get_result(self):
        return self.page.inner_text(test_data.JavaScriptAlerts.result)





