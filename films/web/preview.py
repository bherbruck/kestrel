from pathlib import Path
from playwright.sync_api import sync_playwright
import sys
site=Path('site/index.html').resolve().as_uri()
def browser(pw):
 return pw.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True,args=['--allow-file-access-from-files'])
