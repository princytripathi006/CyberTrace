def analyze_login(user_name:str,failed_login_attempts:int) -> bool:
    """analysis of the failed login attempts"""
    if(failed_login_attempts>5):
        return True
    else:
        return False