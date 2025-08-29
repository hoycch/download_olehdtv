import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
import json
import re
import time

# Set up undetected-chromedriver
options = uc.ChromeOptions()
options.add_argument('--headless')  # Run in headless mode
driver = uc.Chrome(options=options, use_subprocess=True)

try:
    # List to store ffmpeg commands
    ffmpeg_commands = []

    # Loop through nid values from 3 to 9
    for nid in range(3, 10):
        # Construct URL
        url = f"https://www.olehdtv.com/index.php/vod/play/id/30008/sid/1/nid/{nid}.html"
        print(f"Processing URL: {url}")

        # Navigate to the webpage
        driver.get(url)

        # Wait for JavaScript to load
        time.sleep(3)

        # Find all script tags
        script_tags = driver.find_elements(By.TAG_NAME, 'script')

        # Search for the script tag containing player_aaaa
        found = False
        for script in script_tags:
            script_text = script.get_attribute('text')
            if script_text and 'var player_aaaa=' in script_text:
                # Extract JSON string using regex
                match = re.search(r'var player_aaaa=({.*?})', script_text, re.DOTALL)
                if match:
                    json_str = match.group(1)
                    try:
                        player_data = json.loads(json_str)
                        url_value = player_data.get('url')
                        if url_value:
                            # Generate ffmpeg command
                            ffmpeg_command = f'ffmpeg -i "{url_value}" -c copy 鱿鱼游戏{nid}.mp4'
                            ffmpeg_commands.append(ffmpeg_command)
                            print(f"Generated: {ffmpeg_command}")
                            found = True
                        else:
                            print(f"No url found in player_aaaa for nid={nid}")
                    except json.JSONDecodeError:
                        print(f"Failed to parse JSON for nid={nid}")
                    break
        if not found:
            print(f"Script tag with player_aaaa not found for nid={nid}")

    # Output all ffmpeg commands
    print("\nAll FFmpeg Commands:")
    for cmd in ffmpeg_commands:
        print(cmd)

finally:
    # Close the browser
    driver.quit()