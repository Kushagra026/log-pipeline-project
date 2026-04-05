import logging
import random
import time

log_file = "app.log"

# Reset logging
for handler in logging.root.handlers[:]:
    logging.root.removeHandler(handler)

logging.basicConfig(
    filename=log_file,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

actions = ["login", "logout", "purchase", "error", "view"]

print("🔴 Generating logs...")

while True:
    action = random.choice(actions)

    if action == "error":
        logging.error("System error occurred")
    else:
        logging.info(f"User performed {action}")

    time.sleep(1)