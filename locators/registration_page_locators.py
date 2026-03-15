registration_page = {
    "reg_username_input": {"method": "locator", "value": "#reg_username"},
    "reg_email_input": {"method": "locator", "value": "#reg_email"},
    "reg_password_input": {"method": "locator", "value": "#reg_password"},
    "success_registration_message": {"method": "locator", "value": ".welcome-user"},
    "error_registration_message": {"method": "locator", "value": ".woocommerce-error"},
    "registration_button": {
        "method": "get_by_role",
        "role": "button",
        "name": "Зарегистрироваться"
    }
}