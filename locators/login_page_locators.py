login_page = {
    "username_input": {"method": "locator", "value": "#username"},
    "password_input": {"method": "locator", "value": "#password"},
    "login_button": {
        "method": "get_by_role",
        "role": "button",
        "name": "Войти"
    },
    "registration_button": {
        "method": "get_by_role",
        "role": "button",
        "name": "Зарегистрироваться"
    },
    "welcome_message": {"method": "locator", "value": ".woocommerce-MyAccount-content"},
    "error_message": {"method": "locator", "value": ".woocommerce-error"}
}