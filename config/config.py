# Stores all the settings in one place. No logic, just the values. If the URL changes tomorrow, then we have to make the change in this file only.
# We have to think about these questions while writing the config file.
# What is the base URL of SauceDemo?
# What are the usernames and password for each user type? (Hint: from our earlier Requirements Analysis, we listed all 6 user types and their usernames. The password is the same for all.)
# What timeouts should you set? (Think: how long should the browser wait before giving up? 10 seconds is a safe default.)
# What browser should you default to? Should you support headless mode? (Headless = browser runs without a visible window, useful for CI/CD later)
# What are the folder paths for screenshots and reports?

# Structure of the config file:
# Use a class called Config
# Inside, define class-level variables (no self, no __init__ needed)
# Group them with comments:
#   - URLs
#   - User credentials
#   - Timeouts
#   - Browser settings
#   - File paths

class config:
    # What is the base URL of SauceDemo?
    # Application URL
    BASE_URL = "https://www.saucedemo.com/"

    # What are the usernames and password for each user type?
    # Test Users credentials
    STANDARD_USER = "standard_user"
    LOCKED_OUT_USER = "locked_out_user"
    PROBLEM_USER = "problem_user"
    PERFORMANCE_GLITCH_USER = "performance_glitch_user"
    ERROR_USER = "error_user"
    VISUAL_USER = "visual_user"
    PASSWORD = "secret_sauce"

    # What timeouts should you set?
    # Timeouts
    IMPLICIT_WAIT = 15
    EXPLICIT_WAIT = 20
    PAGE_LOAD_TIMEOUT = 30

    # What browser should you default to?
    # Browser Settings
    BROWSER = "chrome"
    HEADLESS = False  # Headless = browser runs without a visible window, useful for CI/CD later

    # What are the folder paths for screenshots and reports?
    # Paths
    SCREENSHOT_PATH = "screenshots/"
    REPORT_PATH = "reports/"
