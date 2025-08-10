import time
from datetime import datetime
from zoneinfo import ZoneInfo
import os


while True:
    CURRENT = datetime.now(ZoneInfo("America/Denver"))
    print(CURRENT)
    time.sleep(1)






