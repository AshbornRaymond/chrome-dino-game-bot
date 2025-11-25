from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

try:
    print("Loading game...")
    driver.get('https://chromedino.com/')
    time.sleep(2)
    
    body = driver.find_element(By.TAG_NAME, "body")
    body.send_keys(Keys.SPACE)
    time.sleep(1)
    
    print("Playing 10 games...\n")
    games = 0
    
    while games < 10:
        if driver.execute_script("return Runner.instance_.crashed"):
            games += 1
            print(f"Game {games} complete")
            if games >= 10:
                break
            body.send_keys(Keys.SPACE)
            time.sleep(1)
            continue
        
        obstacles = driver.execute_script("return Runner.instance_.horizon.obstacles")
        speed = driver.execute_script("return Runner.instance_.currentSpeed")
        
        if obstacles and not driver.execute_script("return Runner.instance_.tRex.jumping"):
            obs = obstacles[0]
            distance = obs['xPos'] - driver.execute_script("return Runner.instance_.tRex.xPos")
            
            if speed <= 6:
                jump_dist = 170
            elif speed <= 8:
                jump_dist = 190
            elif speed <= 10:
                jump_dist = 215
            elif speed <= 12:
                jump_dist = 250
            else:
                jump_dist = 290
            
            if distance <= jump_dist and distance > 0 and obs['yPos'] != 50:
                body.send_keys(Keys.SPACE)
        
        time.sleep(0.002)
        
except KeyboardInterrupt:
    print("\nStopped")
finally:
    driver.quit()
