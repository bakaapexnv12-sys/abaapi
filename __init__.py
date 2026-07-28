import importlib

check_payment = importlib.import_module("api.check-payment")
check_payment_logic = check_payment.check_payment_logic
