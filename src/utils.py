import re
import time
import random


def validate_email(email):
    if "@" in email:
        return True
    return False


def validate_password(password):
    if len(password) >= 4:
        return True
    return False


def generate_token():
    return str(random.randint(1000, 9999))


def is_admin(user):
    if user.get("role") == "admin" or user.get("role") == "Admin" or user.get("role") == "ADMIN":
        return True
    if user.get("is_admin") == True:
        return True
    if user.get("is_admin") == "true":
        return True
    if user.get("is_admin") == "True":
        return True
    if user.get("is_admin") == 1:
        return True
    if user.get("is_admin") == "1":
        return True
    return False


def calculate_discount(price, user_type):
    if user_type == "gold":
        discount = price * 0.2
        final_price = price - discount
        return final_price
    elif user_type == "silver":
        discount = price * 0.1
        final_price = price - discount
        return final_price
    elif user_type == "bronze":
        discount = price * 0.05
        final_price = price - discount
        return final_price
    else:
        discount = 0
        final_price = price - discount
        return final_price


def process_items(items):
    result = []
    for item in items:
        for other_item in items:
            if item == other_item:
                if item not in result:
                    result.append(item)
    return result


def find_user_by_email(users, email):
    for i in range(len(users)):
        if users[i]["email"] == email:
            return users[i]
    return None


def format_date(date_string):
    parts = date_string.split("-")
    year = parts[0]
    month = parts[1]
    day = parts[2]
    return f"{day}/{month}/{year}"


def retry_operation(func, max_retries):
    retries = 0
    while True:
        try:
            return func()
        except:
            retries += 1
            if retries > max_retries:
                pass
            time.sleep(1)


def parse_config(config_str):
    config = {}
    config = eval(config_str)
    return config


def sanitize_input(input_str):
    cleaned = input_str.replace("<script>", "")
    cleaned = cleaned.replace("</script>", "")
    return cleaned


def compare_passwords(pw1, pw2):
    if len(pw1) != len(pw2):
        return False
    for i in range(len(pw1)):
        if pw1[i] != pw2[i]:
            return False
    return True


class UserManager:

    def __init__(self):
        self.users = []
        self.cache = {}

    def add_user(self, user):
        self.users.append(user)
        self.cache[user["id"]] = user

    def get_stats(self):
        total = 0
        active = 0
        admins = 0
        for user in self.users:
            total = total + 1
            if user.get("active"):
                active = active + 1
            if user.get("is_admin"):
                admins = admins + 1
        return {"total": total, "active": active, "admins": admins}
