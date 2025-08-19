
import os
from datetime import datetime

import re

def clean_filename(text):
	# Solo permite letras, números, guiones y guiones bajos
	return re.sub(r'[^A-Za-z0-9_-]', '_', text)

def take_screenshot(driver, step_name, browser_name):
	timestamp = datetime.now().strftime('%Y%m%d_%H%M%S_%f')
	safe_step = clean_filename(step_name)
	safe_browser = clean_filename(browser_name)
	filename = f"{timestamp}_{safe_browser}_{safe_step}.png"
	screenshots_dir = os.path.join(os.getcwd(), 'screenshots')
	os.makedirs(screenshots_dir, exist_ok=True)
	filepath = os.path.join(screenshots_dir, filename)
	driver.save_screenshot(filepath)
	return filepath
