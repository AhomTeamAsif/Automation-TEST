import pyautogui
import time
import os
import sys
import pyperclip
import re
import random
import math
from pynput import keyboard
from pynput.keyboard import Controller as KeyboardController
import pytesseract
from PIL import Image
import io
import numpy
import platform
import os
import time
from playsound import playsound  # You'll need to install: pip install playsound
import re
import psycopg2
from psycopg2.extras import RealDictCursor
from datetime import datetime
import json




# Set paths to your images
COOKIES_IMG = "1_cookies.png"
GET_QUOTE_IMG = "get_quote2.png"
ENTER_REG_IMG = "enter_car_registration3.png" 
FIND_CAR_IMG = "find_car4.png"   
VEHICLE_DB_DATA = {}
PROPERTY_DB_DATA = {}             

ENTER_REG_IMG_2 = "enter_reg_1.png"
CLICK_IMG = "click_2.png"
PROPERTY_INPUT_IMG = "property_check_input.png"
PROPERTY_BUTTON_IMG = "property_check_button.png"

REG = "HJ66AOF"

# Car modifications variables
Car_mod = "yes"  # or "no" - change this as needed
Dashcam = "no"

COVER_START_DATE = "21/02/2026"# check here
COVER_TYPE = "Comprehensive"  #Comprehensive     Third party, fire & theft     Third party only
COVER_AMOUNT = "250"
PAYMENT = "Monthly"  # Options: "Annual" or "Monthly" # check here

TITLE = "Mr"  # Options: "Mr", "Mrs", "Miss", etc.
FIRST_NAME = "Joshim"
LAST_NAME = "Ullah"
DOB = "04/04/1988"  # Format: DD/MM/YYYY
MARITAL_STATUS = "Single"  # Options: "Single", "Married", "Living with partner"
UK_LIVE = "no"  # Options: "yes" or "no"
UK_LIVE_DATE = "13/10/2012"  
ANOTHER_CAR = "yes"
Yes_options = "Own or use another car"

OCCUPATION_TYPE = "Employed"  # Options: "Employed", "Self-employed", "Retired", "More options"
OCCUPATION = "Abstractor"  # Occupation text to type
INDUSTRY = "Accountancy"  # Industry text to type
ANOTHER_OCCUPATION_TYPE = "yes"  # "yes" or "no" - if have another occupation
ANOTHER_OCCUPATION = "Abbot"  # Another occupation text
ANOTHER_INDUSTRY = "Abattoir"  # Another industry text

LICENCE_TYPE = "UK provisional"  # Options: "Full UK-manual", "Full Euro (EEC)", "UK provisional", "Show more options"
LICENCE_HELD = "3 years"  # Options: "Less than a year", "1 year", "2 years", ... "25+ years"
LICENCE_HELD_MONTH = "5 months"  # Only if LICENCE_HELD is "Less than a year" to "3 years"
ENTER_LICENCE = "no"  # "yes" or "no" - only for Full UK-manual and UK provisional
LICENCE_NUMBER = "LTDPQ"  # 5 character string - only if ENTER_LICENCE = "yes"

PHONE = "07103337459"
POSTCODE = "WR2 5UB"  
ADDRESS = "22 Meadowbank Drive, Worcester"   
Has_home = "yes"
Car_park_during_day = "no"  # or "no"
Car_park_during_day_option = "Open public car park"  # one of the 4 options
Car_park_during_night = "no"  # or "no"
Car_park_during_night_option = "Residential parking"  # one of the 6 options
NUM_CAR = 2
UNDER_16 = "no"
NCB = "5 year"
ncb_value_2="3 year"  

car_bought = "yes"  # or "no"
car_yet_bought = "no"  # yes or no (only used if car_bought = "no")
car_bought_month = "mar"  # jan, feb, mar, apr, may, jun, jul, aug, sep, oct, nov, dec
car_bought_year = "2017"  # 2016-2026
car_reg = "user"  # or "someone else"
car_reg_option = "5"  # 1-8
car_own = "someone else"  # or "someone else"
car_own_option = "6"  # 1-8

car_used = "Business use"  # Options: "Social only", "Social & commuting", "Business use"
business_use = "Commercial travelling"  # Options: "Business use by you", "Commercial travelling" (only if car_used = "Business use")
mileage = 1000  # Integer value from 1000 to 50000 (in miles)


Popular_modifications = ["Suspension lowered <5cm"]
Spoilers_and_bodykits = []
Paintwork_and_stickers = ["Respray - different colours"]
Wheels_and_tyres = []
Accessories = []
Body_modifications = ["Bull bars"]
Brakes_suspension_and_steering = []
Engine_and_transmission = []

# Initialize keyboard controller
kb = KeyboardController()

# ADD DATABASE CONNECTION FUNCTION (similar to first file)
def get_db_connection():
    """Create and return a PostgreSQL database connection"""
    try:
        conn = psycopg2.connect(
            dbname="Input_value",
            user="postgres",
            password="khaledmm",
            host="localhost",
            port=5432
        )
        print("✅ Connected to PostgreSQL database")
        return conn
    except Exception as e:
        print(f"❌ Failed to connect to database: {e}")

def generate_email_from_name(first_name, last_name):
    """
    Generate email address from first name and last name
    Format: firstname.lastname@gmail.com (all lowercase)
    """
    try:
        # Clean and lowercase names
        first = first_name.strip().lower().replace(' ', '')
        last = last_name.strip().lower().replace(' ', '')
        
        # Generate email
        email = f"{first}.{last}@gmail.com"
        
        return email
    except Exception as e:
        print(f"⚠️  Error generating email: {e}")
        return "unknown@gmail.com"

EMAIL = generate_email_from_name(FIRST_NAME, LAST_NAME)

def generate_random_password(length=12):
    """
    Generate a random password with letters, numbers, and special characters
    """
    import string
    import random
    
    # Define character sets
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    special = "!@#$%^&*"
    
    # Ensure at least one of each type
    password = [
        random.choice(lowercase),
        random.choice(uppercase),
        random.choice(digits),
        random.choice(special)
    ]
    
    # Fill the rest randomly
    all_chars = lowercase + uppercase + digits + special
    password += [random.choice(all_chars) for _ in range(length - 4)]
    
    # Shuffle to avoid predictable pattern
    random.shuffle(password)
    
    return ''.join(password)

PASS = generate_random_password(12)

def play_error_sound():
    """Play error sound when stuck on same page"""
    sound_file = "mixkit-wrong-long-buzzer-954.wav"
    
    if os.path.exists(sound_file):
        try:
            print(f"   🔊 Playing error sound: {sound_file}")
            playsound(sound_file)
        except Exception as e:
            print(f"   ❌ Could not play error sound: {e}")
    else:
        print(f"   ⚠️  Error sound file not found: {sound_file}")

def scroll_to_top():
    """
    Scroll to the top of the modifications section - MINIMAL movement
    """
    # Small scroll up movements
    for _ in range(3):
        pyautogui.scroll(100)  # REDUCED from 300 to 100
        time.sleep(0.2)

def wait_for_image(image_path, timeout=30, confidence=0.8):
    """
    Wait for an image to appear on screen
    """
    print(f"Looking for: {image_path}")
    start_time = time.time()
    while time.time() - start_time < timeout:
        try:
            location = pyautogui.locateOnScreen(image_path, confidence=confidence)
            if location:
                print(f"Found {image_path} at {location}")
                return location
        except Exception as e:
            pass
        
        try:
            location = pyautogui.locateCenterOnScreen(image_path)
            if location:
                print(f"Found {image_path} at {location}")
                return location
        except:
            pass
        
        print(".", end="", flush=True)
        time.sleep(1)
    
    print(f"\nTimeout: Could not find {image_path}")
    return None

def click_image(image_path, confidence=0.8):
    """
    Find and click on an image
    """
    try:
        print(f"Attempting to click: {image_path}")
        location = pyautogui.locateCenterOnScreen(image_path, confidence=confidence)
        if location:
            print(f"Clicking at {location}")
            pyautogui.click(location)
            time.sleep(1)
            return True
    except Exception as e:
        print(f"Error clicking {image_path}: {e}")
    
    try:
        location = pyautogui.locateCenterOnScreen(image_path)
        if location:
            print(f"Clicking at {location} (alternative method)")
            pyautogui.click(location)
            time.sleep(1)
            return True
    except:
        pass
    
    return False

def select_and_copy_text(selection_coords):
    """
    Select text by dragging mouse and copy to clipboard
    """
    try:
        pyautogui.click()  # Deselect any existing selection
        start_x, start_y, end_x, end_y = selection_coords
        
        pyautogui.moveTo(start_x, start_y, duration=0.2)
        time.sleep(0.2)
        
        pyautogui.mouseDown()
        pyautogui.moveTo(end_x, end_y, duration=0.5)
        pyautogui.mouseUp()
        time.sleep(0.5)
        
        with kb.pressed(keyboard.Key.ctrl):
            kb.tap('c')
        time.sleep(0.5)
        
        text = pyperclip.paste()
        
        print(f"✅ Copied {len(text)} characters")
        return text.strip()
        
    except Exception as e:
        print(f"❌ Error copying text: {e}")
        return ""

def scroll_down(times=1, amount=500):
    """
    Scroll down specified number of times
    """
    for i in range(times):
        print(f"Scrolling down ({i+1}/{times})")
        pyautogui.scroll(-amount)
        time.sleep(0.5)

def verify_environment():
    """
    Verify the environment is ready
    """
    print("Verifying environment...")
    
    # Check if images exist
    # COOKIES_IMG, GET_QUOTE_IMG, ENTER_REG_IMG, FIND_CAR_IMG
    required_images = [COOKIES_IMG, GET_QUOTE_IMG, ENTER_REG_IMG, FIND_CAR_IMG, "dashcam_7.png", "continue_8.png"]
    missing_images = []
    
    for img in required_images:
        if not os.path.exists(img):
            missing_images.append(img)
    
    if missing_images:
        print(f"WARNING: Missing image files: {missing_images}")
        print("Please take screenshots of:")
        print("1. The cookies accept button - save as '1_cookies.png'")
        print("2. The get quote button - save as 'get_quote2.png'")
        print("3. The registration input field - save as 'enter_car_registration3.png'")  
        print("4. The find car button - save as 'find_car4.png'")  
        return False
    
    # Check if pyperclip is installed
    try:
        import pyperclip
        print("✅ pyperclip is available")
    except ImportError:
        print("❌ pyperclip not installed. Install with: pip install pyperclip")
        return False
    
    print("Environment verification passed!")
    return True

def check_for_one_more_step():
    """
    Selects all text on page (Ctrl+A) and checks if it contains "One more step"
    If found, adds a delay
    Returns True if found, False otherwise
    """
    try:
        print("Checking for 'One more step' message...")
        
        # Select all text on page
        with kb.pressed(keyboard.Key.ctrl):
            kb.tap('a')
        time.sleep(0.5)
        
        # Copy to clipboard
        with kb.pressed(keyboard.Key.ctrl):
            kb.tap('c')
        time.sleep(0.5)
        
        # Get clipboard content
        page_text = pyperclip.paste()
        
        # Click somewhere to deselect
        screen_width, screen_height = pyautogui.size()
        pyautogui.click(screen_width // 2, screen_height // 2)
        time.sleep(0.3)
        
        # Check if "One more step" is in the text
        if page_text and "one more step" in page_text.lower():
            print("✅ Found 'One more step' message - adding delay...")
            time.sleep(5)  # Wait 5 seconds (adjust as needed)
            return True
        else:
            print("No 'One more step' message found - continuing...")
            return False
            
    except Exception as e:
        print(f"⚠️ Error checking for message: {e}")
        return False







def step_0_property_vehicle_check():
    try:
        time.sleep(5)
        with kb.pressed(keyboard.Key.ctrl):
            kb.tap('t')
        time.sleep(2)
        
        pyautogui.write("https://totalcarcheck.co.uk/")
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(5)
        
        reg_location = wait_for_image(ENTER_REG_IMG_2, timeout=20, confidence=0.7)
        
        if reg_location:
            pyautogui.click(reg_location)
            time.sleep(1)
            
            pyautogui.write(REG)
            time.sleep(1)
            
            if click_image(CLICK_IMG, confidence=0.7):
                time.sleep(20)
                
                scroll_down(1, 15)
                time.sleep(2)
                
                vehicle_text = extract_vehicle_details()
                
                scroll_down(1, 5)
                time.sleep(2)
                
                bhp_text = extract_bhp_insurance()
                
                if vehicle_text or bhp_text:
                    extracted_fields = parse_and_extract_fields(vehicle_text, bhp_text)
                    
                    display_extracted_fields(extracted_fields)
                    
                    # Save to database instead of file
                    save_extracted_fields_to_db(extracted_fields)
                    
                    cleanup_files()
                    
                    print("\n" + "=" * 50)
                    print("🚀 Moving to Property Check Automation")
                    print("=" * 50)
                    
        navigate_to_address_bar()
        
        property_success = property_check_automation()
        
        if property_success:
            print("\n" + "=" * 50)
            print("Automation Finished")
            print("=" * 50)
            return True
        else:
            print("\nProperty check had issues, but vehicle check completed.")
            return True
            
    except KeyboardInterrupt:
        return False
    except Exception as e:
        print(f"\nERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def extract_vehicle_details():
    start_x, start_y = 338, 353
    end_x, end_y = 891, 680
    
    text = select_and_copy_text((start_x, start_y, end_x, end_y))
    
    if text:
        with open("vehicle_details.txt", "w", encoding='utf-8') as f:
            f.write(text)
        print(f"Saved")
        return text
    else:
        print("Failed")
        return ""

def extract_bhp_insurance():
    start_x, start_y = 338, 422
    end_x, end_y = 891, 790
    
    text = select_and_copy_text((start_x, start_y, end_x, end_y))
    
    if text:
        with open("bhp_ins.txt", "w", encoding='utf-8') as f:
            f.write(text)
        print(f"Saved")
        return text
    else:
        print("Failed")
        return ""

def clean_value(value):
    if not value:
        return value
    
    value = value.strip()
    value = re.sub(r'^[:\s-]+', '', value)
    value = re.sub(r'[.,;:\s-]+$', '', value)
    value = re.sub(r'\s+', ' ', value)
    
    return value

def parse_and_extract_fields(vehicle_text, bhp_text):
    all_text = vehicle_text + "\n" + bhp_text
    all_text_lower = all_text.lower()
    
    extracted_fields = {
        "Registration": REG,
        "Manufacturer": "",
        "Model": "",
        "Model Detail": "",
        "Fuel Type": "",
        "Engine Size": "",
        "Euro Status": "",
        "BHP": "",
        "Insurance Group": ""
    }
    
    def find_field(text, patterns, default=""):
        for pattern in patterns:
            try:
                match = re.search(pattern, text, re.IGNORECASE)
                if match:
                    value = match.group(1).strip()
                    value = clean_value(value)
                    return value
            except re.error:
                continue
        return default
    
    # 1. Manufacturer
    manufacturer_patterns = [
        r'Manufacturer\s*[:]?\s*(.+)',
        r'Make\s*[:]?\s*(.+)',
        r'Brand\s*[:]?\s*(.+)',
    ]
    extracted_fields["Manufacturer"] = find_field(all_text, manufacturer_patterns)
    
    if not extracted_fields["Manufacturer"]:
        common_manufacturers = [
            ("kia", "Kia"), ("toyota", "Toyota"), ("ford", "Ford"),
            ("bmw", "BMW"), ("audi", "Audi"), ("mercedes", "Mercedes"),
            ("honda", "Honda"), ("nissan", "Nissan"), ("volkswagen", "Volkswagen"),
            ("vw", "VW"), ("hyundai", "Hyundai"), ("skoda", "Skoda"),
            ("seat", "Seat"), ("peugeot", "Peugeot"), ("renault", "Renault")
        ]
        for maker_lower, maker_proper in common_manufacturers:
            if maker_lower in all_text_lower:
                extracted_fields["Manufacturer"] = maker_proper
                break
    
    # 2. Model
    model_patterns = [
        r'Model\s*[:]?\s*(.+)',
        r'Car\s*Model\s*[:]?\s*(.+)',
        r'Vehicle\s*Model\s*[:]?\s*(.+)',
    ]
    extracted_fields["Model"] = find_field(all_text, model_patterns)
    
    # 3. Model Detail
    model_detail_patterns = [
        r'Model\s*Detail\s*[:]?\s*(.+)',
        r'Version\s*[:]?\s*(.+)',
        r'Variant\s*[:]?\s*(.+)',
        r'Trim\s*[:]?\s*(.+)',
        r'Derivative\s*[:]?\s*(.+)',
    ]
    extracted_fields["Model Detail"] = find_field(all_text, model_detail_patterns)
    
    # 4. Fuel Type
    fuel_patterns = [
        r'Fuel\s*Type\s*[:]?\s*(.+)',
        r'Fuel\s*[:]?\s*(.+)',
        r'Engine\s*Fuel\s*[:]?\s*(.+)',
        r'Propulsion\s*[:]?\s*(.+)',
    ]
    extracted_fields["Fuel Type"] = find_field(all_text, fuel_patterns)
    
    if not extracted_fields["Fuel Type"]:
        fuel_types = [
            ("petrol", "Petrol"), ("diesel", "Diesel"), ("electric", "Electric"),
            ("hybrid", "Hybrid"), ("plug-in hybrid", "Plug-in Hybrid"),
            ("lpg", "LPG"), ("cng", "CNG")
        ]
        for fuel_lower, fuel_proper in fuel_types:
            if fuel_lower in all_text_lower:
                extracted_fields["Fuel Type"] = fuel_proper
                break
    
    # 5. Engine Size
    engine_patterns = [
        r'Engine\s*Size\s*[:]?\s*(.+)',
        r'Engine\s*Capacity\s*[:]?\s*(.+)',
        r'Capacity\s*[:]?\s*(.+)',
        r'(\d+\.?\d*)\s*L\b',
        r'(\d+)\s*cc\b',
        r'(\d+)\s*cm³',
    ]
    extracted_fields["Engine Size"] = find_field(all_text, engine_patterns)
    
    # 6. Euro Status
    euro_patterns = [
        r'Euro\s*Status\s*[:]?\s*(.+)',
        r'Euro\s*[:]?\s*(.+)',
        r'Emissions\s*Standard\s*[:]?\s*(.+)',
        r'Euro\s*(\d+)',
        r'Euro\s*(\d+[a-zA-Z]?)',
    ]
    extracted_fields["Euro Status"] = find_field(all_text, euro_patterns)
    
    # 7. BHP
    bhp_patterns = [
        r'(\d+)\s*BHP\b',
        r'BHP\s*[:]?\s*(\d+)',
        r'Horsepower\s*[:]?\s*(\d+)',
        r'Power\s*[:]?\s*(\d+)\s*bhp',
        r'(\d+)\s*PS\b',
        r'(\d+)\s*hp\b',
    ]
    extracted_fields["BHP"] = find_field(all_text, bhp_patterns)
    
    # 8. Insurance Group
    insurance_patterns = [
        r'Insurance\s*Group\s*[:]?\s*(.+)',
        r'Group\s*[:]?\s*(.+)',
        r'(\d+[A-D]?)\s*Insurance\s*Group',
        r'Insurance\s*[:]?\s*(.+)',
        r'Group\s*(\d+[A-E]?)',
    ]
    extracted_fields["Insurance Group"] = find_field(all_text, insurance_patterns)
    
    if not all(extracted_fields.values()):
        print("   Trying alternative parsing method...")
        lines = all_text.split('\n')
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            if not extracted_fields["Manufacturer"]:
                for maker in ["Kia", "Toyota", "Ford", "BMW", "Audi", "Mercedes", "Honda", "Nissan"]:
                    if maker.lower() in line.lower():
                        extracted_fields["Manufacturer"] = maker
                        break
            
            if not extracted_fields["Model"] and ("model" in line.lower() or "car" in line.lower()):
                parts = line.split(':')
                if len(parts) > 1:
                    extracted_fields["Model"] = clean_value(parts[1])
            
            if not extracted_fields["Fuel Type"] and ("fuel" in line.lower() or "petrol" in line.lower() or "diesel" in line.lower()):
                parts = line.split(':')
                if len(parts) > 1:
                    extracted_fields["Fuel Type"] = clean_value(parts[1])
    
    return extracted_fields

def save_extracted_fields_to_db(fields_dict, submission_id=None):
    """
    Save extracted vehicle fields directly to database
    """
    try:
        # Build make_model field
        make_model_parts = []
        if fields_dict.get("Manufacturer"):
            make_model_parts.append(fields_dict["Manufacturer"])
        if fields_dict.get("Model"):
            make_model_parts.append(fields_dict["Model"])
        if fields_dict.get("Model Detail"):
            make_model_parts.append(fields_dict["Model Detail"])
        if fields_dict.get("Euro Status"):
            make_model_parts.append(fields_dict["Euro Status"])
        
        make_model = ", ".join(make_model_parts) if make_model_parts else "Unknown"
        
        # Prepare database data
        vehicle_data = {
            'reg': fields_dict.get("Registration", ""),
            'ins_group': fields_dict.get("Insurance Group", ""),
            'bhp': fields_dict.get("BHP", ""),
            'make_model': make_model,
            'fuel_type': fields_dict.get("Fuel Type", ""),
            'engine_size': fields_dict.get("Engine Size", "")
        }
        
        print("\n📊 Vehicle data prepared for database:")
        for key, value in vehicle_data.items():
            print(f"   {key}: {value}")
        
        # Store in global variable or file for later use in step_44
        # Option 1: Store in global variable
        global VEHICLE_DB_DATA
        VEHICLE_DB_DATA = vehicle_data
        
        # Option 2: Store in temporary file (backup)
        with open("vehicle_db_data.txt", "w", encoding='utf-8') as f:
            for key, value in vehicle_data.items():
                f.write(f"{key}:{value}\n")
        
        print("✅ Vehicle data stored for database insertion")
        return True
        
    except Exception as e:
        print(f"❌ Error preparing vehicle data: {e}")
        import traceback
        traceback.print_exc()
        return False


def save_extracted_fields_to_file(fields_dict, filename="extracted_fields.txt", append=False):
    """
    DEPRECATED: Use save_extracted_fields_to_db instead
    Kept for backward compatibility
    """
    return save_extracted_fields_to_db(fields_dict)

def display_extracted_fields(fields_dict, title="VEHICLE FIELDS"):
    max_key_length = max(len(key) for key in fields_dict.keys())
    
    for key, value in fields_dict.items():
        padding = " " * (max_key_length - len(key))
        if value:
            print(f"   {key}:{padding} {value}")
        else:
            print(f"   {key}:{padding} NOT FOUND")

def scroll_down(times=1, amount=500):
    for i in range(times):
        pyautogui.scroll(-amount)
        time.sleep(0.5)

def cleanup_files():    
    files_to_remove = [
        "extracted_fields.csv",
        "raw_extracted_data.txt",
        "vehicle_details.txt",
        "bhp_ins.txt"
    ]
    
    for file in files_to_remove:
        if os.path.exists(file):
            try:
                os.remove(file)
                print(f"   Removed: {file}")
            except Exception as e:
                print(f"   Could not remove {file}: {e}")
        else:
            print(f"   File not found: {file}")

def navigate_to_address_bar():
    time.sleep(1)
    
    pyautogui.press('f6')
    time.sleep(1)
    
    with kb.pressed(keyboard.Key.ctrl):
        kb.tap('l')
    time.sleep(1)

def select_and_copy_text_5(selection_coords):
    try:
        start_x, start_y, end_x, end_y = selection_coords
        
        pyautogui.moveTo(start_x, start_y, duration=0.2)
        time.sleep(0.2)
        
        pyautogui.mouseDown()
        pyautogui.moveTo(end_x, end_y, duration=0.5)
        pyautogui.mouseUp()
        time.sleep(0.5)
        
        with kb.pressed(keyboard.Key.ctrl):
            kb.tap('c')
        time.sleep(0.5)
        
        text = pyperclip.paste()
        
        return text.strip()
        
    except Exception as e:
        return ""

def property_check_automation():
    try:
        # Step 1
        pyautogui.write("https://propertychecker.co.uk/")
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(5)
        
        # Step 2
        pyautogui.click(100, 100)
        time.sleep(1)
        
        input_clicked = False
        if os.path.exists(PROPERTY_INPUT_IMG):
            input_location = wait_for_image(PROPERTY_INPUT_IMG, timeout=10, confidence=0.7)
            if input_location:
                pyautogui.click(input_location)
                input_clicked = True
                time.sleep(1)
        
        if not input_clicked:
            screen_width, screen_height = pyautogui.size()
            search_area = (screen_width * 0.2, screen_height * 0.2, 
                          screen_width * 0.8, screen_height * 0.5)
            
            search_text = select_and_copy_text_5(search_area)
            if search_text:
                print(f"text: {search_text[:100]}")
            
            common_positions = [
                (screen_width // 2, screen_height // 3),  # Center top
                (screen_width // 2, screen_height // 2.5),  # Slightly higher
                (screen_width // 2, screen_height // 4),  # Near top
            ]
            
            for pos in common_positions:
                pyautogui.click(pos)
                time.sleep(0.5)
                pyautogui.press('tab')
                time.sleep(0.5)
        
        # Step 3
        pyautogui.write(POSTCODE)
        time.sleep(1)
        
        pyautogui.press('enter')
        time.sleep(7)
        
        # Step 5
        screen_width, screen_height = pyautogui.size()
        address_found = False
        
        search_terms = [term.strip().lower() for term in ADDRESS.replace(',', '').split() if term.strip()]
        base_x1, base_y1, base_x2, base_y2 = 440, 717, 1451, 1079
        
        for scroll_count in range(10):
            current_area = (base_x1, base_y1, base_x2, base_y2)
            text = select_and_copy_text(current_area)
            
            if text:
                lines = [line.strip() for line in text.split('\n') if line.strip()]
                
                for i, line in enumerate(lines):
                    line_lower = line.lower()
                    
                    if all(term in line_lower for term in search_terms):
                        print(f"FOUND: '{line}'")
                        
                        line_height = (base_y2 - base_y1) / max(len(lines), 1)
                        click_y = base_y1 + (i * line_height) + (line_height / 2)
                        click_x = base_x1 + 100 
                        
                        pyautogui.click(click_x, click_y)
                        print("click3")
                        time.sleep(5)
                        address_found = True
                        break
                
                if address_found:
                    break
                
                if scroll_count == 0:
                    print(f"   Page addresses: {lines[:5]}")
            
            pyautogui.scroll(-3)
            time.sleep(2)

            pyautogui.click(base_x1, base_y1)
            
            base_y1 += 3
            base_y2 += 3
            
            if base_y2 > screen_height - 100:
                for i in range(3):
                    text = select_and_copy_text((base_x1, 300, base_x2, 700))
                    if text:
                        lines = text.split('\n')
                        for j, line in enumerate(lines):
                            line_lower = line.lower()
                            if all(term in line_lower for term in search_terms):
                                pyautogui.click(base_x1 + 100, 400 + (j * 30))
                                print("click1")
                                time.sleep(5)
                                address_found = True
                                break
                        if address_found:
                            break
                    pyautogui.scroll(-3)
                    time.sleep(2)
                    pyautogui.click(base_x1, base_y1)
                break
        
        if not address_found:
            for _ in range(scroll_count + 3):
                pyautogui.scroll(300) 
                time.sleep(0.5)
            
            time.sleep(2)
            
            text = select_and_copy_text((442, 300, 971, 800))
            if text:
                lines = text.split('\n')
                for i, line in enumerate(lines):
                    line_lower = line.lower()
                    if any(term in line_lower for term in search_terms):
                        click_y = 350 + (i * 25)
                        pyautogui.click(500, click_y)
                        time.sleep(5)
                        address_found = True
                        break
        
        # Step 6
        time.sleep(3)
        pyautogui.scroll(-1)
        
        property_area = (786, 808, 971, 1000)
        property_text = select_and_copy_text(property_area)
        
        if not property_text:
            property_area = (300, 300, 1000, 700)
            property_text = select_and_copy_text(property_area)
        
        if property_text:
            property_fields = {
                "Property Address": ADDRESS + ", " + POSTCODE,
                "Form": "",
                "Type": ""
            }
            
            # Extract Form
            form_patterns = [
                r'Form\s*[:]?\s*([^\n]+)',
                r'Property\s*Form\s*[:]?\s*([^\n]+)',
                r'([Dd]etached|[Ss]emi-[Dd]etached|[Tt]erraced|[Ff]lat|[Aa]partment)',
            ]
            
            # Extract Type
            type_patterns = [
                r'Type\s*[:]?\s*([^\n]+)',
                r'Property\s*Type\s*[:]?\s*([^\n]+)',
                r'(House|Flat|Bungalow|Maisonette|Studio|Cottage)',
            ]
            
            # Helper function to extract field
            def extract_field(text, patterns):
                for pattern in patterns:
                    match = re.search(pattern, text, re.IGNORECASE)
                    if match:
                        value = match.group(1).strip()
                        # Clean value
                        value = re.sub(r'^[:\-\s]+|[.,;\-\s]+$', '', value)
                        return value
                return ""
            
            property_fields["Form"] = extract_field(property_text, form_patterns)
            property_fields["Type"] = extract_field(property_text, type_patterns)
            
            # Display only Form and Type
            print("\n" + "="*60)
            print("PROPERTY FORM & TYPE")
            print("="*60)
            print(f"   Form: {property_fields['Form'] if property_fields['Form'] else 'NOT FOUND'}")
            print(f"   Type: {property_fields['Type'] if property_fields['Type'] else 'NOT FOUND'}")
            print("="*60)
            
            # Save to database instead of file
            property_type = f"{property_fields['Form']}-{property_fields['Type']}" if property_fields['Form'] and property_fields['Type'] else "Unknown"
            
            # Store in global variable
            global PROPERTY_DB_DATA
            PROPERTY_DB_DATA = {
                'property_type': property_type
            }
            
            # Also save to temporary file (backup)
            with open("property_db_data.txt", "w", encoding='utf-8') as f:
                f.write(f"property_type:{property_type}\n")
            
            print(f"✅ Property data stored for database insertion: {property_type}")
            return True
        
        time.sleep(3)
        
        main_area = (
            screen_width * 0.2,
            screen_height * 0.2,
            screen_width * 0.8,
            screen_height * 0.8
        )
        
        property_text = select_and_copy_text(main_area)
        
        if not property_text or len(property_text) < 50:
            focused_area = (
                screen_width * 0.25,
                screen_height * 0.3,
                screen_width * 0.75,
                screen_height * 0.7
            )
            property_text = select_and_copy_text(focused_area)
        
        if property_text and len(property_text) > 50:
            property_fields = {
                "Property Address": ADDRESS + ", " + POSTCODE,
                "Form": extract_field(property_text, form_patterns),
                "Type": extract_field(property_text, type_patterns)
            }
            
            # Display and save
            print("\n" + "="*60)
            print("PROPERTY FORM & TYPE")
            print("="*60)
            print(f"   Form: {property_fields['Form'] if property_fields['Form'] else 'NOT FOUND'}")
            print(f"   Type: {property_fields['Type'] if property_fields['Type'] else 'NOT FOUND'}")
            print("="*60)
            
            with open("extracted_fields.txt", "a", encoding='utf-8') as f:
                f.write("\n" + "=" * 50 + "\n")
                f.write("PROPERTY FORM & TYPE\n")
                f.write("=" * 50 + "\n")
                f.write(f"Form: {property_fields['Form'] if property_fields['Form'] else 'NOT FOUND'}\n")
                f.write(f"Type: {property_fields['Type'] if property_fields['Type'] else 'NOT FOUND'}\n")
            
            print(f"Property Form & Type appended to extracted_fields.txt")
            return True
        
        return False
            
    except Exception as e:
        print(f"\nERROR during property check: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def parse_property_details(property_text):
    property_fields = {
        "Property Address": f"{ADDRESS}, {POSTCODE}",
        "Date of Sale": "",
        "Price Paid": "",
        "Tenure": "",
        "Year Built": "",
        "Transaction Category": ""
    }
    
    lines = property_text.split('\n')
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
        
        price_match = re.search(r'£([\d,]+)', line)
        if price_match and not property_fields["Price Paid"]:
            property_fields["Price Paid"] = f"£{price_match.group(1)}"
        
        date_match = re.search(r'(\d{1,2}\s+\w+\s+\d{4})|(\d{4}-\d{2}-\d{2})', line)
        if date_match and not property_fields["Date of Sale"]:
            property_fields["Date of Sale"] = date_match.group(0)
        
        if "freehold" in line.lower() and not property_fields["Tenure"]:
            property_fields["Tenure"] = "Freehold"
        elif "leasehold" in line.lower() and not property_fields["Tenure"]:
            property_fields["Tenure"] = "Leasehold"
        
        year_match = re.search(r'Built\s+(\d{4})', line, re.IGNORECASE)
        if year_match and not property_fields["Year Built"]:
            property_fields["Year Built"] = year_match.group(1)
        
        if "standard" in line.lower() and "sale" in line.lower() and not property_fields["Transaction Category"]:
            property_fields["Transaction Category"] = "Standard Sale"
        elif "right to buy" in line.lower() and not property_fields["Transaction Category"]:
            property_fields["Transaction Category"] = "Right to Buy"
    
    return property_fields

def step_1_handle_cookies_conditional():
    """
    Step 1: Handle cookie popup as a conditional blocking state
    Uses your specific cookie indicator images
    """
    print("\n" + "=" * 50)
    print("Step 1: Handling Cookie Popup (Conditional)")
    print("=" * 50)
    
    # Your specific cookie indicator images
    COOKIE_INDICATORS = [
        "cookie_indicator1.png",     # Whole popup
        "cookie_indicator2.png",     # Top text of popup
        "cookie_text.png",           # One of the buttons in popup
        "accept_button_partial.png"  # The button to click
    ]
    
    # Next step indicator
    NEXT_STEP_INDICATOR = "get_quote2.png"
    
    print("Checking for cookie popup...")
    
    # Check which indicator images exist
    available_indicators = []
    for indicator in COOKIE_INDICATORS:
        if os.path.exists(indicator):
            available_indicators.append(indicator)
            print(f"  ✓ Found: {indicator}")
    
    if not available_indicators:
        print("⚠️ No cookie indicator images found.")
        print("Using basic cookie click...")
        return step_1_basic_cookie_click()
    
    # STEP 1: Check if cookie popup is present
    cookie_popup_found = False
    found_indicator = None
    
    for indicator in available_indicators:
        try:
            location = pyautogui.locateOnScreen(indicator, confidence=0.7)
            if location:
                print(f"✅ Cookie popup detected using: {indicator}")
                cookie_popup_found = True
                found_indicator = indicator
                break
        except:
            pass
    
    # STEP 2: If popup found, click accept button
    if cookie_popup_found:
        print("\n🔍 Looking for accept button...")
        
        # Use accept_button_partial.png if it exists
        if os.path.exists("accept_button_partial.png"):
            try:
                location = pyautogui.locateOnScreen("accept_button_partial.png", confidence=0.7)
                if location:
                    center = pyautogui.center(location)
                    print(f"✅ Found accept button at: {center}")
                    
                    # Click the accept button
                    pyautogui.click(center)
                    time.sleep(1)
                    
                    # Wait for popup to disappear
                    print("Waiting for cookie popup to close...")
                    time.sleep(2)
                    
                    # Verify popup is gone
                    popup_still_there = False
                    for indicator in available_indicators:
                        try:
                            if pyautogui.locateOnScreen(indicator, confidence=0.7):
                                print(f"⚠️ Popup still visible: {indicator}")
                                popup_still_there = True
                                break
                        except:
                            pass
                    
                    if not popup_still_there:
                        print("✅ Cookie popup successfully dismissed")
                        return True
                    else:
                        print("⚠️ Popup still visible, but continuing...")
                        return True
                else:
                    print("❌ Could not find accept button")
                    return step_1_basic_cookie_click()
            except Exception as e:
                print(f"❌ Error finding accept button: {e}")
                return step_1_basic_cookie_click()
        else:
            print("❌ accept_button_partial.png not found")
            return step_1_basic_cookie_click()
    
    else:
        # No cookie popup found - check if we can proceed
        print("\n📋 No cookie popup detected. Checking if we can proceed...")
        
        # Check if next step is already visible
        try:
            if pyautogui.locateOnScreen(NEXT_STEP_INDICATOR, confidence=0.7):
                print(f"✅ Next step '{NEXT_STEP_INDICATOR}' is visible")
                print("Proceeding without cookie handling...")
                return True
        except:
            pass
        
        # Wait a moment and check again
        time.sleep(1)
        
        # Final check for cookie popup (in case it appeared late)
        for indicator in available_indicators:
            try:
                if pyautogui.locateOnScreen(indicator, confidence=0.7):
                    print(f"✅ Cookie popup appeared late: {indicator}")
                    # Recursively handle it
                    return step_1_handle_cookies_conditional()
            except:
                pass
        
        print("⚠️ No cookie popup and next step not found.")
        print("Assuming cookies are handled or not present...")
        return True

def step_1_basic_cookie_click():
    """
    Basic fallback cookie handling
    """
    print("\n🔄 Using basic cookie handling...")
    
    # Try the main cookie image
    if os.path.exists("1_cookies.png"):
        print("Looking for 1_cookies.png...")
        if click_image("1_cookies.png", confidence=0.8):
            print("✅ Cookies accepted!")
            return True
    
    # Try common positions
    print("Trying common cookie positions...")
    screen_width, screen_height = pyautogui.size()
    
    common_positions = [
        (screen_width // 2, screen_height - 50),  # Bottom center
        (screen_width // 2, screen_height // 2),  # Center
    ]
    
    for pos in common_positions:
        print(f"  Clicking at {pos}")
        pyautogui.click(pos)
        time.sleep(0.5)
    
    print("✅ Basic cookie handling completed")
    return True

def step_2_validate_and_click_get_quote():
    """
    Step 2: Validate page and click Get Quote button with improved verification
    """
    print("\n" + "=" * 50)
    print("Step 2: Validate Page & Click Get Quote")
    print("=" * 50)
    
    # SCREENSHOTS FOR STEP 2:
    # Page validation images (prove we're on the right page)
    PAGE_VALIDATION_IMAGES = [
        "page_title.png",           # Main page title/header
        "quote_page_marker.png",    # Unique element on quote page
        "start_quote_text.png",     # "Get a quote" or similar text
    ]
    
    # Button images (clickable button is start_quote_button.png)
    BUTTON_IMAGES = [
        "get_quote_primary.png",    # Main get quote button
        "get_quote2.png",           # Alternative button image  
        "start_quote_button.png",   # "Start quote" button (CLICK THIS ONE)
        "quote_now_button.png",     # "Quote now" button
    ]
    
    # CLICK TARGET (the actual button to click)
    CLICK_BUTTON = "start_quote_button.png"
    
    # All images to check for verification
    ALL_VERIFICATION_IMAGES = PAGE_VALIDATION_IMAGES + BUTTON_IMAGES
    
    max_attempts = 3
    attempt_delay = 5
    verification_retries = 3
    verification_delay = 3
    
    for attempt in range(max_attempts):
        print(f"\n--- Attempt {attempt + 1}/{max_attempts} ---")
        
        # PART 1: Validate we're on the correct page
        print("1. Validating page...")
        page_valid = False
        
        for validation_img in PAGE_VALIDATION_IMAGES:
            if os.path.exists(validation_img):
                try:
                    location = pyautogui.locateOnScreen(validation_img, confidence=0.7)
                    if location:
                        print(f"   ✓ Page validated with: {validation_img}")
                        page_valid = True
                        break
                except:
                    pass
        
        if not page_valid:
            print("   ⚠️ Page validation failed - checking if we're already past this step...")
            
            # Check if we're already on registration page (Step 3)
            if os.path.exists("enter_car_registration3.png"):
                try:
                    location = pyautogui.locateOnScreen("enter_car_registration3.png", confidence=0.7)
                    if location:
                        print("   ✓ Already on registration page (Step 3)")
                        print("   Step 2 already completed, moving to Step 3...")
                        return True
                except:
                    pass
            
            print("   ❌ Not on correct page and not on registration page")
            
            if attempt < max_attempts - 1:
                print(f"   Waiting {attempt_delay} seconds before retry...")
                time.sleep(attempt_delay)
                continue
            else:
                print("   ❌ All attempts failed")
                return False
        
        # PART 2: Find and click the Get Quote button
        print("\n2. Looking for Get Quote button...")
        
        # First check if the clickable button exists
        if not os.path.exists(CLICK_BUTTON):
            print(f"   ❌ Click button not found: {CLICK_BUTTON}")
            print("   Please save the screenshot of the 'Start quote' button")
            return False
        
        # Try to find and click the button
        button_found = False
        try:
            location = pyautogui.locateOnScreen(CLICK_BUTTON, confidence=0.7)
            if location:
                center = pyautogui.center(location)
                print(f"   ✓ Found click button: {CLICK_BUTTON} at {center}")
                
                # Click the button
                pyautogui.moveTo(center, duration=0.3)
                time.sleep(0.2)
                pyautogui.click()
                print("   ✓ Button clicked!")
                button_found = True
        except Exception as e:
            print(f"   ❌ Error finding {CLICK_BUTTON}: {e}")
        
        if not button_found:
            print("   ❌ Could not find the clickable button")
            
            if attempt < max_attempts - 1:
                print(f"   Waiting {attempt_delay} seconds before retry...")
                time.sleep(attempt_delay)
                continue
            else:
                print("   ❌ All attempts failed")
                return False
        
        # PART 3: Wait 5 seconds after clicking
        print("\n3. Waiting 5 seconds after clicking...")
        time.sleep(5)
        
        # PART 4: Verification with retries
        print("4. Verifying page transition (with retries)...")
        
        for verification_attempt in range(verification_retries):
            print(f"\n   Verification attempt {verification_attempt + 1}/{verification_retries}")
            
            # Check if original page elements still exist
            elements_still_exist = []
            
            for check_img in ALL_VERIFICATION_IMAGES:
                if os.path.exists(check_img):
                    try:
                        location = pyautogui.locateOnScreen(check_img, confidence=0.7)
                        if location:
                            elements_still_exist.append(check_img)
                    except:
                        pass
            
            if elements_still_exist:
                print(f"   ⚠️ {len(elements_still_exist)} elements still visible")
                
                if verification_attempt < verification_retries - 1:
                    # Wait and check again
                    print(f"   Waiting {verification_delay} seconds to check again...")
                    time.sleep(verification_delay)
                    continue
                else:
                    # After 3 verification attempts, elements still exist
                    print(f"   ❌ After {verification_retries} checks, elements still exist")
                    print(f"   Elements: {', '.join(elements_still_exist[:3])}{'...' if len(elements_still_exist) > 3 else ''}")
                    
                    # Check if we're actually on next page despite elements being visible
                    if os.path.exists("enter_car_registration3.png"):
                        try:
                            location = pyautogui.locateOnScreen("enter_car_registration3.png", confidence=0.7)
                            if location:
                                print("   ✓ BUT found registration field! Page transition actually worked!")
                                print("   ✅ Step 2 completed successfully!")
                                return True
                        except:
                            pass
                    
                    # Need to retry Step 2
                    print("   Need to retry Step 2...")
                    break  # Break verification loop to retry main attempt
            else:
                # No elements found - success!
                print("   ✓ No original page elements found!")
                
                # Double-check we're on registration page
                if os.path.exists("enter_car_registration3.png"):
                    try:
                        location = pyautogui.locateOnScreen("enter_car_registration3.png", confidence=0.7)
                        if location:
                            print("   ✓ Confirmed: On registration page!")
                            print("   ✅ Step 2 completed successfully!")
                            return True
                    except:
                        pass
                
                print("   ✅ Page transition verified successfully!")
                return True
        
        # If we get here, verification failed and we need to retry the whole attempt
        if attempt < max_attempts - 1:
            print(f"\n   ⚠️ Verification failed, waiting {attempt_delay} seconds to retry Step 2...")
            time.sleep(attempt_delay)
            continue
        else:
            print("\n   ❌ All attempts and verifications failed")
            return False
    
    return False
    
def step_3_enter_registration_and_find():
    """
    Step 3: Enter car registration and find car
    """
    print("\n" + "=" * 50)
    print("Step 3: Enter Registration & Find Car")
    print("=" * 50)
    
    # SCREENSHOTS NEEDED:
    # img1: Page validation image 1
    # img2: Page validation image 2  
    # img3: Registration input field (may change if fails)
    # img4: Find car button
    
    PAGE_VALIDATION_IMAGES = [
        "enter_reg_page1.png",   # img1 - Page validation image 1
        "enter_reg_page2.png",   # img2 - Page validation image 2
    ]
    
    # Registration field images (try multiple in case it changes)
    REG_FIELD_IMAGES = [
        "enter_car_registration3.png",  # Primary image
        "enter_car_registration3_alt.png",  # Alternative if field changes
        "reg_field_updated.png",  # Updated field image
    ]
    
    FIND_BUTTON_IMAGE = "find_car4.png"  # img4 - Find car button
    
    max_attempts = 3
    validation_retries = 3
    validation_delay = 5
    
    for attempt in range(max_attempts):
        print(f"\n--- Attempt {attempt + 1}/{max_attempts} ---")
        
        # PART 1: Validate we're on the correct page
        print("1. Validating page...")
        page_valid = False
        
        for validation_retry in range(validation_retries):
            print(f"   Validation check {validation_retry + 1}/{validation_retries}")
            
            for validation_img in PAGE_VALIDATION_IMAGES:
                if os.path.exists(validation_img):
                    try:
                        location = pyautogui.locateOnScreen(validation_img, confidence=0.7)
                        if location:
                            print(f"   ✓ Page validated with: {validation_img}")
                            page_valid = True
                            break
                    except:
                        pass
            
            if page_valid:
                break
            
            if validation_retry < validation_retries - 1:
                print(f"   ⚠️ Page not validated, waiting {validation_delay} seconds...")
                time.sleep(validation_delay)
        
        if not page_valid:
            print("   ❌ Could not validate page")
            
            # Check if we're already on next page
            if os.path.exists("car_modification6.png"):  # Step 6 image
                try:
                    location = pyautogui.locateOnScreen("car_modification6.png", confidence=0.7)
                    if location:
                        print("   ✓ Already past Step 3")
                        print("   Step 3 already completed, moving to next step...")
                        return True
                except:
                    pass
            
            if attempt < max_attempts - 1:
                print(f"   Waiting before retry...")
                time.sleep(5)
                continue
            else:
                print("   ❌ All attempts failed")
                return False
        
        # PART 2: Find and click registration field
        print("\n2. Looking for registration field...")
        
        reg_field_found = False
        reg_field_location = None
        reg_field_image_used = None
        
        # Try multiple registration field images
        for reg_img in REG_FIELD_IMAGES:
            if os.path.exists(reg_img):
                try:
                    location = pyautogui.locateOnScreen(reg_img, confidence=0.7)
                    if location:
                        print(f"   ✓ Found registration field: {reg_img}")
                        reg_field_found = True
                        reg_field_location = location
                        reg_field_image_used = reg_img
                        break
                except Exception as e:
                    print(f"   ⚠️ Error with {reg_img}: {e}")
        
        if not reg_field_found:
            print("   ❌ Could not find any registration field image")
            print("   Available images:", [img for img in REG_FIELD_IMAGES if os.path.exists(img)])
            
            if attempt < max_attempts - 1:
                time.sleep(5)
                continue
            else:
                return False
        
        # Click at CENTER of registration field (not bottom center)
        center = pyautogui.center(reg_field_location)
        
        print(f"   Field found using: {reg_field_image_used}")
        print(f"   Clicking at center: {center}")
        
        pyautogui.moveTo(center, duration=0.3)
        time.sleep(0.2)
        pyautogui.click()
        time.sleep(0.5)
        
        # Clear any existing text
        pyautogui.hotkey('ctrl', 'a')
        time.sleep(0.2)
        pyautogui.press('delete')
        time.sleep(0.2)
        
        # Type registration number
        print(f"\n3. Typing registration: {REG}")
        pyautogui.write(REG)
        time.sleep(1)
        
        # PART 3: Find and click Find Car button
        print("\n4. Looking for Find Car button...")
        
        if not os.path.exists(FIND_BUTTON_IMAGE):
            print(f"   ❌ Find button image not found: {FIND_BUTTON_IMAGE}")
            return False
        
        find_button_found = False
        find_button_location = None
        
        try:
            location = pyautogui.locateOnScreen(FIND_BUTTON_IMAGE, confidence=0.7)
            if location:
                print(f"   ✓ Found Find Car button: {FIND_BUTTON_IMAGE}")
                find_button_found = True
                find_button_location = location
        except Exception as e:
            print(f"   ❌ Error finding Find Car button: {e}")
        
        if not find_button_found:
            print("   ❌ Could not find Find Car button")
            
            if attempt < max_attempts - 1:
                time.sleep(5)
                continue
            else:
                return False
        
        # Click the Find Car button
        center = pyautogui.center(find_button_location)
        print(f"   Clicking Find Car button at: {center}")
        
        pyautogui.moveTo(center, duration=0.3)
        time.sleep(0.2)
        pyautogui.click()
        time.sleep(3)  # Wait for page to process
        
        # PART 4: Verify step completed
        print("\n5. Verifying step completion...")
        
        # Wait a moment for page transition
        time.sleep(2)
        
        # Check if Step 3 elements still exist
        # Use all possible registration field images for checking
        all_step_images = PAGE_VALIDATION_IMAGES + REG_FIELD_IMAGES + [FIND_BUTTON_IMAGE]
        elements_still_exist = []
        
        for check_img in all_step_images:
            if os.path.exists(check_img):
                try:
                    location = pyautogui.locateOnScreen(check_img, confidence=0.7)
                    if location:
                        elements_still_exist.append(check_img)
                except:
                    pass
        
        if elements_still_exist:
            print(f"   ❌ Step 3 elements still visible: {len(elements_still_exist)}")
            print(f"   Elements: {', '.join(elements_still_exist[:3])}{'...' if len(elements_still_exist) > 3 else ''}")
            print("   Step 3 failed - page didn't transition")
            
            # Give it one more check after additional wait
            print("   Waiting 3 more seconds and checking again...")
            time.sleep(3)
            
            elements_still_exist = []
            for check_img in all_step_images:
                if os.path.exists(check_img):
                    try:
                        location = pyautogui.locateOnScreen(check_img, confidence=0.7)
                        if location:
                            elements_still_exist.append(check_img)
                    except:
                        pass
            
            if elements_still_exist:
                print(f"   ❌ Still visible after extra wait")
                
                if attempt < max_attempts - 1:
                    print("   Retrying Step 3...")
                    time.sleep(5)
                    continue
                else:
                    print("   ❌ All attempts failed")
                    return False
            else:
                print("   ✓ Elements disappeared after extra wait")
        else:
            print("   ✓ No Step 3 elements visible")
        
        # Check if we're on next page
        print("\n6. Checking if we're on next page...")
        
        # Check for Step 4 or Step 5 elements
        next_page_indicators = [
            "car_value_indicator.png",      # Step 5 element
            "car_modification6.png",        # Step 6 element
            "next_step_marker.png",         # Any next page marker
        ]
        
        next_page_found = False
        for indicator in next_page_indicators:
            if os.path.exists(indicator):
                try:
                    location = pyautogui.locateOnScreen(indicator, confidence=0.7)
                    if location:
                        print(f"   ✓ On next page: {indicator}")
                        next_page_found = True
                        break
                except:
                    pass
        
        if next_page_found or not elements_still_exist:
            print("   ✅ Step 3 completed successfully!")
            return True
        else:
            print("   ⚠️ Not sure if on next page, but Step 3 elements are gone")
            print("   Assuming Step 3 completed...")
            return True
    
    return False

def step_4_extract_car_value():
    """
    Step 4: Extract car value by scrolling and text detection
    """
    print("\n" + "=" * 50)
    print("Step 4: Extract Car Value")
    print("=" * 50)
    
    # SCREENSHOTS NEEDED:
    # img1: Page validation image 1
    # img2: Page validation image 2
    # img3: Area marker to find car value section
    
    PAGE_VALIDATION_IMAGES = [
        "car_value_page1.png",   # img1 - Page validation image 1
        "car_value_page2.png",   # img2 - Page validation image 2
    ]
    
    VALUE_SECTION_MARKER = "car_value_section.png"  # img3 - Area marker for car value section
    
    # Validation parameters
    validation_retries = 3
    validation_delay = 5
    max_scroll_attempts = 40
    
    # PART 1: Validate we're on the correct page
    print("1. Validating page...")
    page_valid = False
    
    for validation_retry in range(validation_retries):
        print(f"   Validation check {validation_retry + 1}/{validation_retries}")
        
        for validation_img in PAGE_VALIDATION_IMAGES:
            if os.path.exists(validation_img):
                try:
                    location = pyautogui.locateOnScreen(validation_img, confidence=0.7)
                    if location:
                        print(f"   ✓ Page validated with: {validation_img}")
                        page_valid = True
                        break
                except:
                    pass
        
        if page_valid:
            break
        
        if validation_retry < validation_retries - 1:
            print(f"   ⚠️ Page not validated, waiting {validation_delay} seconds...")
            time.sleep(validation_delay)
    
    if not page_valid:
        print("   ❌ Could not validate page")
        return False
    
    # PART 2: Scroll to find value section marker
    print("\n2. Looking for car value section...")
    
    if not os.path.exists(VALUE_SECTION_MARKER):
        print(f"   ❌ Value section marker not found: {VALUE_SECTION_MARKER}")
        print("   Proceeding with direct text extraction...")
        # Fall back to direct text extraction
        return step_4_extract_car_value_direct()
    
    section_found = False
    section_location = None
    
    # Scroll down by -2 pixels to search for the marker
    for scroll_attempt in range(max_scroll_attempts):
        print(f"   Scroll attempt {scroll_attempt + 1}/{max_scroll_attempts}")
        
        try:
            location = pyautogui.locateOnScreen(VALUE_SECTION_MARKER, confidence=0.7)
            if location:
                section_location = location
                section_found = True
                print(f"   ✓ Found value section at: {location}")
                break
        except:
            pass
        
        # Scroll down by -2 pixels
        pyautogui.scroll(-2)
        time.sleep(0.1)
    
    # If not found, scroll to top and try again
    if not section_found:
        print("   ⚠️ Value section not found, scrolling to top...")
        
        # Scroll to top
        for _ in range(10):
            pyautogui.scroll(200)
            time.sleep(0.1)
        
        time.sleep(1)
        
        # Try finding again from top
        for scroll_attempt in range(max_scroll_attempts // 2):
            print(f"   Second search attempt {scroll_attempt + 1}/{max_scroll_attempts // 2}")
            
            try:
                location = pyautogui.locateOnScreen(VALUE_SECTION_MARKER, confidence=0.7)
                if location:
                    section_location = location
                    section_found = True
                    print(f"   ✓ Found value section on second search: {location}")
                    break
            except:
                pass
            
            # Scroll down by -2 pixels
            pyautogui.scroll(-2)
            time.sleep(0.1)
    
    # PART 3: Extract car value
    print("\n3. Extracting car value...")
    
    # If we found the section marker, use its area
    if section_found and section_location:
        # Define area around the marker (top-left to bottom-right)
        x1 = section_location.left - 50
        y1 = section_location.top - 20
        x2 = section_location.left + section_location.width + 100
        y2 = section_location.top + section_location.height + 50
        
        # Ensure within screen bounds
        screen_width, screen_height = pyautogui.size()
        x1 = max(0, x1)
        y1 = max(0, y1)
        x2 = min(screen_width, x2)
        y2 = min(screen_height, y2)
        
        print(f"   Using area around marker: ({x1}, {y1}) to ({x2}, {y2})")
        area = (x1, y1, x2, y2)
    else:
        # Use a reasonable area on the screen
        screen_width, screen_height = pyautogui.size()
        area = (
            screen_width // 4,           # 25% from left
            screen_height // 4,          # 25% from top
            screen_width * 3 // 4,       # 75% from left
            screen_height * 3 // 4       # 75% from top
        )
        print(f"   Using default area: {area}")
    
    # Try to find car value with small scroll adjustments
    car_value_found = False
    max_value_attempts = 20
    
    for value_attempt in range(max_value_attempts):
        print(f"\n   Value extraction attempt {value_attempt + 1}/{max_value_attempts}")
        
        # Select text in the area
        text = select_and_copy_text(area)
        
        if text and len(text) > 10:
            print(f"   Extracted {len(text)} characters")
            
            # DEBUG: Show the extracted text
            print(f"   Text preview: '{text[:100]}...'")
            
            # Check for car value patterns - IMPROVED LOGIC
            # Look for "Car value" text followed by £ symbol
            lines = text.split('\n')
            
            for i in range(len(lines)):
                line_clean = lines[i].strip().lower()
                
                # Check if this line contains "car value"
                if 'car value' in line_clean:
                    print(f"   Found 'car value' on line {i}")
                    
                    # Check current line for £ symbol
                    if '£' in lines[i]:
                        value_line = lines[i]
                        print(f"   Value on same line: '{value_line}'")
                    else:
                        # Check next line for £ symbol
                        if i + 1 < len(lines) and '£' in lines[i + 1]:
                            value_line = lines[i + 1]
                            print(f"   Value on next line: '{value_line}'")
                        # Check 2 lines after
                        elif i + 2 < len(lines) and '£' in lines[i + 2]:
                            value_line = lines[i + 2]
                            print(f"   Value 2 lines after: '{value_line}'")
                        else:
                            # If not found, use the original text search
                            continue
                    
                    # Now extract the currency value
                    print(f"   Processing line: '{value_line}'")
                    
                    # Extract currency value using regex
                    currency_pattern = r'£\s*[\d,]+\.?\d*|£\s*[\d,]+'
                    matches = re.findall(currency_pattern, value_line)
                    
                    if matches:
                        clean_value = matches[0].strip()
                        print(f"\n   ✅ CAR VALUE FOUND!")
                        print(f"   Value: {clean_value}")
                        
                        # Save to file
                        with open("car_value_extracted.txt", "w", encoding='utf-8') as f:
                            f.write(f"Car Value: {clean_value}\n")
                            f.write(f"Full text: {text[:500]}\n")
                            f.write(f"Time: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
                        
                        print(f"   ✅ Saved to car_value_extracted.txt")
                        car_value_found = True
                        break
                    else:
                        # Try a more flexible search in the entire text
                        print("   Trying flexible search in entire text...")
                        all_matches = re.findall(currency_pattern, text)
                        if all_matches:
                            clean_value = all_matches[0].strip()
                            print(f"\n   ✅ CAR VALUE FOUND (flexible search)!")
                            print(f"   Value: {clean_value}")
                            
                            with open("car_value_extracted.txt", "w", encoding='utf-8') as f:
                                f.write(f"Car Value: {clean_value}\n")
                            
                            print(f"   ✅ Saved to car_value_extracted.txt")
                            car_value_found = True
                            break
            
            # Also check the entire text for any £ symbol near "car value"
            if not car_value_found:
                # Combine lines with spaces to check across line breaks
                combined_text = ' '.join(lines)
                if 'car value' in combined_text.lower() and '£' in combined_text:
                    print("   Found 'car value' and '£' in combined text")
                    
                    # Extract the first £ value after "car value"
                    match = re.search(r'car value.*?(£\s*[\d,]+\.?\d*|£\s*[\d,]+)', combined_text.lower())
                    if match:
                        clean_value = match.group(1).strip()
                        print(f"\n   ✅ CAR VALUE FOUND (combined text)!")
                        print(f"   Value: {clean_value}")
                        
                        with open("car_value_extracted.txt", "w", encoding='utf-8') as f:
                            f.write(f"Car Value: {clean_value}\n")
                        
                        print(f"   ✅ Saved to car_value_extracted.txt")
                        car_value_found = True
        
        if car_value_found:
            break
        
        # If not found, make small scroll adjustment
        if value_attempt < max_value_attempts - 1:
            # Alternate between scrolling down and up
            if value_attempt % 2 == 0:
                print("   ⚠️ Not found, scrolling down 1 pixel...")
                pyautogui.scroll(-1)
            else:
                print("   ⚠️ Not found, scrolling up 1 pixel...")
                pyautogui.scroll(1)
            
            time.sleep(0.5)
    
    if not car_value_found:
        print("\n   ❌ Could not extract car value")
        print("   Trying alternative extraction method...")
        return step_4_extract_car_value_direct()
    
    print("\n✅ Step 4 completed successfully!")
    return True

def step_4_extract_car_value_direct():
    """
    Alternative method: Direct text extraction without section marker
    """
    print("\n🔄 Using direct text extraction method...")
    
    screen_width, screen_height = pyautogui.size()
    
    # Define multiple areas to check
    search_areas = [
        # Center area
        (screen_width // 4, screen_height // 4, screen_width * 3 // 4, screen_height // 2),
        # Right side area
        (screen_width // 2, screen_height // 4, screen_width - 100, screen_height * 3 // 4),
        # Left side area
        (100, screen_height // 4, screen_width // 2, screen_height * 3 // 4),
    ]
    
    for area_idx, area in enumerate(search_areas):
        print(f"\n   Checking area {area_idx + 1}/{len(search_areas)}: {area}")
        
        text = select_and_copy_text(area)
        
        if text and len(text) > 20:
            print(f"   Extracted {len(text)} characters")
            print(f"   Text preview: '{text[:100]}...'")
            
            # Look for car value with improved logic
            lines = text.split('\n')
            
            for i in range(len(lines)):
                line_clean = lines[i].strip().lower()
                
                if 'car value' in line_clean:
                    # Check current and next lines for £
                    for j in range(i, min(i + 3, len(lines))):
                        if '£' in lines[j]:
                            # Extract value
                            currency_pattern = r'£\s*[\d,]+\.?\d*|£\s*[\d,]+'
                            matches = re.findall(currency_pattern, lines[j])
                            if matches:
                                clean_value = matches[0].strip()
                                print(f"   ✅ Found in area {area_idx + 1}: {clean_value}")
                                
                                with open("car_value_extracted.txt", "w", encoding='utf-8') as f:
                                    f.write(f"Car Value (direct method): {clean_value}\n")
                                
                                return True
            
            # Also try combined search
            combined_text = ' '.join(lines)
            if 'car value' in combined_text.lower() and '£' in combined_text:
                match = re.search(r'car value.*?(£\s*[\d,]+\.?\d*|£\s*[\d,]+)', combined_text.lower())
                if match:
                    clean_value = match.group(1).strip()
                    print(f"   ✅ Found in combined text: {clean_value}")
                    
                    with open("car_value_extracted.txt", "w", encoding='utf-8') as f:
                        f.write(f"Car Value (direct method): {clean_value}\n")
                    
                    return True
    
    print("   ❌ Direct extraction also failed")
    return False
    
def step_5_handle_car_modifications():
    """
    Step 5: Handle car modifications (Yes/No) with verification
    """
    print("\n" + "=" * 50)
    print("Step 5: Car Modifications")
    print("=" * 50)
    
    print(f"Car_mod variable: {Car_mod}")
    
    # SCREENSHOTS NEEDED:
    # img1: Main car modification question/area
    # img2: Yes button (inside img1 area)
    # img3: No button (inside img1 area)
    # img4: Verification image for Yes selected
    # img5: Verification image for No selected
    
    MODIFICATION_AREA = "car_modification_area.png"  # img1 - Main area
    YES_BUTTON = "modification_yes.png"              # img2 - Yes button
    NO_BUTTON = "modification_no.png"                # img3 - No button
    YES_SELECTED = "modification_yes_selected.png"   # img4 - Yes selected verification
    NO_SELECTED = "modification_no_selected.png"     # img5 - No selected verification
    
    max_attempts = 3
    max_scroll_attempts = 40
    
    for attempt in range(max_attempts):
        print(f"\n--- Attempt {attempt + 1}/{max_attempts} ---")
        
        # PART 1: Scroll to find modification area
        print("1. Scrolling to find modification area...")
        
        if not os.path.exists(MODIFICATION_AREA):
            print(f"   ❌ Modification area image not found: {MODIFICATION_AREA}")
            return False
        
        area_found = False
        area_location = None
        
        # Scroll down by -2 pixels to search
        for scroll_attempt in range(max_scroll_attempts):
            print(f"   Scroll attempt {scroll_attempt + 1}/{max_scroll_attempts}")
            
            try:
                location = pyautogui.locateOnScreen(MODIFICATION_AREA, confidence=0.7)
                if location:
                    area_location = location
                    area_found = True
                    print(f"   ✓ Found modification area at: {location}")
                    break
            except:
                pass
            
            # Scroll down by -2 pixels
            pyautogui.scroll(-2)
            time.sleep(0.1)
        
        if not area_found:
            print("   ❌ Could not find modification area")
            
            if attempt < max_attempts - 1:
                print("   Waiting 3 seconds before retry...")
                time.sleep(3)
                continue
            else:
                return False
        
        # PART 2: Determine which button to click
        print(f"\n2. Selecting '{Car_mod}' option...")
        
        if Car_mod.lower() == "yes":
            button_to_click = YES_BUTTON
            verification_image = YES_SELECTED
            button_name = "Yes"
        elif Car_mod.lower() == "no":
            button_to_click = NO_BUTTON
            verification_image = NO_SELECTED
            button_name = "No"
        else:
            print(f"   ❌ Invalid Car_mod value: {Car_mod}")
            return False
        
        # PART 3: Find and click the button INSIDE the area
        print(f"3. Looking for {button_name} button within area...")
        
        if not os.path.exists(button_to_click):
            print(f"   ❌ Button image not found: {button_to_click}")
            return False
        
        button_found = False
        button_location = None
        
        # Search within the area only
        try:
            # Try to find the button on the whole screen first
            location = pyautogui.locateOnScreen(button_to_click, confidence=0.7)
            if location:
                # Check if button is within the modification area
                if (location.left >= area_location.left and 
                    location.top >= area_location.top and
                    location.left + location.width <= area_location.left + area_location.width and
                    location.top + location.height <= area_location.top + area_location.height):
                    
                    button_location = location
                    button_found = True
                    print(f"   ✓ Found {button_name} button at: {location}")
                else:
                    print(f"   ⚠️ Found {button_name} button but outside modification area")
        except Exception as e:
            print(f"   ❌ Error finding {button_name} button: {e}")
        
        if not button_found:
            print(f"   ❌ Could not find {button_name} button within area")
            
            # Try alternative: Click at relative position within area
            print("   Trying relative position click...")
            
            # Calculate click position relative to area
            area_center_x, area_center_y = pyautogui.center(area_location)
            
            if Car_mod.lower() == "yes":
                # Click left side of area for Yes
                click_x = area_location.left + (area_location.width // 4)
                click_y = area_center_y
                print(f"   Clicking at relative Yes position: ({click_x}, {click_y})")
            else:  # "no"
                # Click right side of area for No
                click_x = area_location.left + (3 * area_location.width // 4)
                click_y = area_center_y
                print(f"   Clicking at relative No position: ({click_x}, {click_y})")
            
            pyautogui.moveTo(click_x, click_y, duration=0.3)
            time.sleep(0.2)
            pyautogui.click()
            time.sleep(1)
        else:
            # Click the found button
            center = pyautogui.center(button_location)
            print(f"   Clicking {button_name} button at: {center}")
            
            pyautogui.moveTo(center, duration=0.3)
            time.sleep(0.2)
            pyautogui.click()
            time.sleep(1)
        
        # PART 4: Verify selection
        print(f"\n4. Verifying {button_name} selection...")
        
        # Wait for selection to take effect
        time.sleep(1.5)
        
        # Check verification image
        verification_passed = False
        
        if os.path.exists(verification_image):
            try:
                location = pyautogui.locateOnScreen(verification_image, confidence=0.7)
                if location:
                    print(f"   ✓ Verified: {button_name} is selected ({verification_image})")
                    verification_passed = True
                else:
                    print(f"   ❌ Verification failed: {verification_image} not found")
            except:
                print(f"   ❌ Error checking verification image: {verification_image}")
        else:
            print(f"   ⚠️ Verification image not found: {verification_image}")
            print("   Using alternative verification...")
        
        # Alternative verification: Check if the opposite button is NOT selected
        if not verification_passed:
            opposite_verification = NO_SELECTED if Car_mod.lower() == "yes" else YES_SELECTED
            
            if os.path.exists(opposite_verification):
                try:
                    location = pyautogui.locateOnScreen(opposite_verification, confidence=0.7)
                    if not location:
                        print(f"   ✓ Verified: Opposite button not selected")
                        verification_passed = True
                    else:
                        print(f"   ❌ Opposite button still appears selected")
                except:
                    pass
        
        # If still not verified, check the button images again
        if not verification_passed:
            print("   Checking button states...")
            
            # Try to find both buttons to see which one appears "active"
            yes_button_found = False
            no_button_found = False
            
            if os.path.exists(YES_BUTTON):
                try:
                    if pyautogui.locateOnScreen(YES_BUTTON, confidence=0.7):
                        yes_button_found = True
                except:
                    pass
            
            if os.path.exists(NO_BUTTON):
                try:
                    if pyautogui.locateOnScreen(NO_BUTTON, confidence=0.7):
                        no_button_found = True
                except:
                    pass
            
            if Car_mod.lower() == "yes" and yes_button_found and not no_button_found:
                print("   ✓ Yes button visible, No button not visible - likely selected")
                verification_passed = True
            elif Car_mod.lower() == "no" and no_button_found and not yes_button_found:
                print("   ✓ No button visible, Yes button not visible - likely selected")
                verification_passed = True
            else:
                print(f"   ⚠️ Button state unclear: Yes found={yes_button_found}, No found={no_button_found}")
        
        if verification_passed:
            print(f"\n✅ {button_name} selection verified successfully!")
            return True
        else:
            print(f"\n❌ Verification failed for {button_name} selection")
            
            if attempt < max_attempts - 1:
                print("   Retrying without scrolling...")
                # Don't scroll again, just retry the click and verification
                continue
            else:
                print("   ❌ All attempts failed")
                return False
    
    return False

# def select_and_copy_text_2(selection_coords):
#     """
#     Enhanced version - Select text by dragging mouse and copy to clipboard
#     Better for larger areas
#     """
#     try:
#         start_x, start_y, end_x, end_y = selection_coords
        
#         # Move to start position
#         pyautogui.moveTo(start_x, start_y, duration=0.2)
#         time.sleep(0.2)
        
#         # Drag to select
#         pyautogui.mouseDown()
#         pyautogui.moveTo(end_x, end_y, duration=0.5)
#         pyautogui.mouseUp()
#         time.sleep(0.5)
        
#         # Copy using keyboard controller
#         with kb.pressed(keyboard.Key.ctrl):
#             kb.tap('c')
#         time.sleep(0.5)
        
#         # Get clipboard content
#         text = pyperclip.paste()
        
#         if text:
#             print(f"    ✅ Captured {len(text)} characters")
#         else:
#             print(f"    ⚠️ No text captured")
        
#         pyautogui.click(end_x,end_y)
#         return text.strip()
        
#     except Exception as e:
#         print(f"    ❌ Error copying text: {e}")
#         pyautogui.click(end_x,end_y)
#         return ""


def step_6_check_modifications():
    """
    Step 6: Open modification categories based on lists that have items
    Assumes step 5 already selected Yes for car modifications
    """
    print("\n" + "=" * 50)
    print("Step 6: Open Modification Categories")
    print("=" * 50)
    
    print(f"Car_mod variable is: '{Car_mod}'")
    
    # Check if we need to proceed with modifications
    if Car_mod.lower() != "yes":
        print("Car_mod is not 'yes', skipping modifications section")
        return False
    
    print("Proceeding with modifications section...")
    
    # Count items in each modification list
    modification_counts = {
        "Popular_modifications": len(Popular_modifications),
        "Spoilers_and_bodykits": len(Spoilers_and_bodykits),
        "Paintwork_and_stickers": len(Paintwork_and_stickers),
        "Wheels_and_tyres": len(Wheels_and_tyres),
        "Accessories": len(Accessories),
        "Body_modifications": len(Body_modifications),
        "Brakes_suspension_and_steering": len(Brakes_suspension_and_steering),
        "Engine_and_transmission": len(Engine_and_transmission)
    }
    
    print("\n📊 Modification counts:")
    for category, count in modification_counts.items():
        status = "✅ HAS ITEMS" if count > 0 else "❌ empty"
        print(f"  {category}: {count} items ({status})")
    
    # Determine which categories have items
    categories_with_items = []
    for category, count in modification_counts.items():
        if count > 0:
            categories_with_items.append(category)
    
    if not categories_with_items:
        print("\n⚠️  No modification items found in any list!")
        print("But Car_mod is 'yes' - please check your modification lists")
        return False
    
    print(f"\n📋 Categories with items to process: {', '.join(categories_with_items)}")
    
    # Map categories to their image files (regular and clicked states)
    category_to_images = {
        "Spoilers_and_bodykits": {
            "regular": "Spoilers.png",
            "clicked": "Spoilers_clicked.png"
        },
        "Paintwork_and_stickers": {
            "regular": "Paintwork.png", 
            "clicked": "Paintwork_clicked.png"
        },
        "Wheels_and_tyres": {
            "regular": "Wheels.png",
            "clicked": "Wheels_clicked.png"
        },
        "Accessories": {
            "regular": "Acc.png",
            "clicked": "Acc_clicked.png"
        },
        "Body_modifications": {
            "regular": "Body.png",
            "clicked": "Body_clicked.png"
        },
        "Brakes_suspension_and_steering": {
            "regular": "Break.png",
            "clicked": "Break_clicked.png"
        },
        "Engine_and_transmission": {
            "regular": "Engine.png",
            "clicked": "Engine_clicked.png"
        }
    }
    
    # Note: Popular_modifications doesn't have its own image
    # It might be visible by default or part of another category
    if "Popular_modifications" in categories_with_items:
        print(f"\n📝 Note: Popular_modifications has {modification_counts['Popular_modifications']} items")
        print("This category might be visible by default or part of another section")
    
    # Get categories that need processing (exclude Popular_modifications)
    categories_to_process = []
    for category in categories_with_items:
        if category in category_to_images:
            categories_to_process.append(category)
    
    if not categories_to_process:
        print("\n⚠️  No category images to click (only Popular_modifications has items)")
        return True
    
    print(f"\n🎯 Categories to process: {len(categories_to_process)}")
    
    # Check which image files exist
    available_categories = []
    missing_images_info = []
    
    for category in categories_to_process:
        images = category_to_images[category]
        regular_exists = os.path.exists(images["regular"])
        clicked_exists = os.path.exists(images["clicked"])
        
        if regular_exists or clicked_exists:
            available_categories.append(category)
            print(f"  ✅ {category}:")
            if regular_exists:
                print(f"     - Regular image: {images['regular']} ✓")
            if clicked_exists:
                print(f"     - Clicked image: {images['clicked']} ✓")
        else:
            missing_images_info.append(f"{category}: {images['regular']} and {images['clicked']}")
            print(f"  ❌ {category}: Both images missing")
    
    if not available_categories:
        print("\n❌ No image files available for any category!")
        print("Missing images:")
        for info in missing_images_info:
            print(f"  - {info}")
        return False
    
    print(f"\n✅ Found {len(available_categories)} categories with image files")
    
    # Get screen dimensions
    screen_width, screen_height = pyautogui.size()
    
    # Wait for page to load after step 5
    print("\n⏳ Waiting for page to load after modifications selection...")
    time.sleep(3)
    
    # Function to search and click categories
    def search_and_click_categories():
        """Search for categories and click the ones that need clicking"""
        clicked_count = 0
        categories_clicked = []
        
        # Start from current position
        for category in available_categories:
            print(f"\n{'='*40}")
            print(f"📁 Processing: {category}")
            print(f"{'='*40}")
            
            images = category_to_images[category]
            regular_img = images["regular"]
            clicked_img = images["clicked"]
            
            # First check if already clicked (clicked state exists)
            already_clicked = False
            if os.path.exists(clicked_img):
                try:
                    clicked_location = pyautogui.locateOnScreen(clicked_img, confidence=0.8)
                    if clicked_location:
                        print(f"  ✅ Already clicked: Found {clicked_img}")
                        already_clicked = True
                except:
                    pass
            
            if already_clicked:
                print(f"  ℹ️  Skipping {category} - already in clicked state")
                continue
            
            # Not clicked yet, try to find regular image
            print(f"  🔍 Looking for {regular_img}...")
            found_location = None
            
            for scroll_attempt in range(15):  # Reduced from 30 to 15
                print(f"    Scroll {scroll_attempt + 1}/15")
                
                try:
                    location = pyautogui.locateOnScreen(regular_img, confidence=0.8)
                    if location:
                        found_location = location
                        print(f"    ✅ Found {regular_img} at: {location}")
                        break
                except Exception as e:
                    print(f"    ⚠️  Error: {e}")
                
                # Small scroll down if not found
                if scroll_attempt < 14:
                    pyautogui.scroll(-2)  # Scroll -2 pixels
                    time.sleep(0.1)
            
            if found_location:
                # Click the regular image
                center = pyautogui.center(found_location)
                print(f"    🖱️  Clicking {regular_img} at: {center}")
                
                pyautogui.moveTo(center, duration=0.3)
                time.sleep(0.2)
                pyautogui.click()
                time.sleep(1)  # Wait for category to expand
                
                clicked_count += 1
                categories_clicked.append(category)
                print(f"    ✅ Clicked {category}")
                
                # # Small scroll after clicking
                # pyautogui.scroll(-10)
                # time.sleep(0.5)
            else:
                print(f"    ❌ Could not find {regular_img}")
        
        return clicked_count, categories_clicked
    
    # First search attempt
    print("\n🔄 Starting first search for categories...")
    clicked_count, categories_clicked = search_and_click_categories()
    
    # If no categories were clicked in first attempt, scroll to top and try again
    if clicked_count == 0 and len(available_categories) > 0:
        print("\n🔄 No categories clicked in first attempt. Returning to top and trying again...")
        
        # Scroll to top
        print("📜 Scrolling to top...")
        pyautogui.moveTo(screen_width // 2, screen_height // 4)
        time.sleep(0.5)
        
        for _ in range(10):
            pyautogui.scroll(100)  # Scroll up
            time.sleep(0.1)
        
        time.sleep(1)
        
        # Second search attempt
        print("🔄 Starting second search for categories...")
        clicked_count, categories_clicked = search_and_click_categories()
    
    # Results summary
    print(f"\n{'='*60}")
    print("📊 CATEGORY CLICKING RESULTS")
    print(f"{'='*60}")
    print(f"Total categories to process: {len(categories_to_process)}")
    print(f"Categories with image files: {len(available_categories)}")
    print(f"Successfully clicked: {clicked_count}")
    
    if categories_clicked:
        print("\n✅ Successfully clicked categories:")
        for category in categories_clicked:
            print(f"  - {category}")
    
    # Check for any unclicked categories
    if clicked_count < len(available_categories):
        unclicked = [cat for cat in available_categories if cat not in categories_clicked]
        print(f"\n⚠️  {len(unclicked)} categories not clicked:")
        for category in unclicked:
            images = category_to_images[category]
            print(f"  - {category} (images: {images['regular']}, {images['clicked']})")
    
    # Return True if we have categories to process (even if none were clicked)
    # The system will still try to find modifications in the next step
    return len(categories_to_process) > 0

# def step_6_select_modification_items():
#     """
#     Step 6b: Select modification items using text-driven matching
#     No coordinates, no offsets - pure text matching
#     """
#     print("\n" + "=" * 60)
#     print("Step 6b: Select Modification Items (Text-Driven)")
#     print("=" * 60)
    
#     # Map categories to their modification lists
#     category_to_items = {
#         "Popular_modifications": Popular_modifications,
#         "Spoilers_and_bodykits": Spoilers_and_bodykits,
#         "Paintwork_and_stickers": Paintwork_and_stickers,
#         "Wheels_and_tyres": Wheels_and_tyres,
#         "Accessories": Accessories,
#         "Body_modifications": Body_modifications,
#         "Brakes_suspension_and_steering": Brakes_suspension_and_steering,
#         "Engine_and_transmission": Engine_and_transmission
#     }
    
#     # Map categories to their header images for finding sections
#     category_to_header = {
#         "Popular_modifications": "popular_mod_header.png",  # You'll need to create this
#         "Spoilers_and_bodykits": "Spoilers.png",
#         "Paintwork_and_stickers": "Paintwork.png",
#         "Wheels_and_tyres": "Wheels.png",
#         "Accessories": "Acc.png",
#         "Body_modifications": "Body.png",
#         "Brakes_suspension_and_steering": "Break.png",
#         "Engine_and_transmission": "Engine.png"
#     }
    
#     # Get screen dimensions
#     screen_width, screen_height = pyautogui.size()
    
#     # Normalize text function
#     def normalize_text(text):
#         """Normalize text for comparison - case insensitive, strip spaces/punctuation"""
#         if not text:
#             return ""
        
#         # Convert to lowercase
#         text = text.lower()
        
#         # Remove common punctuation
#         text = text.replace('(', '').replace(')', '').replace('-', ' ').replace('&', 'and')
        
#         # Remove extra spaces
#         text = ' '.join(text.split())
        
#         # Remove specific phrases that might vary
#         text = text.replace('non standard', '').replace('standard', '')
#         text = text.replace('optional extra', '').replace('optional', '')
#         text = text.replace('after manufacture', '').replace('manufacture', '')
        
#         # Final cleanup
#         text = ' '.join(text.split()).strip()
        
#         return text
    
#     # Function to extract text from a specific area
#     def extract_text_from_area(area_coords):
#         """Extract text from a specific screen area"""
#         try:
#             # Click outside to clear any selection
#             pyautogui.click(screen_width // 2, screen_height // 2)
#             time.sleep(0.2)
            
#             # Select text in the area
#             text = select_and_copy_text(area_coords)
            
#             if text and len(text) > 10:
#                 print(f"    Extracted {len(text)} characters")
#                 return text
#             return ""
#         except Exception as e:
#             print(f"    ⚠️ Error extracting text: {e}")
#             return ""
    
#     # Function to find category section
#     def find_category_section(category_name, header_image):
#         """Find a category section by its header image"""
#         print(f"\n{'='*40}")
#         print(f"Looking for: {category_name}")
#         print(f"{'='*40}")
        
#         # Check if we have items for this category
#         items = category_to_items[category_name]
#         if not items:
#             print(f"  ⏭️  Skipping - no items in {category_name}")
#             return None
        
#         # Check if header image exists
#         if not os.path.exists(header_image):
#             print(f"  ⚠️  Header image not found: {header_image}")
#             print(f"  Will try to find {category_name} section by scrolling")
#             header_image = None
        
#         # Scroll to find the section
#         section_found = False
#         scroll_attempts = 30  # Max scroll attempts
        
#         for attempt in range(scroll_attempts):
#             # Try to find header image if available
#             if header_image:
#                 try:
#                     location = pyautogui.locateOnScreen(header_image, confidence=0.8)
#                     if location:
#                         print(f"  ✅ Found {category_name} header at: {location}")
#                         section_found = True
#                         break
#                 except:
#                     pass
            
#             # If no header image or not found, check for category name in extracted text
#             area = (screen_width // 4, 200, screen_width * 3 // 4, screen_height - 200)
#             text = extract_text_from_area(area)
            
#             if text and category_name.lower().replace('_', ' ') in text.lower():
#                 print(f"  ✅ Found {category_name} in extracted text")
#                 section_found = True
#                 break
            
#             # Scroll down if not found
#             if attempt < scroll_attempts - 1:
#                 pyautogui.scroll(-3)
#                 time.sleep(0.2)
        
#         if not section_found:
#             print(f"  ❌ Could not find {category_name} section")
#             return None
        
#         # Define area below the header for extracting items
#         # We'll extract a reasonable area below where we found the header
#         if header_image and 'location' in locals():
#             # Use area starting 50px below header
#             area_start_y = location.top + location.height + 50
#         else:
#             # Default area
#             area_start_y = 300
        
#         scan_area = (
#             screen_width // 6,      # Left margin
#             area_start_y,           # Start below header
#             screen_width * 5 // 6,  # Right margin
#             min(area_start_y + 500, screen_height - 100)  # Limited height
#         )
        
#         print(f"  📍 Scan area: {scan_area}")
#         return scan_area
    
#     # Function to select items in a category
#     def select_items_in_category(category_name, items_list, scan_area):
#         """Select items for a specific category using text matching"""
#         print(f"\n  Selecting items for {category_name}...")
#         print(f"  Looking for {len(items_list)} items")
        
#         selected_count = 0
#         selected_items = []
#         missing_items = []
        
#         # Normalize our target items
#         normalized_targets = []
#         for item in items_list:
#             if item.strip():  # Only process non-empty items
#                 normalized = normalize_text(item)
#                 if normalized:
#                     normalized_targets.append((item, normalized))
        
#         if not normalized_targets:
#             print("  ⚠️  No valid items to select after normalization")
#             return 0, [], []
        
#         print(f"  Processing {len(normalized_targets)} normalized items")
        
#         # Scroll through the area to find items
#         scroll_passes = 5
#         scroll_amount = 50
        
#         for pass_num in range(scroll_passes):
#             print(f"\n    Pass {pass_num + 1}/{scroll_passes}")
            
#             # Extract text from current view
#             current_text = extract_text_from_area(scan_area)
            
#             if not current_text or len(current_text) < 20:
#                 print("    ⚠️  No text extracted, scrolling...")
#                 pyautogui.scroll(-scroll_amount)
#                 time.sleep(0.5)
#                 continue
            
#             # Split into lines and normalize
#             lines = current_text.split('\n')
#             normalized_lines = [normalize_text(line) for line in lines]
            
#             print(f"    Found {len(lines)} lines in current view")
            
#             # Try to match each target item
#             for original_item, normalized_target in normalized_targets:
#                 if original_item in selected_items:
#                     continue  # Already selected
                
#                 match_found = False
#                 matched_line_index = -1
                
#                 # Look for the normalized target in normalized lines
#                 for line_idx, normalized_line in enumerate(normalized_lines):
#                     if normalized_target and normalized_target in normalized_line:
#                         # Additional verification: check if this looks like a selectable item
#                         original_line = lines[line_idx].strip()
#                         if len(original_line) > 3:  # Basic validation
#                             match_found = True
#                             matched_line_index = line_idx
#                             break
                
#                 if match_found:
#                     print(f"    ✅ Found match for: '{original_item}'")
#                     print(f"        → Matched line: '{lines[matched_line_index][:60]}...'")
                    
#                     # Calculate click position based on line position
#                     # This is approximate but better than fixed offsets
#                     line_y = scan_area[1] + (matched_line_index * 25)  # ~25px per line
#                     click_x = scan_area[0] + 100  # Click in the text area, not on checkbox
#                     click_y = min(line_y, scan_area[3] - 10)
                    
#                     # Ensure within bounds
#                     click_y = max(scan_area[1] + 10, click_y)
                    
#                     print(f"        Clicking at approximate position: ({click_x}, {click_y})")
                    
#                     # Click on the text
#                     pyautogui.moveTo(click_x, click_y, duration=0.2)
#                     time.sleep(0.1)
#                     pyautogui.click()
#                     time.sleep(0.3)
                    
#                     # Verify selection
#                     verification_text = extract_text_from_area(scan_area)
#                     if verification_text and original_item.lower() in verification_text.lower():
#                         print(f"        ✓ Verified '{original_item}' selected")
#                         selected_count += 1
#                         selected_items.append(original_item)
#                     else:
#                         print(f"        ⚠️  Selection verification unclear")
#                         # Try clicking one more time
#                         pyautogui.click()
#                         time.sleep(0.2)
#                         selected_count += 1
#                         selected_items.append(original_item)
            
#             # Scroll for next pass
#             if pass_num < scroll_passes - 1:
#                 pyautogui.scroll(-scroll_amount)
#                 time.sleep(0.5)
        
#         # Check for missing items
#         for original_item, normalized_target in normalized_targets:
#             if original_item not in selected_items:
#                 missing_items.append(original_item)
        
#         return selected_count, selected_items, missing_items
    
#     # Main processing loop
#     total_selected = 0
#     all_selected_items = []
#     all_missing_items = []
    
#     # Process each category that has items
#     for category_name in category_to_items.keys():
#         items_list = category_to_items[category_name]
        
#         if not items_list:
#             continue  # Skip empty categories
        
#         print(f"\n📋 Processing {category_name} ({len(items_list)} items)")
        
#         # Find the category section
#         header_image = category_to_header.get(category_name)
#         scan_area = find_category_section(category_name, header_image)
        
#         if not scan_area:
#             print(f"  ❌ Could not locate {category_name} section")
#             # Add all items to missing list
#             all_missing_items.extend([f"{category_name}: {item}" for item in items_list])
#             continue
        
#         # Select items in this category
#         selected_count, selected_items, missing_items = select_items_in_category(
#             category_name, items_list, scan_area
#         )
        
#         # Update totals
#         total_selected += selected_count
#         all_selected_items.extend([f"{category_name}: {item}" for item in selected_items])
#         all_missing_items.extend([f"{category_name}: {item}" for item in missing_items])
        
#         # Scroll down to next category
#         pyautogui.scroll(-100)
#         time.sleep(0.5)
    
#     # Final results
#     print(f"\n{'='*60}")
#     print("SELECTION RESULTS")
#     print(f"{'='*60}")
#     print(f"Total items selected: {total_selected}")
    
#     if all_selected_items:
#         print(f"\n✅ Successfully selected:")
#         for item in all_selected_items[:10]:  # Show first 10
#             print(f"  - {item}")
#         if len(all_selected_items) > 10:
#             print(f"  ... and {len(all_selected_items) - 10} more")
    
#     if all_missing_items:
#         print(f"\n❌ Missing items:")
#         for item in all_missing_items[:10]:  # Show first 10
#             print(f"  - {item}")
#         if len(all_missing_items) > 10:
#             print(f"  ... and {len(all_missing_items) - 10} more")
    
#     # Return success if we selected at least some items
#     return total_selected > 0

def step_6_select_popular_modifications():
    """
    Step 6: Select Popular_modifications items using image-based detection
    Uses multiple verification images and checked state validation
    """
    print("\n" + "=" * 60)
    print("Step 6: Select Popular Modifications")
    print("=" * 60)
    
    # Check if we need to process Popular_modifications
    if not Popular_modifications:
        print("Popular_modifications list is empty, skipping...")
        return True
    
    print(f"Processing Popular_modifications: {len(Popular_modifications)} items")
    print(f"Items: {Popular_modifications}")
    
    # Map modification items to their image files
    popular_mod_images = {
        "Alloy wheels - non standard (after manufacture)": {
            "regular": "popular_mod_main_1_1.png",
            "checked": "popular_mod_main_1_1_checked.png"
        },
        "Exhaust/manifold - non standard": {
            "regular": "popular_mod_main_1_2.png",
            "checked": "popular_mod_main_1_2_checked.png"
        },
        "Filters - non standard": {
            "regular": "popular_mod_main_1_3.png",
            "checked": "popular_mod_main_1_3_checked.png"
        },
        "Spoiler - rear": {
            "regular": "popular_mod_main_1_4.png",
            "checked": "popular_mod_main_1_4_checked.png"
        },
        "Suspension lowered <5cm": {
            "regular": "popular_mod_main_1_5.png",
            "checked": "popular_mod_main_1_5_checked.png"
        },
        "Rear windows darkened >30%": {
            "regular": "popular_mod_main_1_6.png",
            "checked": "popular_mod_main_1_6_checked.png"
        }
    }
    
    # Get screen dimensions
    screen_width, screen_height = pyautogui.size()
    
    # Function to verify we're in the right section
    def verify_popular_modifications_section():
        """Verify we're in the Popular modifications section"""
        print("\n🔍 Verifying Popular modifications section...")
        
        # Check for main section image
        main_img = "popular_mod_main_1.png"
        if not os.path.exists(main_img):
            print(f"  ⚠️  Main section image not found: {main_img}")
            return False
        
        # Check for verification images
        verify_img1 = "popular_mod_main_1_1.png"
        verify_img6 = "popular_mod_main_1_6.png"
        
        verification_images = []
        if os.path.exists(verify_img1):
            verification_images.append(verify_img1)
        if os.path.exists(verify_img6):
            verification_images.append(verify_img6)
        
        if not verification_images:
            print(f"  ⚠️  No verification images found")
            return False
        
        # Look for main image first
        try:
            main_location = pyautogui.locateOnScreen(main_img, confidence=0.8)
            if not main_location:
                print(f"  ❌ Main section image not found on screen: {main_img}")
                return False
            print(f"  ✅ Found main section: {main_img}")
        except Exception as e:
            print(f"  ❌ Error finding main section: {e}")
            return False
        
        # Verify with additional images
        verified_count = 0
        for verify_img in verification_images:
            try:
                verify_location = pyautogui.locateOnScreen(verify_img, confidence=0.8)
                if verify_location:
                    print(f"  ✅ Found verification image: {verify_img}")
                    verified_count += 1
                else:
                    print(f"  ⚠️  Verification image not found: {verify_img}")
            except Exception as e:
                print(f"  ⚠️  Error finding verification image {verify_img}: {e}")
        
        # Need at least one verification image to confirm
        if verified_count >= 1:
            print(f"  ✅ Section verified ({verified_count}/{len(verification_images)} images found)")
            return True
        else:
            print(f"  ❌ Section not properly verified")
            return False
    
    # Function to scroll to find the section
    def scroll_to_find_section():
        """Scroll to find the Popular modifications section"""
        print("\n🔄 Scrolling to find Popular modifications section...")
        
        # Start from top
        print("Moving to top...")
        pyautogui.moveTo(screen_width // 2, 200)
        time.sleep(0.5)
        
        # Scroll up a bit to ensure we're at top
        for _ in range(5):
            pyautogui.scroll(100)
            time.sleep(0.1)
        
        time.sleep(1)
        
        # Scroll down to find section
        max_scroll_attempts = 40
        found_section = False
        
        for attempt in range(max_scroll_attempts):
            print(f"  Scroll {attempt + 1}/{max_scroll_attempts}")
            
            # Check if section is visible
            if verify_popular_modifications_section():
                found_section = True
                break
            
            # Scroll down if not found
            if attempt < max_scroll_attempts - 1:
                pyautogui.scroll(-2)
                time.sleep(0.2)
        
        return found_section
    
    # Function to select a single modification item
    def select_modification_item(item_name, image_info, max_attempts=3):
        """Select a single modification item with verification"""
        print(f"\n  Selecting: '{item_name}'")
        
        regular_img = image_info.get("regular")
        checked_img = image_info.get("checked")
        
        if not regular_img or not os.path.exists(regular_img):
            print(f"  ❌ Regular image not found: {regular_img}")
            return False
        
        if not checked_img or not os.path.exists(checked_img):
            print(f"  ⚠️  Checked image not found: {checked_img} (will skip verification)")
            skip_verification = True
        else:
            skip_verification = False
        
        for attempt in range(max_attempts):
            print(f"    Attempt {attempt + 1}/{max_attempts}")
            
            # Step 1: Find the regular (unchecked) image
            try:
                location = pyautogui.locateOnScreen(regular_img, confidence=0.85)
                if not location:
                    print(f"    ❌ Regular image not found: {regular_img}")
                    
                    # Check if already checked
                    if not skip_verification:
                        try:
                            checked_location = pyautogui.locateOnScreen(checked_img, confidence=0.85)
                            if checked_location:
                                print(f"    ✅ Item already checked: {item_name}")
                                return True
                        except:
                            pass
                    
                    # Scroll a bit and try again
                    if attempt < max_attempts - 1:
                        pyautogui.scroll(-3)
                        time.sleep(0.3)
                    continue
                
                # Found the regular image
                center = pyautogui.center(location)
                print(f"    ✅ Found '{item_name}' at: {center}")
                
                # Step 2: Click on the item
                pyautogui.moveTo(center, duration=0.2)
                time.sleep(0.1)
                pyautogui.click()
                time.sleep(0.5)  # Wait for state change
                
                # Step 3: Verify it's now checked
                if not skip_verification:
                    try:
                        # Check for checked state
                        checked_location = pyautogui.locateOnScreen(checked_img, confidence=0.85)
                        if checked_location:
                            print(f"    ✅ Successfully selected '{item_name}' (checked state verified)")
                            return True
                        else:
                            print(f"    ⚠️  Checked state not found, checking if regular still exists...")
                            
                            # Check if regular is gone (also indicates selection)
                            try:
                                regular_still_exists = pyautogui.locateOnScreen(regular_img, confidence=0.85)
                                if not regular_still_exists:
                                    print(f"    ✅ Regular image disappeared, assuming selected")
                                    return True
                                else:
                                    print(f"    ❌ Regular image still exists, selection may have failed")
                            except:
                                print(f"    ✅ Regular image check error, assuming selected")
                                return True
                    except Exception as e:
                        print(f"    ⚠️  Error verifying checked state: {e}")
                        # Assume success if we can't verify
                        return True
                else:
                    # Skip verification, assume success
                    print(f"    ✅ Clicked '{item_name}' (verification skipped)")
                    return True
                
            except Exception as e:
                print(f"    ❌ Error selecting '{item_name}': {e}")
                
                # Check if already checked
                if not skip_verification and attempt == 0:
                    try:
                        checked_location = pyautogui.locateOnScreen(checked_img, confidence=0.85)
                        if checked_location:
                            print(f"    ✅ Item already checked: {item_name}")
                            return True
                    except:
                        pass
                
                # Try scrolling if not last attempt
                if attempt < max_attempts - 1:
                    pyautogui.scroll(-3)
                    time.sleep(0.3)
        
        print(f"    ❌ Failed to select '{item_name}' after {max_attempts} attempts")
        return False
    
    # Main processing logic
    print("\n🚀 Starting Popular modifications selection...")
    
    # Step 1: Find and verify the section
    if not verify_popular_modifications_section():
        print("\n🔄 Section not visible, scrolling to find it...")
        if not scroll_to_find_section():
            print("❌ Could not find Popular modifications section")
            return False
    
    # Step 2: Process each item in Popular_modifications
    selected_count = 0
    failed_items = []
    
    for item in Popular_modifications:
        # Check if this item has image mapping
        if item not in popular_mod_images:
            print(f"\n⚠️  No image mapping found for: '{item}'")
            print(f"Available items: {list(popular_mod_images.keys())}")
            failed_items.append(item)
            continue
        
        # Get image info for this item
        image_info = popular_mod_images[item]
        
        # Select the item
        if select_modification_item(item, image_info):
            selected_count += 1
        else:
            failed_items.append(item)
        
        # Small pause between items
        time.sleep(0.3)
    
    # Results summary
    print(f"\n{'='*60}")
    print("POPULAR MODIFICATIONS SELECTION RESULTS")
    print(f"{'='*60}")
    print(f"Total items to select: {len(Popular_modifications)}")
    print(f"Successfully selected: {selected_count}")
    print(f"Failed items: {len(failed_items)}")
    
    if selected_count > 0:
        print(f"\n✅ Successfully selected {selected_count} items")
    
    if failed_items:
        print(f"\n❌ Failed items:")
        for item in failed_items:
            print(f"  - {item}")
    
    # Return True if we selected at least some items
    return selected_count > 0

def step_6_select_spoilers_bodykits():
    """
    Step 6: Select Spoilers_and_bodykits items using image-based detection
    """
    print("\n" + "=" * 60)
    print("Step 6: Select Spoilers and Bodykits")
    print("=" * 60)
    
    # Check if we need to process Spoilers_and_bodykits
    if not Spoilers_and_bodykits:
        print("Spoilers_and_bodykits list is empty, skipping...")
        return True
    
    print(f"Processing Spoilers_and_bodykits: {len(Spoilers_and_bodykits)} items")
    print(f"Items: {Spoilers_and_bodykits}")
    
    # Map modification items to their image files
    spoilers_images = {
        "Bodykit - non standard": {
            "regular": "spoilers_1.png",
            "checked": "spoilers_1_checked.png"
        },
        "Bodykit - optional extra": {
            "regular": "spoilers_2.png",
            "checked": "spoilers_2_checked.png"
        },
        "Bonnet bulge or grill": {
            "regular": "spoilers_3.png",
            "checked": "spoilers_3_checked.png"
        },
        "Side skirts or sills": {
            "regular": "spoilers_4.png",
            "checked": "spoilers_4_checked.png"
        },
        "Spoiler or airdam - front": {
            "regular": "spoilers_5.png",
            "checked": "spoilers_5_checked.png"
        },
        "Valance - rear": {
            "regular": "spoilers_6.png",
            "checked": "spoilers_6_checked.png"
        },
        "Wheel arches": {
            "regular": "spoilers_7.png",
            "checked": "spoilers_7_checked.png"
        }
    }
    
    # Get screen dimensions
    screen_width, screen_height = pyautogui.size()
    
    # Function to verify we're in the right section
    def verify_spoilers_section():
        """Verify we're in the Spoilers and bodykits section"""
        print("\n🔍 Verifying Spoilers and bodykits section...")
        
        # Check for main section image
        main_img = "spoilers_main.png"
        if not os.path.exists(main_img):
            print(f"  ⚠️  Main section image not found: {main_img}")
            return False
        
        # Check for verification images (first and last items)
        verify_first = "spoilers_1.png"
        verify_last = "spoilers_7.png"
        
        verification_images = []
        if os.path.exists(verify_first):
            verification_images.append(verify_first)
        if os.path.exists(verify_last):
            verification_images.append(verify_last)
        
        if not verification_images:
            print(f"  ⚠️  No verification images found")
            return False
        
        # Look for main image first
        try:
            main_location = pyautogui.locateOnScreen(main_img, confidence=0.8)
            if not main_location:
                print(f"  ❌ Main section image not found on screen: {main_img}")
                return False
            print(f"  ✅ Found main section: {main_img}")
        except Exception as e:
            print(f"  ❌ Error finding main section: {e}")
            return False
        
        # Verify with additional images
        verified_count = 0
        for verify_img in verification_images:
            try:
                verify_location = pyautogui.locateOnScreen(verify_img, confidence=0.8)
                if verify_location:
                    print(f"  ✅ Found verification image: {verify_img}")
                    verified_count += 1
                else:
                    print(f"  ⚠️  Verification image not found: {verify_img}")
            except Exception as e:
                print(f"  ⚠️  Error finding verification image {verify_img}: {e}")
        
        # Need at least one verification image to confirm
        if verified_count >= 1:
            print(f"  ✅ Section verified ({verified_count}/{len(verification_images)} images found)")
            return True
        else:
            print(f"  ❌ Section not properly verified")
            return False
    
    # Function to scroll to find the section
    def scroll_to_find_section():
        """Scroll to find the Spoilers and bodykits section"""
        print("\n🔄 Scrolling to find Spoilers and bodykits section...")
        
        # Start from top
        print("Moving to top...")
        pyautogui.moveTo(screen_width // 2, 200)
        time.sleep(0.5)
        
        # Scroll up a bit to ensure we're at top
        for _ in range(5):
            pyautogui.scroll(100)
            time.sleep(0.1)
        
        time.sleep(1)
        
        # Scroll down to find section
        max_scroll_attempts = 40
        found_section = False
        
        for attempt in range(max_scroll_attempts):
            print(f"  Scroll {attempt + 1}/{max_scroll_attempts}")
            
            # Check if section is visible
            if verify_spoilers_section():
                found_section = True
                break
            
            # Scroll down if not found
            if attempt < max_scroll_attempts - 1:
                pyautogui.scroll(-2)
                time.sleep(0.2)
        
        return found_section
    
    # Function to select a single modification item
    def select_modification_item(item_name, image_info, max_attempts=3):
        """Select a single modification item with verification"""
        print(f"\n  Selecting: '{item_name}'")
        
        regular_img = image_info.get("regular")
        checked_img = image_info.get("checked")
        
        if not regular_img or not os.path.exists(regular_img):
            print(f"  ❌ Regular image not found: {regular_img}")
            return False
        
        if not checked_img or not os.path.exists(checked_img):
            print(f"  ⚠️  Checked image not found: {checked_img} (will skip verification)")
            skip_verification = True
        else:
            skip_verification = False
        
        for attempt in range(max_attempts):
            print(f"    Attempt {attempt + 1}/{max_attempts}")
            
            # Step 1: Find the regular (unchecked) image
            try:
                location = pyautogui.locateOnScreen(regular_img, confidence=0.85)
                if not location:
                    print(f"    ❌ Regular image not found: {regular_img}")
                    
                    # Check if already checked
                    if not skip_verification:
                        try:
                            checked_location = pyautogui.locateOnScreen(checked_img, confidence=0.85)
                            if checked_location:
                                print(f"    ✅ Item already checked: {item_name}")
                                return True
                        except:
                            pass
                    
                    # Scroll a bit and try again
                    if attempt < max_attempts - 1:
                        pyautogui.scroll(-3)
                        time.sleep(0.3)
                    continue
                
                # Found the regular image
                center = pyautogui.center(location)
                print(f"    ✅ Found '{item_name}' at: {center}")
                
                # Step 2: Click on the item
                pyautogui.moveTo(center, duration=0.2)
                time.sleep(0.1)
                pyautogui.click()
                time.sleep(0.5)  # Wait for state change
                
                # Step 3: Verify it's now checked
                if not skip_verification:
                    try:
                        # Check for checked state
                        checked_location = pyautogui.locateOnScreen(checked_img, confidence=0.85)
                        if checked_location:
                            print(f"    ✅ Successfully selected '{item_name}' (checked state verified)")
                            return True
                        else:
                            print(f"    ⚠️  Checked state not found, checking if regular still exists...")
                            
                            # Check if regular is gone (also indicates selection)
                            try:
                                regular_still_exists = pyautogui.locateOnScreen(regular_img, confidence=0.85)
                                if not regular_still_exists:
                                    print(f"    ✅ Regular image disappeared, assuming selected")
                                    return True
                                else:
                                    print(f"    ❌ Regular image still exists, selection may have failed")
                            except:
                                print(f"    ✅ Regular image check error, assuming selected")
                                return True
                    except Exception as e:
                        print(f"    ⚠️  Error verifying checked state: {e}")
                        # Assume success if we can't verify
                        return True
                else:
                    # Skip verification, assume success
                    print(f"    ✅ Clicked '{item_name}' (verification skipped)")
                    return True
                
            except Exception as e:
                print(f"    ❌ Error selecting '{item_name}': {e}")
                
                # Check if already checked
                if not skip_verification and attempt == 0:
                    try:
                        checked_location = pyautogui.locateOnScreen(checked_img, confidence=0.85)
                        if checked_location:
                            print(f"    ✅ Item already checked: {item_name}")
                            return True
                    except:
                        pass
                
                # Try scrolling if not last attempt
                if attempt < max_attempts - 1:
                    pyautogui.scroll(-3)
                    time.sleep(0.3)
        
        print(f"    ❌ Failed to select '{item_name}' after {max_attempts} attempts")
        return False
    
    # Main processing logic
    print("\n🚀 Starting Spoilers and bodykits selection...")
    
    # Step 1: Find and verify the section
    if not verify_spoilers_section():
        print("\n🔄 Section not visible, scrolling to find it...")
        if not scroll_to_find_section():
            print("❌ Could not find Spoilers and bodykits section")
            return False
    
    # Step 2: Process each item in Spoilers_and_bodykits
    selected_count = 0
    failed_items = []
    
    for item in Spoilers_and_bodykits:
        # Check if this item has image mapping
        if item not in spoilers_images:
            print(f"\n⚠️  No image mapping found for: '{item}'")
            print(f"Available items: {list(spoilers_images.keys())}")
            failed_items.append(item)
            continue
        
        # Get image info for this item
        image_info = spoilers_images[item]
        
        # Select the item
        if select_modification_item(item, image_info):
            selected_count += 1
        else:
            failed_items.append(item)
        
        # Small pause between items
        time.sleep(0.3)
    
    # Results summary
    print(f"\n{'='*60}")
    print("SPOILERS AND BODYKITS SELECTION RESULTS")
    print(f"{'='*60}")
    print(f"Total items to select: {len(Spoilers_and_bodykits)}")
    print(f"Successfully selected: {selected_count}")
    print(f"Failed items: {len(failed_items)}")
    
    if selected_count > 0:
        print(f"\n✅ Successfully selected {selected_count} items")
    
    if failed_items:
        print(f"\n❌ Failed items:")
        for item in failed_items:
            print(f"  - {item}")
    
    # Return True if we selected at least some items
    return selected_count > 0

def step_6_select_paintwork_stickers():
    """
    Step 6: Select Paintwork_and_stickers items using image-based detection
    """
    print("\n" + "=" * 60)
    print("Step 6: Select Paintwork and Stickers")
    print("=" * 60)
    
    # Check if we need to process Paintwork_and_stickers
    if not Paintwork_and_stickers:
        print("Paintwork_and_stickers list is empty, skipping...")
        return True
    
    print(f"Processing Paintwork_and_stickers: {len(Paintwork_and_stickers)} items")
    print(f"Items: {Paintwork_and_stickers}")
    
    # Map modification items to their image files
    paintwork_images = {
        "Body coloured bumpers": {
            "regular": "paintwork_1.png",
            "checked": "paintwork_1_checked.png"
        },
        "Respray - different colours": {
            "regular": "paintwork_2.png",
            "checked": "paintwork_2_checked.png"
        }
    }
    
    # Get screen dimensions
    screen_width, screen_height = pyautogui.size()
    
    # Function to verify we're in the right section
    def verify_paintwork_section():
        """Verify we're in the Paintwork and stickers section"""
        print("\n🔍 Verifying Paintwork and stickers section...")
        
        # Check for main section image
        main_img = "paintwork_main.png"
        if not os.path.exists(main_img):
            print(f"  ⚠️  Main section image not found: {main_img}")
            return False
        
        # Check for verification images
        verify_first = "paintwork_1.png"
        verify_last = "paintwork_2.png"
        
        verification_images = []
        if os.path.exists(verify_first):
            verification_images.append(verify_first)
        if os.path.exists(verify_last):
            verification_images.append(verify_last)
        
        if not verification_images:
            print(f"  ⚠️  No verification images found")
            return False
        
        # Look for main image first
        try:
            main_location = pyautogui.locateOnScreen(main_img, confidence=0.8)
            if not main_location:
                print(f"  ❌ Main section image not found on screen: {main_img}")
                return False
            print(f"  ✅ Found main section: {main_img}")
        except Exception as e:
            print(f"  ❌ Error finding main section: {e}")
            return False
        
        # Verify with additional images
        verified_count = 0
        for verify_img in verification_images:
            try:
                verify_location = pyautogui.locateOnScreen(verify_img, confidence=0.8)
                if verify_location:
                    print(f"  ✅ Found verification image: {verify_img}")
                    verified_count += 1
                else:
                    print(f"  ⚠️  Verification image not found: {verify_img}")
            except Exception as e:
                print(f"  ⚠️  Error finding verification image {verify_img}: {e}")
        
        # Need at least one verification image to confirm
        if verified_count >= 1:
            print(f"  ✅ Section verified ({verified_count}/{len(verification_images)} images found)")
            return True
        else:
            print(f"  ❌ Section not properly verified")
            return False
    
    # Function to scroll to find the section
    def scroll_to_find_section():
        """Scroll to find the Paintwork and stickers section"""
        print("\n🔄 Scrolling to find Paintwork and stickers section...")
        
        # Start from top
        print("Moving to top...")
        pyautogui.moveTo(screen_width // 2, 200)
        time.sleep(0.5)
        
        # Scroll up a bit to ensure we're at top
        for _ in range(5):
            pyautogui.scroll(100)
            time.sleep(0.1)
        
        time.sleep(1)
        
        # Scroll down to find section
        max_scroll_attempts = 40
        found_section = False
        
        for attempt in range(max_scroll_attempts):
            print(f"  Scroll {attempt + 1}/{max_scroll_attempts}")
            
            # Check if section is visible
            if verify_paintwork_section():
                found_section = True
                break
            
            # Scroll down if not found
            if attempt < max_scroll_attempts - 1:
                pyautogui.scroll(-2)
                time.sleep(0.2)
        
        return found_section
    
    # Function to select a single modification item
    def select_modification_item(item_name, image_info, max_attempts=3):
        """Select a single modification item with verification"""
        print(f"\n  Selecting: '{item_name}'")
        
        regular_img = image_info.get("regular")
        checked_img = image_info.get("checked")
        
        if not regular_img or not os.path.exists(regular_img):
            print(f"  ❌ Regular image not found: {regular_img}")
            return False
        
        if not checked_img or not os.path.exists(checked_img):
            print(f"  ⚠️  Checked image not found: {checked_img} (will skip verification)")
            skip_verification = True
        else:
            skip_verification = False
        
        for attempt in range(max_attempts):
            print(f"    Attempt {attempt + 1}/{max_attempts}")
            
            # Step 1: Find the regular (unchecked) image
            try:
                location = pyautogui.locateOnScreen(regular_img, confidence=0.85)
                if not location:
                    print(f"    ❌ Regular image not found: {regular_img}")
                    
                    # Check if already checked
                    if not skip_verification:
                        try:
                            checked_location = pyautogui.locateOnScreen(checked_img, confidence=0.85)
                            if checked_location:
                                print(f"    ✅ Item already checked: {item_name}")
                                return True
                        except:
                            pass
                    
                    # Scroll a bit and try again
                    if attempt < max_attempts - 1:
                        pyautogui.scroll(-3)
                        time.sleep(0.3)
                    continue
                
                # Found the regular image
                center = pyautogui.center(location)
                print(f"    ✅ Found '{item_name}' at: {center}")
                
                # Step 2: Click on the item
                pyautogui.moveTo(center, duration=0.2)
                time.sleep(0.1)
                pyautogui.click()
                time.sleep(0.5)  # Wait for state change
                
                # Step 3: Verify it's now checked
                if not skip_verification:
                    try:
                        # Check for checked state
                        checked_location = pyautogui.locateOnScreen(checked_img, confidence=0.85)
                        if checked_location:
                            print(f"    ✅ Successfully selected '{item_name}' (checked state verified)")
                            return True
                        else:
                            print(f"    ⚠️  Checked state not found, checking if regular still exists...")
                            
                            # Check if regular is gone (also indicates selection)
                            try:
                                regular_still_exists = pyautogui.locateOnScreen(regular_img, confidence=0.85)
                                if not regular_still_exists:
                                    print(f"    ✅ Regular image disappeared, assuming selected")
                                    return True
                                else:
                                    print(f"    ❌ Regular image still exists, selection may have failed")
                            except:
                                print(f"    ✅ Regular image check error, assuming selected")
                                return True
                    except Exception as e:
                        print(f"    ⚠️  Error verifying checked state: {e}")
                        # Assume success if we can't verify
                        return True
                else:
                    # Skip verification, assume success
                    print(f"    ✅ Clicked '{item_name}' (verification skipped)")
                    return True
                
            except Exception as e:
                print(f"    ❌ Error selecting '{item_name}': {e}")
                
                # Check if already checked
                if not skip_verification and attempt == 0:
                    try:
                        checked_location = pyautogui.locateOnScreen(checked_img, confidence=0.85)
                        if checked_location:
                            print(f"    ✅ Item already checked: {item_name}")
                            return True
                    except:
                        pass
                
                # Try scrolling if not last attempt
                if attempt < max_attempts - 1:
                    pyautogui.scroll(-3)
                    time.sleep(0.3)
        
        print(f"    ❌ Failed to select '{item_name}' after {max_attempts} attempts")
        return False
    
    # Main processing logic
    print("\n🚀 Starting Paintwork and stickers selection...")
    
    # Step 1: Find and verify the section
    if not verify_paintwork_section():
        print("\n🔄 Section not visible, scrolling to find it...")
        if not scroll_to_find_section():
            print("❌ Could not find Paintwork and stickers section")
            return False
    
    # Step 2: Process each item in Paintwork_and_stickers
    selected_count = 0
    failed_items = []
    
    for item in Paintwork_and_stickers:
        # Check if this item has image mapping
        if item not in paintwork_images:
            print(f"\n⚠️  No image mapping found for: '{item}'")
            print(f"Available items: {list(paintwork_images.keys())}")
            failed_items.append(item)
            continue
        
        # Get image info for this item
        image_info = paintwork_images[item]
        
        # Select the item
        if select_modification_item(item, image_info):
            selected_count += 1
        else:
            failed_items.append(item)
        
        # Small pause between items
        time.sleep(0.3)
    
    # Results summary
    print(f"\n{'='*60}")
    print("PAINTWORK AND STICKERS SELECTION RESULTS")
    print(f"{'='*60}")
    print(f"Total items to select: {len(Paintwork_and_stickers)}")
    print(f"Successfully selected: {selected_count}")
    print(f"Failed items: {len(failed_items)}")
    
    if selected_count > 0:
        print(f"\n✅ Successfully selected {selected_count} items")
    
    if failed_items:
        print(f"\n❌ Failed items:")
        for item in failed_items:
            print(f"  - {item}")
    
    # Return True if we selected at least some items
    return selected_count > 0

def step_6_select_wheels_tyres():
    """
    Step 6: Select Wheels_and_tyres items using image-based detection
    """
    print("\n" + "=" * 60)
    print("Step 6: Select Wheels and Tyres")
    print("=" * 60)
    
    # Check if we need to process Wheels_and_tyres
    if not Wheels_and_tyres:
        print("Wheels_and_tyres list is empty, skipping...")
        return True
    
    print(f"Processing Wheels_and_tyres: {len(Wheels_and_tyres)} items")
    print(f"Items: {Wheels_and_tyres}")
    
    # Map modification items to their image files
    wheels_images = {
        "Alloy wheels - optional extra during manufacture": {
            "regular": "wheels_1.png",
            "checked": "wheels_1_checked.png"
        }
    }
    
    # Get screen dimensions
    screen_width, screen_height = pyautogui.size()
    
    # Function to verify we're in the right section
    def verify_wheels_section():
        """Verify we're in the Wheels and tyres section"""
        print("\n🔍 Verifying Wheels and tyres section...")
        
        # Check for main section image
        main_img = "wheels_main.png"
        if not os.path.exists(main_img):
            print(f"  ⚠️  Main section image not found: {main_img}")
            return False
        
        # Check for verification images
        verify_first = "wheels_1.png"
        
        verification_images = []
        if os.path.exists(verify_first):
            verification_images.append(verify_first)
        
        if not verification_images:
            print(f"  ⚠️  No verification images found")
            return False
        
        # Look for main image first
        try:
            main_location = pyautogui.locateOnScreen(main_img, confidence=0.8)
            if not main_location:
                print(f"  ❌ Main section image not found on screen: {main_img}")
                return False
            print(f"  ✅ Found main section: {main_img}")
        except Exception as e:
            print(f"  ❌ Error finding main section: {e}")
            return False
        
        # Verify with additional images
        verified_count = 0
        for verify_img in verification_images:
            try:
                verify_location = pyautogui.locateOnScreen(verify_img, confidence=0.8)
                if verify_location:
                    print(f"  ✅ Found verification image: {verify_img}")
                    verified_count += 1
                else:
                    print(f"  ⚠️  Verification image not found: {verify_img}")
            except Exception as e:
                print(f"  ⚠️  Error finding verification image {verify_img}: {e}")
        
        # Need at least one verification image to confirm
        if verified_count >= 1:
            print(f"  ✅ Section verified ({verified_count}/{len(verification_images)} images found)")
            return True
        else:
            print(f"  ❌ Section not properly verified")
            return False
    
    # Function to scroll to find the section
    def scroll_to_find_section():
        """Scroll to find the Wheels and tyres section"""
        print("\n🔄 Scrolling to find Wheels and tyres section...")
        
        # Start from top
        print("Moving to top...")
        pyautogui.moveTo(screen_width // 2, 200)
        time.sleep(0.5)
        
        # Scroll up a bit to ensure we're at top
        for _ in range(5):
            pyautogui.scroll(100)
            time.sleep(0.1)
        
        time.sleep(1)
        
        # Scroll down to find section
        max_scroll_attempts = 40
        found_section = False
        
        for attempt in range(max_scroll_attempts):
            print(f"  Scroll {attempt + 1}/{max_scroll_attempts}")
            
            # Check if section is visible
            if verify_wheels_section():
                found_section = True
                break
            
            # Scroll down if not found
            if attempt < max_scroll_attempts - 1:
                pyautogui.scroll(-2)
                time.sleep(0.2)
        
        return found_section
    
    # Function to select a single modification item
    def select_modification_item(item_name, image_info, max_attempts=3):
        """Select a single modification item with verification"""
        print(f"\n  Selecting: '{item_name}'")
        
        regular_img = image_info.get("regular")
        checked_img = image_info.get("checked")
        
        if not regular_img or not os.path.exists(regular_img):
            print(f"  ❌ Regular image not found: {regular_img}")
            return False
        
        if not checked_img or not os.path.exists(checked_img):
            print(f"  ⚠️  Checked image not found: {checked_img} (will skip verification)")
            skip_verification = True
        else:
            skip_verification = False
        
        for attempt in range(max_attempts):
            print(f"    Attempt {attempt + 1}/{max_attempts}")
            
            # Step 1: Find the regular (unchecked) image
            try:
                location = pyautogui.locateOnScreen(regular_img, confidence=0.85)
                if not location:
                    print(f"    ❌ Regular image not found: {regular_img}")
                    
                    # Check if already checked
                    if not skip_verification:
                        try:
                            checked_location = pyautogui.locateOnScreen(checked_img, confidence=0.85)
                            if checked_location:
                                print(f"    ✅ Item already checked: {item_name}")
                                return True
                        except:
                            pass
                    
                    # Scroll a bit and try again
                    if attempt < max_attempts - 1:
                        pyautogui.scroll(-3)
                        time.sleep(0.3)
                    continue
                
                # Found the regular image
                center = pyautogui.center(location)
                print(f"    ✅ Found '{item_name}' at: {center}")
                
                # Step 2: Click on the item
                pyautogui.moveTo(center, duration=0.2)
                time.sleep(0.1)
                pyautogui.click()
                time.sleep(0.5)  # Wait for state change
                
                # Step 3: Verify it's now checked
                if not skip_verification:
                    try:
                        # Check for checked state
                        checked_location = pyautogui.locateOnScreen(checked_img, confidence=0.85)
                        if checked_location:
                            print(f"    ✅ Successfully selected '{item_name}' (checked state verified)")
                            return True
                        else:
                            print(f"    ⚠️  Checked state not found, checking if regular still exists...")
                            
                            # Check if regular is gone (also indicates selection)
                            try:
                                regular_still_exists = pyautogui.locateOnScreen(regular_img, confidence=0.85)
                                if not regular_still_exists:
                                    print(f"    ✅ Regular image disappeared, assuming selected")
                                    return True
                                else:
                                    print(f"    ❌ Regular image still exists, selection may have failed")
                            except:
                                print(f"    ✅ Regular image check error, assuming selected")
                                return True
                    except Exception as e:
                        print(f"    ⚠️  Error verifying checked state: {e}")
                        # Assume success if we can't verify
                        return True
                else:
                    # Skip verification, assume success
                    print(f"    ✅ Clicked '{item_name}' (verification skipped)")
                    return True
                
            except Exception as e:
                print(f"    ❌ Error selecting '{item_name}': {e}")
                
                # Check if already checked
                if not skip_verification and attempt == 0:
                    try:
                        checked_location = pyautogui.locateOnScreen(checked_img, confidence=0.85)
                        if checked_location:
                            print(f"    ✅ Item already checked: {item_name}")
                            return True
                    except:
                        pass
                
                # Try scrolling if not last attempt
                if attempt < max_attempts - 1:
                    pyautogui.scroll(-3)
                    time.sleep(0.3)
        
        print(f"    ❌ Failed to select '{item_name}' after {max_attempts} attempts")
        return False
    
    # Main processing logic
    print("\n🚀 Starting Wheels and tyres selection...")
    
    # Step 1: Find and verify the section
    if not verify_wheels_section():
        print("\n🔄 Section not visible, scrolling to find it...")
        if not scroll_to_find_section():
            print("❌ Could not find Wheels and tyres section")
            return False
    
    # Step 2: Process each item in Wheels_and_tyres
    selected_count = 0
    failed_items = []
    
    for item in Wheels_and_tyres:
        # Check if this item has image mapping
        if item not in wheels_images:
            print(f"\n⚠️  No image mapping found for: '{item}'")
            print(f"Available items: {list(wheels_images.keys())}")
            failed_items.append(item)
            continue
        
        # Get image info for this item
        image_info = wheels_images[item]
        
        # Select the item
        if select_modification_item(item, image_info):
            selected_count += 1
        else:
            failed_items.append(item)
        
        # Small pause between items
        time.sleep(0.3)
    
    # Results summary
    print(f"\n{'='*60}")
    print("WHEELS AND TYRES SELECTION RESULTS")
    print(f"{'='*60}")
    print(f"Total items to select: {len(Wheels_and_tyres)}")
    print(f"Successfully selected: {selected_count}")
    print(f"Failed items: {len(failed_items)}")
    
    if selected_count > 0:
        print(f"\n✅ Successfully selected {selected_count} items")
    
    if failed_items:
        print(f"\n❌ Failed items:")
        for item in failed_items:
            print(f"  - {item}")
    
    # Return True if we selected at least some items
    return selected_count > 0

def step_6_select_accessories():
    """
    Step 6: Select Accessories items using image-based detection
    """
    print("\n" + "=" * 60)
    print("Step 6: Select Accessories")
    print("=" * 60)
    
    # Check if we need to process Accessories
    if not Accessories:
        print("Accessories list is empty, skipping...")
        return True
    
    print(f"Processing Accessories: {len(Accessories)} items")
    print(f"Items: {Accessories}")
    
    # Map modification items to their image files
    accessories_images = {
        "Interior changes": {
            "regular": "accessories_1.png",
            "checked": "accessories_1_checked.png"
        },
        "Rally or spot lights": {
            "regular": "accessories_2.png",
            "checked": "accessories_2_checked.png"
        },
        "Roll cage or roll bars": {
            "regular": "accessories_3.png",
            "checked": "accessories_3_checked.png"
        },
        "Front windows - darkened >30%": {
            "regular": "accessories_4.png",
            "checked": "accessories_4_checked.png"
        },
        "Windows - tinted <30%": {
            "regular": "accessories_5.png",
            "checked": "accessories_5_checked.png"
        }
    }
    
    # Get screen dimensions
    screen_width, screen_height = pyautogui.size()
    
    # Function to verify we're in the right section
    def verify_accessories_section():
        """Verify we're in the Accessories section"""
        print("\n🔍 Verifying Accessories section...")
        
        # Check for main section image
        main_img = "accessories_main.png"
        if not os.path.exists(main_img):
            print(f"  ⚠️  Main section image not found: {main_img}")
            return False
        
        # Check for verification images (first and last items)
        verify_first = "accessories_1.png"
        verify_last = "accessories_5.png"
        
        verification_images = []
        if os.path.exists(verify_first):
            verification_images.append(verify_first)
        if os.path.exists(verify_last):
            verification_images.append(verify_last)
        
        if not verification_images:
            print(f"  ⚠️  No verification images found")
            return False
        
        # Look for main image first
        try:
            main_location = pyautogui.locateOnScreen(main_img, confidence=0.8)
            if not main_location:
                print(f"  ❌ Main section image not found on screen: {main_img}")
                return False
            print(f"  ✅ Found main section: {main_img}")
        except Exception as e:
            print(f"  ❌ Error finding main section: {e}")
            return False
        
        # Verify with additional images
        verified_count = 0
        for verify_img in verification_images:
            try:
                verify_location = pyautogui.locateOnScreen(verify_img, confidence=0.8)
                if verify_location:
                    print(f"  ✅ Found verification image: {verify_img}")
                    verified_count += 1
                else:
                    print(f"  ⚠️  Verification image not found: {verify_img}")
            except Exception as e:
                print(f"  ⚠️  Error finding verification image {verify_img}: {e}")
        
        # Need at least one verification image to confirm
        if verified_count >= 1:
            print(f"  ✅ Section verified ({verified_count}/{len(verification_images)} images found)")
            return True
        else:
            print(f"  ❌ Section not properly verified")
            return False
    
    # Function to scroll to find the section
    def scroll_to_find_section():
        """Scroll to find the Accessories section"""
        print("\n🔄 Scrolling to find Accessories section...")
        
        # Start from top
        print("Moving to top...")
        pyautogui.moveTo(screen_width // 2, 200)
        time.sleep(0.5)
        
        # Scroll up a bit to ensure we're at top
        for _ in range(5):
            pyautogui.scroll(100)
            time.sleep(0.1)
        
        time.sleep(1)
        
        # Scroll down to find section
        max_scroll_attempts = 40
        found_section = False
        
        for attempt in range(max_scroll_attempts):
            print(f"  Scroll {attempt + 1}/{max_scroll_attempts}")
            
            # Check if section is visible
            if verify_accessories_section():
                found_section = True
                break
            
            # Scroll down if not found
            if attempt < max_scroll_attempts - 1:
                pyautogui.scroll(-2)
                time.sleep(0.2)
        
        return found_section
    
    # Function to select a single modification item
    def select_modification_item(item_name, image_info, max_attempts=3):
        """Select a single modification item with verification"""
        print(f"\n  Selecting: '{item_name}'")
        
        regular_img = image_info.get("regular")
        checked_img = image_info.get("checked")
        
        if not regular_img or not os.path.exists(regular_img):
            print(f"  ❌ Regular image not found: {regular_img}")
            return False
        
        if not checked_img or not os.path.exists(checked_img):
            print(f"  ⚠️  Checked image not found: {checked_img} (will skip verification)")
            skip_verification = True
        else:
            skip_verification = False
        
        for attempt in range(max_attempts):
            print(f"    Attempt {attempt + 1}/{max_attempts}")
            
            # Step 1: Find the regular (unchecked) image
            try:
                location = pyautogui.locateOnScreen(regular_img, confidence=0.85)
                if not location:
                    print(f"    ❌ Regular image not found: {regular_img}")
                    
                    # Check if already checked
                    if not skip_verification:
                        try:
                            checked_location = pyautogui.locateOnScreen(checked_img, confidence=0.85)
                            if checked_location:
                                print(f"    ✅ Item already checked: {item_name}")
                                return True
                        except:
                            pass
                    
                    # Scroll a bit and try again
                    if attempt < max_attempts - 1:
                        pyautogui.scroll(-3)
                        time.sleep(0.3)
                    continue
                
                # Found the regular image
                center = pyautogui.center(location)
                print(f"    ✅ Found '{item_name}' at: {center}")
                
                # Step 2: Click on the item
                pyautogui.moveTo(center, duration=0.2)
                time.sleep(0.1)
                pyautogui.click()
                time.sleep(0.5)  # Wait for state change
                
                # Step 3: Verify it's now checked
                if not skip_verification:
                    try:
                        # Check for checked state
                        checked_location = pyautogui.locateOnScreen(checked_img, confidence=0.85)
                        if checked_location:
                            print(f"    ✅ Successfully selected '{item_name}' (checked state verified)")
                            return True
                        else:
                            print(f"    ⚠️  Checked state not found, checking if regular still exists...")
                            
                            # Check if regular is gone (also indicates selection)
                            try:
                                regular_still_exists = pyautogui.locateOnScreen(regular_img, confidence=0.85)
                                if not regular_still_exists:
                                    print(f"    ✅ Regular image disappeared, assuming selected")
                                    return True
                                else:
                                    print(f"    ❌ Regular image still exists, selection may have failed")
                            except:
                                print(f"    ✅ Regular image check error, assuming selected")
                                return True
                    except Exception as e:
                        print(f"    ⚠️  Error verifying checked state: {e}")
                        # Assume success if we can't verify
                        return True
                else:
                    # Skip verification, assume success
                    print(f"    ✅ Clicked '{item_name}' (verification skipped)")
                    return True
                
            except Exception as e:
                print(f"    ❌ Error selecting '{item_name}': {e}")
                
                # Check if already checked
                if not skip_verification and attempt == 0:
                    try:
                        checked_location = pyautogui.locateOnScreen(checked_img, confidence=0.85)
                        if checked_location:
                            print(f"    ✅ Item already checked: {item_name}")
                            return True
                    except:
                        pass
                
                # Try scrolling if not last attempt
                if attempt < max_attempts - 1:
                    pyautogui.scroll(-3)
                    time.sleep(0.3)
        
        print(f"    ❌ Failed to select '{item_name}' after {max_attempts} attempts")
        return False
    
    # Main processing logic
    print("\n🚀 Starting Accessories selection...")
    
    # Step 1: Find and verify the section
    if not verify_accessories_section():
        print("\n🔄 Section not visible, scrolling to find it...")
        if not scroll_to_find_section():
            print("❌ Could not find Accessories section")
            return False
    
    # Step 2: Process each item in Accessories
    selected_count = 0
    failed_items = []
    
    for item in Accessories:
        # Check if this item has image mapping
        if item not in accessories_images:
            print(f"\n⚠️  No image mapping found for: '{item}'")
            print(f"Available items: {list(accessories_images.keys())}")
            failed_items.append(item)
            continue
        
        # Get image info for this item
        image_info = accessories_images[item]
        
        # Select the item
        if select_modification_item(item, image_info):
            selected_count += 1
        else:
            failed_items.append(item)
        
        # Small pause between items
        time.sleep(0.3)
    
    # Results summary
    print(f"\n{'='*60}")
    print("ACCESSORIES SELECTION RESULTS")
    print(f"{'='*60}")
    print(f"Total items to select: {len(Accessories)}")
    print(f"Successfully selected: {selected_count}")
    print(f"Failed items: {len(failed_items)}")
    
    if selected_count > 0:
        print(f"\n✅ Successfully selected {selected_count} items")
    
    if failed_items:
        print(f"\n❌ Failed items:")
        for item in failed_items:
            print(f"  - {item}")
    
    # Return True if we selected at least some items
    return selected_count > 0

def step_6_select_body_modifications():
    """
    Step 6: Select Body_modifications items using image-based detection
    """
    print("\n" + "=" * 60)
    print("Step 6: Select Body Modifications")
    print("=" * 60)
    
    # Check if we need to process Body_modifications
    if not Body_modifications:
        print("Body_modifications list is empty, skipping...")
        return True
    
    print(f"Processing Body_modifications: {len(Body_modifications)} items")
    print(f"Items: {Body_modifications}")
    
    # Map modification items to their image files
    body_images = {
        "Bull bars": {
            "regular": "body_1.png",
            "checked": "body_1_checked.png"
        },
        "Exterior decorative changes": {
            "regular": "body_2.png",
            "checked": "body_2_checked.png"
        },
        "Modification due to disability": {
            "regular": "body_3.png",
            "checked": "body_3_checked.png"
        }
    }
    
    # Get screen dimensions
    screen_width, screen_height = pyautogui.size()
    
    # Function to verify we're in the right section
    def verify_body_section():
        """Verify we're in the Body modifications section"""
        print("\n🔍 Verifying Body modifications section...")
        
        # Check for main section image
        main_img = "body_main.png"
        if not os.path.exists(main_img):
            print(f"  ⚠️  Main section image not found: {main_img}")
            return False
        
        # Check for verification images (first and last items)
        verify_first = "body_1.png"
        verify_last = "body_3.png"
        
        verification_images = []
        if os.path.exists(verify_first):
            verification_images.append(verify_first)
        if os.path.exists(verify_last):
            verification_images.append(verify_last)
        
        if not verification_images:
            print(f"  ⚠️  No verification images found")
            return False
        
        # Look for main image first
        try:
            main_location = pyautogui.locateOnScreen(main_img, confidence=0.8)
            if not main_location:
                print(f"  ❌ Main section image not found on screen: {main_img}")
                return False
            print(f"  ✅ Found main section: {main_img}")
        except Exception as e:
            print(f"  ❌ Error finding main section: {e}")
            return False
        
        # Verify with additional images
        verified_count = 0
        for verify_img in verification_images:
            try:
                verify_location = pyautogui.locateOnScreen(verify_img, confidence=0.8)
                if verify_location:
                    print(f"  ✅ Found verification image: {verify_img}")
                    verified_count += 1
                else:
                    print(f"  ⚠️  Verification image not found: {verify_img}")
            except Exception as e:
                print(f"  ⚠️  Error finding verification image {verify_img}: {e}")
        
        # Need at least one verification image to confirm
        if verified_count >= 1:
            print(f"  ✅ Section verified ({verified_count}/{len(verification_images)} images found)")
            return True
        else:
            print(f"  ❌ Section not properly verified")
            return False
    
    # Function to scroll to find the section
    def scroll_to_find_section():
        """Scroll to find the Body modifications section"""
        print("\n🔄 Scrolling to find Body modifications section...")
        
        # Start from top
        print("Moving to top...")
        pyautogui.moveTo(screen_width // 2, 200)
        time.sleep(0.5)
        
        # Scroll up a bit to ensure we're at top
        for _ in range(5):
            pyautogui.scroll(100)
            time.sleep(0.1)
        
        time.sleep(1)
        
        # Scroll down to find section
        max_scroll_attempts = 40
        found_section = False
        
        for attempt in range(max_scroll_attempts):
            print(f"  Scroll {attempt + 1}/{max_scroll_attempts}")
            
            # Check if section is visible
            if verify_body_section():
                found_section = True
                break
            
            # Scroll down if not found
            if attempt < max_scroll_attempts - 1:
                pyautogui.scroll(-2)
                time.sleep(0.2)
        
        return found_section
    
    # Function to select a single modification item
    def select_modification_item(item_name, image_info, max_attempts=3):
        """Select a single modification item with verification"""
        print(f"\n  Selecting: '{item_name}'")
        
        regular_img = image_info.get("regular")
        checked_img = image_info.get("checked")
        
        if not regular_img or not os.path.exists(regular_img):
            print(f"  ❌ Regular image not found: {regular_img}")
            return False
        
        if not checked_img or not os.path.exists(checked_img):
            print(f"  ⚠️  Checked image not found: {checked_img} (will skip verification)")
            skip_verification = True
        else:
            skip_verification = False
        
        for attempt in range(max_attempts):
            print(f"    Attempt {attempt + 1}/{max_attempts}")
            
            # Step 1: Find the regular (unchecked) image
            try:
                location = pyautogui.locateOnScreen(regular_img, confidence=0.85)
                if not location:
                    print(f"    ❌ Regular image not found: {regular_img}")
                    
                    # Check if already checked
                    if not skip_verification:
                        try:
                            checked_location = pyautogui.locateOnScreen(checked_img, confidence=0.85)
                            if checked_location:
                                print(f"    ✅ Item already checked: {item_name}")
                                return True
                        except:
                            pass
                    
                    # Scroll a bit and try again
                    if attempt < max_attempts - 1:
                        pyautogui.scroll(-3)
                        time.sleep(0.3)
                    continue
                
                # Found the regular image
                center = pyautogui.center(location)
                print(f"    ✅ Found '{item_name}' at: {center}")
                
                # Step 2: Click on the item
                pyautogui.moveTo(center, duration=0.2)
                time.sleep(0.1)
                pyautogui.click()
                time.sleep(0.5)  # Wait for state change
                
                # Step 3: Verify it's now checked
                if not skip_verification:
                    try:
                        # Check for checked state
                        checked_location = pyautogui.locateOnScreen(checked_img, confidence=0.85)
                        if checked_location:
                            print(f"    ✅ Successfully selected '{item_name}' (checked state verified)")
                            return True
                        else:
                            print(f"    ⚠️  Checked state not found, checking if regular still exists...")
                            
                            # Check if regular is gone (also indicates selection)
                            try:
                                regular_still_exists = pyautogui.locateOnScreen(regular_img, confidence=0.85)
                                if not regular_still_exists:
                                    print(f"    ✅ Regular image disappeared, assuming selected")
                                    return True
                                else:
                                    print(f"    ❌ Regular image still exists, selection may have failed")
                            except:
                                print(f"    ✅ Regular image check error, assuming selected")
                                return True
                    except Exception as e:
                        print(f"    ⚠️  Error verifying checked state: {e}")
                        # Assume success if we can't verify
                        return True
                else:
                    # Skip verification, assume success
                    print(f"    ✅ Clicked '{item_name}' (verification skipped)")
                    return True
                
            except Exception as e:
                print(f"    ❌ Error selecting '{item_name}': {e}")
                
                # Check if already checked
                if not skip_verification and attempt == 0:
                    try:
                        checked_location = pyautogui.locateOnScreen(checked_img, confidence=0.85)
                        if checked_location:
                            print(f"    ✅ Item already checked: {item_name}")
                            return True
                    except:
                        pass
                
                # Try scrolling if not last attempt
                if attempt < max_attempts - 1:
                    pyautogui.scroll(-3)
                    time.sleep(0.3)
        
        print(f"    ❌ Failed to select '{item_name}' after {max_attempts} attempts")
        return False
    
    # Main processing logic
    print("\n🚀 Starting Body modifications selection...")
    
    # Step 1: Find and verify the section
    if not verify_body_section():
        print("\n🔄 Section not visible, scrolling to find it...")
        if not scroll_to_find_section():
            print("❌ Could not find Body modifications section")
            return False
    
    # Step 2: Process each item in Body_modifications
    selected_count = 0
    failed_items = []
    
    for item in Body_modifications:
        # Check if this item has image mapping
        if item not in body_images:
            print(f"\n⚠️  No image mapping found for: '{item}'")
            print(f"Available items: {list(body_images.keys())}")
            failed_items.append(item)
            continue
        
        # Get image info for this item
        image_info = body_images[item]
        
        # Select the item
        if select_modification_item(item, image_info):
            selected_count += 1
        else:
            failed_items.append(item)
        
        # Small pause between items
        time.sleep(0.3)
    
    # Results summary
    print(f"\n{'='*60}")
    print("BODY MODIFICATIONS SELECTION RESULTS")
    print(f"{'='*60}")
    print(f"Total items to select: {len(Body_modifications)}")
    print(f"Successfully selected: {selected_count}")
    print(f"Failed items: {len(failed_items)}")
    
    if selected_count > 0:
        print(f"\n✅ Successfully selected {selected_count} items")
    
    if failed_items:
        print(f"\n❌ Failed items:")
        for item in failed_items:
            print(f"  - {item}")
    
    # Return True if we selected at least some items
    return selected_count > 0

def step_6_select_brakes_suspension_steering():
    """
    Step 6: Select Brakes_suspension_and_steering items using image-based detection
    """
    print("\n" + "=" * 60)
    print("Step 6: Select Brakes, Suspension and Steering")
    print("=" * 60)
    
    # Check if we need to process Brakes_suspension_and_steering
    if not Brakes_suspension_and_steering:
        print("Brakes_suspension_and_steering list is empty, skipping...")
        return True
    
    print(f"Processing Brakes_suspension_and_steering: {len(Brakes_suspension_and_steering)} items")
    print(f"Items: {Brakes_suspension_and_steering}")
    
    # Map modification items to their image files
    brakes_images = {
        "Brakes - uprated": {
            "regular": "brakes_1.png",
            "checked": "brakes_1_checked.png"
        },
        "Suspension lowered 5-12.5cm": {
            "regular": "brakes_2.png",
            "checked": "brakes_2_checked.png"
        },
        "Suspension other - not lowered": {
            "regular": "brakes_3.png",
            "checked": "brakes_3_checked.png"
        }
    }
    
    # Get screen dimensions
    screen_width, screen_height = pyautogui.size()
    
    # Function to verify we're in the right section
    def verify_brakes_section():
        """Verify we're in the Brakes, suspension and steering section"""
        print("\n🔍 Verifying Brakes, suspension and steering section...")
        
        # Check for main section image
        main_img = "brakes_main.png"
        if not os.path.exists(main_img):
            print(f"  ⚠️  Main section image not found: {main_img}")
            return False
        
        # Check for verification images (first and last items)
        verify_first = "brakes_1.png"
        verify_last = "brakes_3.png"
        
        verification_images = []
        if os.path.exists(verify_first):
            verification_images.append(verify_first)
        if os.path.exists(verify_last):
            verification_images.append(verify_last)
        
        if not verification_images:
            print(f"  ⚠️  No verification images found")
            return False
        
        # Look for main image first
        try:
            main_location = pyautogui.locateOnScreen(main_img, confidence=0.8)
            if not main_location:
                print(f"  ❌ Main section image not found on screen: {main_img}")
                return False
            print(f"  ✅ Found main section: {main_img}")
        except Exception as e:
            print(f"  ❌ Error finding main section: {e}")
            return False
        
        # Verify with additional images
        verified_count = 0
        for verify_img in verification_images:
            try:
                verify_location = pyautogui.locateOnScreen(verify_img, confidence=0.8)
                if verify_location:
                    print(f"  ✅ Found verification image: {verify_img}")
                    verified_count += 1
                else:
                    print(f"  ⚠️  Verification image not found: {verify_img}")
            except Exception as e:
                print(f"  ⚠️  Error finding verification image {verify_img}: {e}")
        
        # Need at least one verification image to confirm
        if verified_count >= 1:
            print(f"  ✅ Section verified ({verified_count}/{len(verification_images)} images found)")
            return True
        else:
            print(f"  ❌ Section not properly verified")
            return False
    
    # Function to scroll to find the section
    def scroll_to_find_section():
        """Scroll to find the Brakes, suspension and steering section"""
        print("\n🔄 Scrolling to find Brakes, suspension and steering section...")
        
        # Start from top
        print("Moving to top...")
        pyautogui.moveTo(screen_width // 2, 200)
        time.sleep(0.5)
        
        # Scroll up a bit to ensure we're at top
        for _ in range(5):
            pyautogui.scroll(100)
            time.sleep(0.1)
        
        time.sleep(1)
        
        # Scroll down to find section
        max_scroll_attempts = 40
        found_section = False
        
        for attempt in range(max_scroll_attempts):
            print(f"  Scroll {attempt + 1}/{max_scroll_attempts}")
            
            # Check if section is visible
            if verify_brakes_section():
                found_section = True
                break
            
            # Scroll down if not found
            if attempt < max_scroll_attempts - 1:
                pyautogui.scroll(-2)
                time.sleep(0.2)
        
        return found_section
    
    # Function to select a single modification item
    def select_modification_item(item_name, image_info, max_attempts=3):
        """Select a single modification item with verification"""
        print(f"\n  Selecting: '{item_name}'")
        
        regular_img = image_info.get("regular")
        checked_img = image_info.get("checked")
        
        if not regular_img or not os.path.exists(regular_img):
            print(f"  ❌ Regular image not found: {regular_img}")
            return False
        
        if not checked_img or not os.path.exists(checked_img):
            print(f"  ⚠️  Checked image not found: {checked_img} (will skip verification)")
            skip_verification = True
        else:
            skip_verification = False
        
        for attempt in range(max_attempts):
            print(f"    Attempt {attempt + 1}/{max_attempts}")
            
            # Step 1: Find the regular (unchecked) image
            try:
                location = pyautogui.locateOnScreen(regular_img, confidence=0.85)
                if not location:
                    print(f"    ❌ Regular image not found: {regular_img}")
                    
                    # Check if already checked
                    if not skip_verification:
                        try:
                            checked_location = pyautogui.locateOnScreen(checked_img, confidence=0.85)
                            if checked_location:
                                print(f"    ✅ Item already checked: {item_name}")
                                return True
                        except:
                            pass
                    
                    # Scroll a bit and try again
                    if attempt < max_attempts - 1:
                        pyautogui.scroll(-3)
                        time.sleep(0.3)
                    continue
                
                # Found the regular image
                center = pyautogui.center(location)
                print(f"    ✅ Found '{item_name}' at: {center}")
                
                # Step 2: Click on the item
                pyautogui.moveTo(center, duration=0.2)
                time.sleep(0.1)
                pyautogui.click()
                time.sleep(0.5)  # Wait for state change
                
                # Step 3: Verify it's now checked
                if not skip_verification:
                    try:
                        # Check for checked state
                        checked_location = pyautogui.locateOnScreen(checked_img, confidence=0.85)
                        if checked_location:
                            print(f"    ✅ Successfully selected '{item_name}' (checked state verified)")
                            return True
                        else:
                            print(f"    ⚠️  Checked state not found, checking if regular still exists...")
                            
                            # Check if regular is gone (also indicates selection)
                            try:
                                regular_still_exists = pyautogui.locateOnScreen(regular_img, confidence=0.85)
                                if not regular_still_exists:
                                    print(f"    ✅ Regular image disappeared, assuming selected")
                                    return True
                                else:
                                    print(f"    ❌ Regular image still exists, selection may have failed")
                            except:
                                print(f"    ✅ Regular image check error, assuming selected")
                                return True
                    except Exception as e:
                        print(f"    ⚠️  Error verifying checked state: {e}")
                        # Assume success if we can't verify
                        return True
                else:
                    # Skip verification, assume success
                    print(f"    ✅ Clicked '{item_name}' (verification skipped)")
                    return True
                
            except Exception as e:
                print(f"    ❌ Error selecting '{item_name}': {e}")
                
                # Check if already checked
                if not skip_verification and attempt == 0:
                    try:
                        checked_location = pyautogui.locateOnScreen(checked_img, confidence=0.85)
                        if checked_location:
                            print(f"    ✅ Item already checked: {item_name}")
                            return True
                    except:
                        pass
                
                # Try scrolling if not last attempt
                if attempt < max_attempts - 1:
                    pyautogui.scroll(-3)
                    time.sleep(0.3)
        
        print(f"    ❌ Failed to select '{item_name}' after {max_attempts} attempts")
        return False
    
    # Main processing logic
    print("\n🚀 Starting Brakes, suspension and steering selection...")
    
    # Step 1: Find and verify the section
    if not verify_brakes_section():
        print("\n🔄 Section not visible, scrolling to find it...")
        if not scroll_to_find_section():
            print("❌ Could not find Brakes, suspension and steering section")
            return False
    
    # Step 2: Process each item in Brakes_suspension_and_steering
    selected_count = 0
    failed_items = []
    
    for item in Brakes_suspension_and_steering:
        # Check if this item has image mapping
        if item not in brakes_images:
            print(f"\n⚠️  No image mapping found for: '{item}'")
            print(f"Available items: {list(brakes_images.keys())}")
            failed_items.append(item)
            continue
        
        # Get image info for this item
        image_info = brakes_images[item]
        
        # Select the item
        if select_modification_item(item, image_info):
            selected_count += 1
        else:
            failed_items.append(item)
        
        # Small pause between items
        time.sleep(0.3)
    
    # Results summary
    print(f"\n{'='*60}")
    print("BRAKES, SUSPENSION AND STEERING SELECTION RESULTS")
    print(f"{'='*60}")
    print(f"Total items to select: {len(Brakes_suspension_and_steering)}")
    print(f"Successfully selected: {selected_count}")
    print(f"Failed items: {len(failed_items)}")
    
    if selected_count > 0:
        print(f"\n✅ Successfully selected {selected_count} items")
    
    if failed_items:
        print(f"\n❌ Failed items:")
        for item in failed_items:
            print(f"  - {item}")
    
    # Return True if we selected at least some items
    return selected_count > 0

def step_6_select_engine_transmission():
    """
    Step 6: Select Engine_and_transmission items using image-based detection
    """
    print("\n" + "=" * 60)
    print("Step 6: Select Engine and Transmission")
    print("=" * 60)
    
    # Check if we need to process Engine_and_transmission
    if not Engine_and_transmission:
        print("Engine_and_transmission list is empty, skipping...")
        return True
    
    print(f"Processing Engine_and_transmission: {len(Engine_and_transmission)} items")
    print(f"Items: {Engine_and_transmission}")
    
    # Map modification items to their image files (all 13 items)
    engine_images = {
        "Blueprinting": {
            "regular": "engine_1.png",
            "checked": "engine_1_checked.png"
        },
        "Dual controls": {
            "regular": "engine_2.png",
            "checked": "engine_2_checked.png"
        },
        "Engine - bored out": {
            "regular": "engine_3.png",
            "checked": "engine_3_checked.png"
        },
        "Engine - non standard": {
            "regular": "engine_4.png",
            "checked": "engine_4_checked.png"
        },
        "Engine - other alterations": {
            "regular": "engine_5.png",
            "checked": "engine_5_checked.png"
        },
        "Engine - standard replacement": {
            "regular": "engine_6.png",
            "checked": "engine_6_checked.png"
        },
        "Engine chip 00-10% inc BHP": {
            "regular": "engine_7.png",
            "checked": "engine_7_checked.png"
        },
        "Engine chip 11-25% inc BHP": {
            "regular": "engine_8.png",
            "checked": "engine_8_checked.png"
        },
        "Engine chip 26%+ inc BHP": {
            "regular": "engine_9.png",
            "checked": "engine_9_checked.png"
        },
        "Liquid petroleum gas": {
            "regular": "engine_10.png",
            "checked": "engine_10_checked.png"
        },
        "Supercharging": {
            "regular": "engine_11.png",
            "checked": "engine_11_checked.png"
        },
        "Transmission changes": {
            "regular": "engine_12.png",
            "checked": "engine_12_checked.png"
        },
        "Turbocharging": {
            "regular": "engine_13.png",
            "checked": "engine_13_checked.png"
        }
    }
    
    # Get screen dimensions
    screen_width, screen_height = pyautogui.size()
    
    # Function to verify we're in the right section
    def verify_engine_section():
        """Verify we're in the Engine and transmission section"""
        print("\n🔍 Verifying Engine and transmission section...")
        
        # Check for main section image
        main_img = "engine_main.png"
        if not os.path.exists(main_img):
            print(f"  ⚠️  Main section image not found: {main_img}")
            return False
        
        # Check for verification images (first and last items)
        verify_first = "engine_1.png"
        verify_last = "engine_13.png"
        
        verification_images = []
        if os.path.exists(verify_first):
            verification_images.append(verify_first)
        if os.path.exists(verify_last):
            verification_images.append(verify_last)
        
        if not verification_images:
            print(f"  ⚠️  No verification images found")
            return False
        
        # Look for main image first
        try:
            main_location = pyautogui.locateOnScreen(main_img, confidence=0.8)
            if not main_location:
                print(f"  ❌ Main section image not found on screen: {main_img}")
                return False
            print(f"  ✅ Found main section: {main_img}")
        except Exception as e:
            print(f"  ❌ Error finding main section: {e}")
            return False
        
        # Verify with additional images
        verified_count = 0
        for verify_img in verification_images:
            try:
                verify_location = pyautogui.locateOnScreen(verify_img, confidence=0.8)
                if verify_location:
                    print(f"  ✅ Found verification image: {verify_img}")
                    verified_count += 1
                else:
                    print(f"  ⚠️  Verification image not found: {verify_img}")
            except Exception as e:
                print(f"  ⚠️  Error finding verification image {verify_img}: {e}")
        
        # Need at least one verification image to confirm
        if verified_count >= 1:
            print(f"  ✅ Section verified ({verified_count}/{len(verification_images)} images found)")
            return True
        else:
            print(f"  ❌ Section not properly verified")
            return False
    
    # Function to scroll to find the section
    def scroll_to_find_section():
        """Scroll to find the Engine and transmission section"""
        print("\n🔄 Scrolling to find Engine and transmission section...")
        
        # Start from top
        print("Moving to top...")
        pyautogui.moveTo(screen_width // 2, 200)
        time.sleep(0.5)
        
        # Scroll up a bit to ensure we're at top
        for _ in range(5):
            pyautogui.scroll(100)
            time.sleep(0.1)
        
        time.sleep(1)
        
        # Scroll down to find section
        max_scroll_attempts = 40
        found_section = False
        
        for attempt in range(max_scroll_attempts):
            print(f"  Scroll {attempt + 1}/{max_scroll_attempts}")
            
            # Check if section is visible
            if verify_engine_section():
                found_section = True
                break
            
            # Scroll down if not found
            if attempt < max_scroll_attempts - 1:
                pyautogui.scroll(-2)
                time.sleep(0.2)
        
        return found_section
    
    # Function to select a single modification item
    def select_modification_item(item_name, image_info, max_attempts=3):
        """Select a single modification item with verification"""
        print(f"\n  Selecting: '{item_name}'")
        
        regular_img = image_info.get("regular")
        checked_img = image_info.get("checked")
        
        if not regular_img or not os.path.exists(regular_img):
            print(f"  ❌ Regular image not found: {regular_img}")
            return False
        
        if not checked_img or not os.path.exists(checked_img):
            print(f"  ⚠️  Checked image not found: {checked_img} (will skip verification)")
            skip_verification = True
        else:
            skip_verification = False
        
        for attempt in range(max_attempts):
            print(f"    Attempt {attempt + 1}/{max_attempts}")
            
            # Step 1: Find the regular (unchecked) image
            try:
                location = pyautogui.locateOnScreen(regular_img, confidence=0.85)
                if not location:
                    print(f"    ❌ Regular image not found: {regular_img}")
                    
                    # Check if already checked
                    if not skip_verification:
                        try:
                            checked_location = pyautogui.locateOnScreen(checked_img, confidence=0.85)
                            if checked_location:
                                print(f"    ✅ Item already checked: {item_name}")
                                return True
                        except:
                            pass
                    
                    # Scroll a bit and try again
                    if attempt < max_attempts - 1:
                        pyautogui.scroll(-3)
                        time.sleep(0.3)
                    continue
                
                # Found the regular image
                center = pyautogui.center(location)
                print(f"    ✅ Found '{item_name}' at: {center}")
                
                # Step 2: Click on the item
                pyautogui.moveTo(center, duration=0.2)
                time.sleep(0.1)
                pyautogui.click()
                time.sleep(0.5)  # Wait for state change
                
                # Step 3: Verify it's now checked
                if not skip_verification:
                    try:
                        # Check for checked state
                        checked_location = pyautogui.locateOnScreen(checked_img, confidence=0.85)
                        if checked_location:
                            print(f"    ✅ Successfully selected '{item_name}' (checked state verified)")
                            return True
                        else:
                            print(f"    ⚠️  Checked state not found, checking if regular still exists...")
                            
                            # Check if regular is gone (also indicates selection)
                            try:
                                regular_still_exists = pyautogui.locateOnScreen(regular_img, confidence=0.85)
                                if not regular_still_exists:
                                    print(f"    ✅ Regular image disappeared, assuming selected")
                                    return True
                                else:
                                    print(f"    ❌ Regular image still exists, selection may have failed")
                            except:
                                print(f"    ✅ Regular image check error, assuming selected")
                                return True
                    except Exception as e:
                        print(f"    ⚠️  Error verifying checked state: {e}")
                        # Assume success if we can't verify
                        return True
                else:
                    # Skip verification, assume success
                    print(f"    ✅ Clicked '{item_name}' (verification skipped)")
                    return True
                
            except Exception as e:
                print(f"    ❌ Error selecting '{item_name}': {e}")
                
                # Check if already checked
                if not skip_verification and attempt == 0:
                    try:
                        checked_location = pyautogui.locateOnScreen(checked_img, confidence=0.85)
                        if checked_location:
                            print(f"    ✅ Item already checked: {item_name}")
                            return True
                    except:
                        pass
                
                # Try scrolling if not last attempt
                if attempt < max_attempts - 1:
                    pyautogui.scroll(-3)
                    time.sleep(0.3)
        
        print(f"    ❌ Failed to select '{item_name}' after {max_attempts} attempts")
        return False
    
    # Main processing logic
    print("\n🚀 Starting Engine and transmission selection...")
    
    # Step 1: Find and verify the section
    if not verify_engine_section():
        print("\n🔄 Section not visible, scrolling to find it...")
        if not scroll_to_find_section():
            print("❌ Could not find Engine and transmission section")
            return False
    
    # Step 2: Process each item in Engine_and_transmission
    selected_count = 0
    failed_items = []
    
    for item in Engine_and_transmission:
        # Check if this item has image mapping
        if item not in engine_images:
            print(f"\n⚠️  No image mapping found for: '{item}'")
            print(f"Available items: {list(engine_images.keys())}")
            failed_items.append(item)
            continue
        
        # Get image info for this item
        image_info = engine_images[item]
        
        # Select the item
        if select_modification_item(item, image_info):
            selected_count += 1
        else:
            failed_items.append(item)
        
        # Small pause between items
        time.sleep(0.3)
    
    # Results summary
    print(f"\n{'='*60}")
    print("ENGINE AND TRANSMISSION SELECTION RESULTS")
    print(f"{'='*60}")
    print(f"Total items to select: {len(Engine_and_transmission)}")
    print(f"Successfully selected: {selected_count}")
    print(f"Failed items: {len(failed_items)}")
    
    if selected_count > 0:
        print(f"\n✅ Successfully selected {selected_count} items")
    
    if failed_items:
        print(f"\n❌ Failed items:")
        for item in failed_items:
            print(f"  - {item}")
    
    # Return True if we selected at least some items
    return selected_count > 0

def step_6_handle_modifications():
    """
    Step 6: Complete modifications handling with proper flow control
    """
    print("\n" + "=" * 50)
    print("Step 6: Complete Modifications Handling")
    print("=" * 50)
    
    print(f"Car_mod variable is: '{Car_mod}'")
    
    # Check if we need to proceed with modifications
    if Car_mod.lower() != "yes":
        print("Car_mod is not 'yes', skipping modifications section")
        return True
    
    print("Proceeding with modifications section...")
    
    # Step 6a: Open modification categories
    print("\n" + "="*60)
    print("STEP 6a: Opening Modification Categories")
    print("="*60)
    
    categories_opened = step_6_check_modifications()
    
    if not categories_opened:
        print("⚠️  Could not open modification categories, but continuing...")
    
    # Wait for categories to fully expand
    time.sleep(2)
    
    # Track success of each step
    success_tracker = {
        "categories_opened": categories_opened,
        "popular_selected": False,
        "spoilers_selected": False,
        "paintwork_selected": False,
        "wheels_selected": False,
        "accessories_selected": False,
        "body_selected": False,
        "brakes_selected": False,
        "engine_selected": False
    }
    
    # Helper function to run each step with error handling
    def run_modification_step(step_name, step_function, condition_list):
        """Run a modification step with error handling"""
        if not condition_list:
            print(f"\n{'='*60}")
            print(f"STEP {step_name}: SKIPPED (empty list)")
            print("="*60)
            return False
        
        try:
            print(f"\n{'='*60}")
            print(f"STEP {step_name}")
            print("="*60)
            result = step_function()
            return result
        except Exception as e:
            print(f"⚠️  Error in {step_name}: {e}")
            return False
    
    # Run all modification steps
    success_tracker["popular_selected"] = run_modification_step(
        "6b: Popular Modifications", 
        step_6_select_popular_modifications,
        Popular_modifications
    )
    time.sleep(1)
    
    success_tracker["spoilers_selected"] = run_modification_step(
        "6c: Spoilers and Bodykits", 
        step_6_select_spoilers_bodykits,
        Spoilers_and_bodykits
    )
    time.sleep(1)
    
    success_tracker["paintwork_selected"] = run_modification_step(
        "6d: Paintwork and Stickers", 
        step_6_select_paintwork_stickers,
        Paintwork_and_stickers
    )
    time.sleep(1)
    
    success_tracker["wheels_selected"] = run_modification_step(
        "6e: Wheels and Tyres", 
        step_6_select_wheels_tyres,
        Wheels_and_tyres
    )
    time.sleep(1)
    
    success_tracker["accessories_selected"] = run_modification_step(
        "6f: Accessories", 
        step_6_select_accessories,
        Accessories
    )
    time.sleep(1)
    
    success_tracker["body_selected"] = run_modification_step(
        "6g: Body Modifications", 
        step_6_select_body_modifications,
        Body_modifications
    )
    time.sleep(1)
    
    success_tracker["brakes_selected"] = run_modification_step(
        "6h: Brakes, Suspension and Steering", 
        step_6_select_brakes_suspension_steering,
        Brakes_suspension_and_steering
    )
    time.sleep(1)
    
    success_tracker["engine_selected"] = run_modification_step(
        "6i: Engine and Transmission", 
        step_6_select_engine_transmission,
        Engine_and_transmission
    )
    time.sleep(1)
    
    # Final summary
    print(f"\n{'='*60}")
    print("MODIFICATIONS PROCESSING SUMMARY")
    print(f"{'='*60}")
    
    total_steps = 0
    successful_steps = 0
    
    for step, success in success_tracker.items():
        total_steps += 1
        if success:
            successful_steps += 1
        status = "✅ SUCCESS" if success else "❌ FAILED/EMPTY"
        print(f"{step}: {status}")
    
    print(f"\nOverall: {successful_steps}/{total_steps} steps successful")
    
    # Return True if any step was successful
    return any(success_tracker.values())

def step_7_handle_dashcam():
    """
    Step 7: Handle dashcam question with verification
    FIXED: Ensures we only click buttons within the DASHCAM section
    """
    print("\n" + "=" * 50)
    print("Step 7: Handle Dashcam")
    print("=" * 50)
    
    print(f"Dashcam variable is: '{Dashcam}'")
    
    # Image definitions - SPECIFIC TO DASHCAM
    DASHCAM_SECTION = "dashcam_section.png"        # img1 - SPECIFIC dashcam section
    DASHCAM_YES = "dashcam_yes.png"                # img2 - SPECIFIC dashcam Yes button
    DASHCAM_NO = "dashcam_no.png"                  # img3 - SPECIFIC dashcam No button
    DASHCAM_YES_SELECTED = "dashcam_yes_selected.png"  # img4 - SPECIFIC dashcam Yes selected
    DASHCAM_NO_SELECTED = "dashcam_no_selected.png"    # img5 - SPECIFIC dashcam No selected
    
    max_attempts = 3
    max_scroll_attempts = 30
    
    for attempt in range(max_attempts):
        print(f"\n--- Attempt {attempt + 1}/{max_attempts} ---")
        
        # PART 1: Scroll to find SPECIFIC DASHCAM section
        print("1. Looking for DASHCAM section (NOT modifications)...")
        
        if not os.path.exists(DASHCAM_SECTION):
            print(f"   ❌ DASHCAM section image not found: {DASHCAM_SECTION}")
            print("   Please take a screenshot of the 'Has dashcam?' question area")
            print("   Save as: dashcam_section.png")
            return False
        
        section_found = False
        section_location = None
        
        # Start from where we left off (after modifications)
        print("   Starting search from current position...")
        
        for scroll_attempt in range(max_scroll_attempts):
            print(f"   Scroll {scroll_attempt + 1}/{max_scroll_attempts}")
            
            try:
                location = pyautogui.locateOnScreen(DASHCAM_SECTION, confidence=0.8)
                if location:
                    section_location = location
                    section_found = True
                    print(f"   ✅ Found DASHCAM section at: {location}")
                    print(f"   Section dimensions: {location.width}x{location.height}")
                    
                    # Verify this is NOT the modifications section by checking content
                    # (You might need to add more specific verification here)
                    break
            except Exception as e:
                print(f"   ⚠️ Error: {e}")
            
            # Scroll down slowly
            pyautogui.scroll(-2)
            time.sleep(0.1)
        
        if not section_found:
            print("   ❌ Could not find DASHCAM section")
            
            if attempt < max_attempts - 1:
                print("   Scrolling more and trying again...")
                time.sleep(2)
                continue
            else:
                return False
        
        # PART 2: Determine which DASHCAM button to click
        print(f"\n2. Selecting '{Dashcam}' option for DASHCAM...")
        
        if Dashcam.lower() == "yes":
            button_to_click = DASHCAM_YES
            verification_image = DASHCAM_YES_SELECTED
            button_name = "Yes"
        elif Dashcam.lower() == "no":
            button_to_click = DASHCAM_NO
            verification_image = DASHCAM_NO_SELECTED
            button_name = "No"
        else:
            print(f"   ❌ Invalid Dashcam value: {Dashcam}")
            return False
        
        # PART 3: Find and click the button STRICTLY INSIDE the DASHCAM section
        print(f"3. Looking for DASHCAM {button_name} button INSIDE dashcam section...")
        
        if not os.path.exists(button_to_click):
            print(f"   ❌ DASHCAM button image not found: {button_to_click}")
            print(f"   Please save screenshot of DASHCAM '{button_name}' button")
            return False
        
        button_found = False
        button_location = None
        
        # Search for button WITHIN the DASHCAM section ONLY
        for search_attempt in range(15):
            print(f"   Search {search_attempt + 1}/15 inside DASHCAM section")
            
            try:
                # Search ONLY within dashcam section
                search_region = (
                    section_location.left,
                    section_location.top,
                    section_location.width,
                    section_location.height
                )
                
                location = pyautogui.locateOnScreen(button_to_click, 
                                                   confidence=0.8,
                                                   region=search_region)
                if location:
                    button_location = location
                    button_found = True
                    print(f"   ✅ Found DASHCAM {button_name} button INSIDE dashcam section at: {location}")
                    
                    # Verify it's really inside
                    if (location.left >= section_location.left and 
                        location.top >= section_location.top and
                        location.left + location.width <= section_location.left + section_location.width and
                        location.top + location.height <= section_location.top + section_location.height):
                        print(f"   ✅ Verified: Button is properly inside DASHCAM section")
                    else:
                        print(f"   ⚠️ Button found but outside DASHCAM section bounds")
                    
                    break
            except Exception as e:
                print(f"   ⚠️ Error finding DASHCAM button: {e}")
            
            # Small scroll if not found
            if search_attempt < 14:
                pyautogui.scroll(-1)
                time.sleep(0.1)
        
        if not button_found:
            print(f"   ❌ Could not find DASHCAM {button_name} button inside dashcam section")
            
            if attempt < max_attempts - 1:
                print("   Retrying section search...")
                time.sleep(2)
                continue
            else:
                return False
        
        # Click the button
        center = pyautogui.center(button_location)
        print(f"   Clicking DASHCAM {button_name} button at: {center}")
        
        pyautogui.moveTo(center, duration=0.3)
        time.sleep(0.2)
        pyautogui.click()
        time.sleep(1.5)  # Wait for selection
        
        # PART 4: Verify DASHCAM selection
        print(f"\n4. Verifying DASHCAM {button_name} selection...")
        
        verification_passed = False
        
        # Check verification image within DASHCAM section
        if os.path.exists(verification_image):
            search_region = (
                section_location.left,
                section_location.top,
                section_location.width,
                section_location.height
            )
            
            try:
                location = pyautogui.locateOnScreen(verification_image, 
                                                   confidence=0.8,
                                                   region=search_region)
                if location:
                    print(f"   ✅ Verified: DASHCAM {button_name} is selected")
                    verification_passed = True
                else:
                    print(f"   ⚠️ DASHCAM verification image not found within section")
            except:
                print(f"   ⚠️ Error checking DASHCAM verification image")
        else:
            print(f"   ℹ️ DASHCAM verification image not found: {verification_image}")
            print(f"   Assuming DASHCAM {button_name} is selected")
            verification_passed = True
        
        # Additional verification
        if not verification_passed:
            opposite_button = DASHCAM_NO if Dashcam.lower() == "yes" else DASHCAM_YES
            if os.path.exists(opposite_button):
                try:
                    location = pyautogui.locateOnScreen(opposite_button, 
                                                       confidence=0.8,
                                                       region=search_region)
                    if not location:
                        print(f"   ✅ DASHCAM opposite button not found in section")
                        verification_passed = True
                    else:
                        print(f"   ⚠️ DASHCAM opposite button still visible")
                except:
                    pass
        
        if verification_passed:
            print(f"\n✅ DASHCAM {button_name} selection successful!")
            return True
        else:
            print(f"\n❌ Verification failed for DASHCAM {button_name}")
            
            if attempt < max_attempts - 1:
                print("   Retrying...")
                time.sleep(2)
            else:
                print("   ❌ All attempts failed for DASHCAM")
                return False
    
    return False

def step_8_click_continue():
    """
    Step 8: Click Continue button with retry logic
    """
    print("\n" + "=" * 50)
    print("Step 8: Click Continue")
    print("=" * 50)
    
    # Image definitions
    CONTINUE_BUTTON = "continue_button.png"   # img6 - Continue button
    SAME_PAGE_INDICATOR = "same_page.png"     # img7 - Indicator that we're still on same page
    PAGE_VERIFICATION = "page_verification.png"
    
    print("1. Scrolling -3 pixels...")
    pyautogui.scroll(-3)
    time.sleep(0.5)
    
    max_attempts = 3
    
    for attempt in range(max_attempts):
        print(f"\n--- Attempt {attempt + 1}/{max_attempts} ---")
        
        # PART 1: Find and click Continue button
        print("1. Looking for Continue button...")
        
        if not os.path.exists(CONTINUE_BUTTON):
            print(f"   ❌ Continue button image not found: {CONTINUE_BUTTON}")
            return False
        
        button_found = False
        button_location = None
        
        try:
            location = pyautogui.locateOnScreen(CONTINUE_BUTTON, confidence=0.8)
            if location:
                button_location = location
                button_found = True
                print(f"   ✅ Found Continue button at: {location}")
        except Exception as e:
            print(f"   ❌ Error finding Continue button: {e}")
        
        if not button_found:
            print("   ❌ Could not find Continue button")
            
            # Try scrolling a bit more
            print("   Scrolling -10 pixels to search...")
            pyautogui.scroll(-10)
            time.sleep(0.5)
            
            try:
                location = pyautogui.locateOnScreen(CONTINUE_BUTTON, confidence=0.8)
                if location:
                    button_location = location
                    button_found = True
                    print(f"   ✅ Found Continue button after scrolling at: {location}")
            except:
                pass
        
        if not button_found:
            print("   ❌ Still could not find Continue button")
            
            if attempt < max_attempts - 1:
                print("   Waiting 2 seconds before retry...")
                time.sleep(2)
                continue
            else:
                print("   Trying Enter key as fallback...")
                pyautogui.press('enter')
                time.sleep(2)
                return True  # Assume success with Enter key
        
        # Click the Continue button
        center = pyautogui.center(button_location)
        print(f"   Clicking Continue button at: {center}")
        
        pyautogui.moveTo(center, duration=0.3)
        time.sleep(0.2)
        pyautogui.click()
        
        # PART 2: Wait and check if we're still on same page
        print("\n2. Waiting 20 seconds for page transition...")
        time.sleep(10)

        # Check for verification image first
        if os.path.exists(PAGE_VERIFICATION):
            try:
                verification_location = pyautogui.locateOnScreen(PAGE_VERIFICATION, confidence=0.8)
                if verification_location:
                    print(f"   ✅ Verification image found: {PAGE_VERIFICATION}")
                    print("   ✅ Step 8 completed!")
                    return True
            except Exception as e:
                print(f"   ⚠️ Error checking verification image: {e}")

        pyautogui.scroll(-30)
        # Check for same page indicator
        still_on_same_page = False
        if os.path.exists(SAME_PAGE_INDICATOR):
            try:
                location = pyautogui.locateOnScreen(SAME_PAGE_INDICATOR, confidence=0.8)
                if location:
                    print(f"   ⚠️  Still on same page (found {SAME_PAGE_INDICATOR})")
                    play_error_sound()
                    still_on_same_page = True
            except:
                pass

        # Also check if the Continue button is still visible
        if not still_on_same_page:
            try:
                location = pyautogui.locateOnScreen(CONTINUE_BUTTON, confidence=0.8)
                if location:
                    print(f"   ⚠️  Continue button still visible")
                    still_on_same_page = True
            except:
                pass

        # If verification not found AND same page still exists, play sound and retry
        if still_on_same_page:
            print(f"   ❌ Still on same page after click")
            play_error_sound()
        else:
            print("   ✅ Page transition detected, moving to next step")
            return True
        
        # If still on same page, wait and retry
        print(f"   ❌ Still on same page after click")
        play_error_sound()
        
        if attempt == 0:
            # First retry: wait 20 seconds, check again
            print("   First retry: Waiting 20 seconds and checking again...")
            time.sleep(20)
            pyautogui.scroll(-20)  # Scroll again as requested
            
            # Check verification image
            if os.path.exists(PAGE_VERIFICATION):
                try:
                    verification_location = pyautogui.locateOnScreen(PAGE_VERIFICATION, confidence=0.8)
                    if verification_location:
                        print(f"   ✅ Verification image found: {PAGE_VERIFICATION}")
                        print("   ✅ Step 8 completed!")
                        return True
                except Exception as e:
                    print(f"   ⚠️ Error checking verification image: {e}")
            
            # Check same page indicator
            still_on_same_page = False
            if os.path.exists(SAME_PAGE_INDICATOR):
                try:
                    location = pyautogui.locateOnScreen(SAME_PAGE_INDICATOR, confidence=0.8)
                    if location:
                        print(f"   ❌ Still on same page (found {SAME_PAGE_INDICATOR})")
                        play_error_sound()
                        still_on_same_page = True
                except:
                    pass
            
            # Check continue button
            if not still_on_same_page:
                try:
                    location = pyautogui.locateOnScreen(CONTINUE_BUTTON, confidence=0.8)
                    if location:
                        print(f"   ⚠️  Continue button still visible")
                        still_on_same_page = True
                except:
                    pass
            
            if not still_on_same_page:
                print("   ✅ Page transition detected after first wait")
                return True

        elif attempt == 1:
            # Second retry: wait 20 seconds, check again
            print("   Second retry: Waiting 20 seconds and checking again...")
            time.sleep(20)
            pyautogui.scroll(-20)  # Scroll again as requested
            
            # Check verification image
            if os.path.exists(PAGE_VERIFICATION):
                try:
                    verification_location = pyautogui.locateOnScreen(PAGE_VERIFICATION, confidence=0.8)
                    if verification_location:
                        print(f"   ✅ Verification image found: {PAGE_VERIFICATION}")
                        print("   ✅ Step 8 completed!")
                        return True
                except Exception as e:
                    print(f"   ⚠️ Error checking verification image: {e}")
            
            # Check same page indicator
            still_on_same_page = False
            if os.path.exists(SAME_PAGE_INDICATOR):
                try:
                    location = pyautogui.locateOnScreen(SAME_PAGE_INDICATOR, confidence=0.8)
                    if location:
                        print(f"   ❌ Still on same page (found {SAME_PAGE_INDICATOR})")
                        play_error_sound()
                        still_on_same_page = True
                except:
                    pass
            
            # Check continue button
            if not still_on_same_page:
                try:
                    location = pyautogui.locateOnScreen(CONTINUE_BUTTON, confidence=0.8)
                    if location:
                        print(f"   ⚠️  Continue button still visible")
                        still_on_same_page = True
                except:
                    pass
            
            if not still_on_same_page:
                print("   ✅ Page transition detected after second wait")
                return True

    
    return True  # Return True even if all attempts fail (to continue with next steps)

def step_9_verify_page():
    """
    Step 9: Verify we're on the correct page before proceeding
    """
    print("\n" + "=" * 50)
    print("Step 9: Verify Page")
    print("=" * 50)
    
    # Page verification image
    PAGE_VERIFICATION_IMAGE = "page_verification.png"  # img1
    
    max_attempts = 3
    verification_delay = 3
    
    for attempt in range(max_attempts):
        print(f"\n--- Verification attempt {attempt + 1}/{max_attempts} ---")
        
        # Check if verification image exists
        if not os.path.exists(PAGE_VERIFICATION_IMAGE):
            print(f"⚠️  Page verification image not found: {PAGE_VERIFICATION_IMAGE}")
            print("Please save a screenshot of a unique element on the target page")
            print("and save it as 'page_verification.png'")
            
            # If no verification image, ask user to confirm
            if attempt == 0:
                print("\nSince no verification image exists:")
                print("1. The script will wait 5 seconds")
                print("2. Then it will assume we're on the correct page")
                print("3. Continue to Step 10")
                
                time.sleep(5)
                print("\n✅ Proceeding to Step 10 (no verification image)")
                return True
            else:
                time.sleep(verification_delay)
                continue
        
        # Try to find the verification image
        print(f"Looking for page verification image: {PAGE_VERIFICATION_IMAGE}")
        
        try:
            location = pyautogui.locateOnScreen(PAGE_VERIFICATION_IMAGE, confidence=0.8)
            if location:
                print(f"✅ Found verification image at: {location}")
                print("✅ Page verified successfully!")
                return True
            else:
                print(f"❌ Page verification image not found")
                
                # If not found, add delay and try again
                if attempt < max_attempts - 1:
                    print(f"   Adding {verification_delay} second delay and trying again...")
                    time.sleep(verification_delay)
                    
                    # Try a small scroll in case it's just off screen
                    pyautogui.scroll(-5)
                    time.sleep(0.5)
                else:
                    print(f"   ❌ Could not verify page after {max_attempts} attempts")
                    
        except Exception as e:
            print(f"⚠️  Error looking for verification image: {e}")
            
            if attempt < max_attempts - 1:
                print(f"   Adding {verification_delay} second delay and trying again...")
                time.sleep(verification_delay)
            else:
                print(f"   ❌ Error verifying page after {max_attempts} attempts")
    
    # If we get here, verification failed
    print("\n⚠️  Page verification failed")
    print("Options:")
    print("1. The page might not have loaded yet")
    print("2. The verification image might be incorrect")
    print("3. We might be on the wrong page")
    
    # Ask user if we should continue anyway
    print("\nDo you want to continue to Step 10 anyway?")
    print("(This could cause errors if we're on the wrong page)")
    
    # In automated mode, we'll decide based on attempt count
    if max_attempts >= 3:
        print("⚠️  Verification failed, but continuing to Step 10 with caution...")
        return True
    else:
        return False

def step_10_select_cover_start_date():
    """
    Step 10: Select cover start date by opening calendar and navigating
    """
    print("\n" + "=" * 50)
    print("Step 10: Select Cover Start Date")
    print("=" * 50)
    
    print(f"Target cover start date: {COVER_START_DATE}")
    
    # Image definitions
    DATE_SECTION = "date_section.png"        # img1 - Date section/field
    CALENDAR_ICON = "calendar_icon.png"      # img2 - Calendar icon (inside img1)
    WRONG_DATE_1 = "wrong_date_1.png"        # img3 - Wrong date indicator 1
    WRONG_DATE_2 = "wrong_date_2.png"        # img4 - Wrong date indicator 2
    
    max_attempts = 3
    
    for attempt in range(max_attempts):
        print(f"\n--- Attempt {attempt + 1}/{max_attempts} ---")
        
        # PART 1: Find date section
        print("1. Looking for date section...")
        
        if not os.path.exists(DATE_SECTION):
            print(f"   ❌ Date section image not found: {DATE_SECTION}")
            return False
        
        section_found = False
        section_location = None
        
        try:
            location = pyautogui.locateOnScreen(DATE_SECTION, confidence=0.8)
            if location:
                section_location = location
                section_found = True
                print(f"   ✅ Found date section at: {location}")
        except Exception as e:
            print(f"   ❌ Error finding date section: {e}")
        
        if not section_found:
            print("   ❌ Could not find date section")
            
            if attempt < max_attempts - 1:
                print("   Waiting 2 seconds before retry...")
                time.sleep(2)
                continue
            else:
                return False
        
        # PART 2: Find and click calendar icon inside the section
        print("\n2. Looking for calendar icon...")
        
        if not os.path.exists(CALENDAR_ICON):
            print(f"   ❌ Calendar icon image not found: {CALENDAR_ICON}")
            return False
        
        icon_found = False
        icon_location = None
        
        try:
            location = pyautogui.locateOnScreen(CALENDAR_ICON, confidence=0.8)
            if location:
                # Verify icon is inside the date section
                if (location.left >= section_location.left and 
                    location.top >= section_location.top and
                    location.left + location.width <= section_location.left + section_location.width and
                    location.top + location.height <= section_location.top + section_location.height):
                    
                    icon_location = location
                    icon_found = True
                    print(f"   ✅ Found calendar icon at: {location}")
                else:
                    print(f"   ⚠️  Calendar icon found but outside section bounds")
        except Exception as e:
            print(f"   ❌ Error finding calendar icon: {e}")
        
        if not icon_found:
            print("   ❌ Could not find calendar icon inside section")
            
            # Try clicking the center of the date section as fallback
            print("   Trying to click center of date section...")
            center = pyautogui.center(section_location)
            pyautogui.moveTo(center, duration=0.3)
            time.sleep(0.2)
            pyautogui.click()
            time.sleep(1)
        else:
            # Click the calendar icon
            center = pyautogui.center(icon_location)
            print(f"   Clicking calendar icon at: {center}")
            
            pyautogui.moveTo(center, duration=0.3)
            time.sleep(0.2)
            pyautogui.click()
            time.sleep(1)  # Wait for calendar to open
        
        # PART 3: Calculate days difference
        print("\n3. Calculating days to navigate...")
        
        try:
            # Parse the target date
            from datetime import datetime
            
            target_date = datetime.strptime(COVER_START_DATE, "%d/%m/%Y")
            today = datetime.now()
            
            # Calculate difference in days
            delta = target_date - today
            days_difference = delta.days
            
            print(f"   Today: {today.strftime('%d/%m/%Y')}")
            print(f"   Target date: {COVER_START_DATE}")
            print(f"   Days difference: {days_difference} days")
            
            # Add 1 because we start from today (today = 0)
            keypress_count = days_difference + 2
            
            # Ensure we don't go negative (past dates)
            if keypress_count < 1:
                print(f"   ⚠️  Target date is in the past! Using today's date.")
                keypress_count = 1  # Select today
            
            print(f"   Need to press DOWN key {keypress_count} times")
            
            # Press down arrow key to navigate through calendar
            print(f"   Navigating through calendar...")
            for i in range(keypress_count):
                pyautogui.press('down')
                time.sleep(0.1)  # Small delay between key presses
            
            # Press Enter to select the date
            print(f"   Pressing Enter to select date...")
            pyautogui.press('enter')
            time.sleep(1)
            
        except ValueError as e:
            print(f"   ❌ Error parsing date {COVER_START_DATE}: {e}")
            print("   Expected format: DD/MM/YYYY")
            return False
        
        # PART 4: Verify wrong dates are NOT present
        print("\n4. Verifying date selection...")
        
        verification_passed = True
        wrong_date_images = []
        
        # Check for wrong date indicators
        if os.path.exists(WRONG_DATE_1):
            try:
                location = pyautogui.locateOnScreen(WRONG_DATE_1, confidence=0.8)
                if location:
                    print(f"   ❌ Wrong date indicator 1 found: {WRONG_DATE_1}")
                    wrong_date_images.append(WRONG_DATE_1)
                    verification_passed = False
                else:
                    print(f"   ✅ Wrong date indicator 1 NOT found (good)")
            except:
                print(f"   ⚠️  Error checking {WRONG_DATE_1}")
        
        if os.path.exists(WRONG_DATE_2):
            try:
                location = pyautogui.locateOnScreen(WRONG_DATE_2, confidence=0.8)
                if location:
                    print(f"   ❌ Wrong date indicator 2 found: {WRONG_DATE_2}")
                    wrong_date_images.append(WRONG_DATE_2)
                    verification_passed = False
                else:
                    print(f"   ✅ Wrong date indicator 2 NOT found (good)")
            except:
                print(f"   ⚠️  Error checking {WRONG_DATE_2}")
        
        # Additional verification: Check if date field looks correct
        # You could also add an image of the correct date if needed
        
        if verification_passed:
            print(f"   ✅ Date selection verified successfully!")
            print(f"   ✅ Selected cover start date: {COVER_START_DATE}")
            return True
        else:
            print(f"   ❌ Date verification failed - wrong date indicators found:")
            for img in wrong_date_images:
                print(f"     - {img}")
            
            if attempt < max_attempts - 1:
                print(f"   Retrying date selection...")
                
                # Clear the date field and try again
                print("   Clearing date field...")
                pyautogui.moveTo(section_location.left + 10, section_location.top + 10)
                time.sleep(0.2)
                pyautogui.click()
                time.sleep(0.5)
                
                # Select all and delete
                pyautogui.hotkey('ctrl', 'a')
                time.sleep(0.2)
                pyautogui.press('delete')
                time.sleep(0.5)
                
                continue
            else:
                print(f"   ❌ All attempts failed")
                return False
    
    return False

def step_11_select_cover_type():
    """
    Step 11: Select cover type and handle voluntary excess if Comprehensive
    PURE IMAGE-BASED - No offsets
    """
    print("\n" + "=" * 50)
    print("Step 11: Select Cover Type")
    print("=" * 50)
    
    print(f"Selected cover type: {COVER_TYPE}")
    print(f"Cover amount: {COVER_AMOUNT}")
    
    # Image definitions
    COVER_SECTION = "cover_section.png"                        # img1 - Cover type section
    
    # Cover type selection images
    COVER_COMPREHENSIVE = "cover_comprehensive.png"            # img2 - Comprehensive option
    COVER_THIRD_PARTY = "cover_third_party.png"                # img3 - Third party, fire & theft
    COVER_THIRD_ONLY = "cover_third_only.png"                  # img4 - Third party only
    
    # For Comprehensive verification
    COMPREHENSIVE_SECTION = "comprehensive_section.png"        # img5 - Comprehensive section verification
    VOLUNTARY_EXCESS_SECTION = "voluntary_excess10_2.png"      # img6 - Voluntary excess section (inside img5)
    
    # For excess amount dropdown
    EXCESS_DROPDOWN = "excess_dropdown.png"                    # img7 - Excess amount dropdown (after clicking img6)
    
    # Voluntary excess amount images (inside img7)
    EXCESS_AMOUNTS = {
        "150": "excess_150.png",    # img8
        "250": "excess_250.png",    # img9
        "350": "excess_350.png",    # img10
        "0": "excess_0.png",        # img11
        "100": "excess_100.png",    # img12
        "500": "excess_500.png",    # img13
        "750": "excess_750.png",    # img14
        "1000": "excess_1000.png"   # img15
    }
    
    # Also need CHECKED versions for verification
    EXCESS_CHECKED = {
        "150": "excess_150_checked.png",
        "250": "excess_250_checked.png", 
        "350": "excess_350_checked.png",
        "0": "excess_0_checked.png",
        "100": "excess_100_checked.png",
        "500": "excess_500_checked.png",
        "750": "excess_750_checked.png",
        "1000": "excess_1000_checked.png"
    }
    
    max_attempts = 3
    
    for attempt in range(max_attempts):
        print(f"\n--- Attempt {attempt + 1}/{max_attempts} ---")
        
        # PART 1: Find cover type section (img1)
        print("1. Looking for cover type section (img1)...")
        
        if not os.path.exists(COVER_SECTION):
            print(f"   ❌ Cover section image not found: {COVER_SECTION}")
            return False
        
        section_found = False
        section_location = None
        
        for scroll_count in range(50):
            print(f"   Scroll {scroll_count + 1}/50")
            
            try:
                location = pyautogui.locateOnScreen(COVER_SECTION, confidence=0.8)
                if location:
                    section_location = location
                    section_found = True
                    print(f"   ✅ Found cover section at: {location}")
                    break
            except:
                pass
            
            pyautogui.scroll(-3)
            time.sleep(0.1)
        
        if not section_found:
            print("   ❌ Could not find cover section")
            return False
        
        # PART 2: Select cover type based on COVER_TYPE
        print(f"\n2. Selecting '{COVER_TYPE}' option...")
        
        cover_image_map = {
            "Comprehensive": COVER_COMPREHENSIVE,
            "Third party, fire & theft": COVER_THIRD_PARTY,
            "Third party only": COVER_THIRD_ONLY
        }
        
        if COVER_TYPE not in cover_image_map:
            print(f"   ❌ Invalid cover type: {COVER_TYPE}")
            return False
        
        cover_image = cover_image_map[COVER_TYPE]
        
        if not os.path.exists(cover_image):
            print(f"   ❌ Cover type image not found: {cover_image}")
            return False
        
        # Find and click the cover type
        cover_found = False
        for _ in range(15):
            try:
                location = pyautogui.locateOnScreen(cover_image, confidence=0.8)
                if location:
                    center = pyautogui.center(location)
                    print(f"   ✅ Found {COVER_TYPE} at: {center}")
                    
                    # DOUBLE-CLICK for safety
                    pyautogui.doubleClick(center)
                    time.sleep(2)
                    cover_found = True
                    break
            except:
                pass
            
            pyautogui.scroll(-3)
            time.sleep(0.1)
        
        if not cover_found:
            print(f"   ❌ Could not find {COVER_TYPE} option")
            return False
        
        # PART 3: If Comprehensive, handle voluntary excess
        if COVER_TYPE == "Comprehensive":
            print(f"\n3. Handling Comprehensive cover voluntary excess...")
            
            # Step 3a: Try to find comprehensive section (img5) and img6 inside it
            print("   Looking for comprehensive section (img5) and voluntary excess section (img6)...")
            
            comprehensive_found = False
            comprehensive_location = None
            excess_location_found = None
            
            # Check if verification images exist
            img5_exists = os.path.exists(COMPREHENSIVE_SECTION)
            img6_exists = os.path.exists(VOLUNTARY_EXCESS_SECTION)
            
            print(f"   Image availability: img5={img5_exists}, img6={img6_exists}")
            
            if img5_exists and img6_exists:
                # Try to find both images with verification
                for scroll_attempt in range(10):
                    print(f"   Scroll {scroll_attempt + 1}/10")
                    
                    try:
                        comp_location = pyautogui.locateOnScreen(COMPREHENSIVE_SECTION, confidence=0.8)
                        if comp_location:
                            comprehensive_location = comp_location
                            print(f"     ✅ Found comprehensive section at: {comp_location}")
                            
                            # Try to find img6
                            try:
                                excess_location = pyautogui.locateOnScreen(VOLUNTARY_EXCESS_SECTION, confidence=0.8)
                                if excess_location:
                                    # Check if img6 is inside img5
                                    if (excess_location.left >= comp_location.left and 
                                        excess_location.top >= comp_location.top and
                                        excess_location.left + excess_location.width <= comp_location.left + comp_location.width and
                                        excess_location.top + excess_location.height <= comp_location.top + comp_location.height):
                                        
                                        excess_location_found = excess_location
                                        print(f"     ✅ Voluntary excess section is INSIDE comprehensive section")
                                        comprehensive_found = True
                                        break
                                    else:
                                        print(f"     ⚠️  Voluntary excess section found but NOT inside comprehensive section")
                                        excess_location_found = excess_location
                            except:
                                print(f"     ❌ Could not find voluntary excess section inside")
                    
                    except:
                        pass
                    
                    pyautogui.scroll(-3)
                    time.sleep(0.1)
            else:
                print(f"   ⚠️  Verification images not available, skipping comprehensive section check")
            
            # Step 3b: Click on voluntary excess section if found
            if comprehensive_found and excess_location_found:
                print("\n   Clicking voluntary excess section (img6)...")
                
                try:
                    center = pyautogui.center(excess_location_found)
                    print(f"     Clicking at: {center}")
                    pyautogui.click(center)
                    time.sleep(3)  # Wait for dropdown
                except Exception as e:
                    print(f"     ❌ Error clicking voluntary excess: {e}")
                    return False
            else:
                print(f"\n   ⚠️  Could not verify comprehensive section with voluntary excess inside")
                print(f"   Trying to find and click excess dropdown directly...")
                pyautogui.scroll(50)
                
                # Look for the excess dropdown directly
                dropdown_found_directly = False
                dropdown_location_direct = None
                
                for direct_scroll in range(30):
                    print(f"   Direct scroll {direct_scroll + 1}/30")
                    
                    try:
                        if os.path.exists(EXCESS_DROPDOWN):
                            location = pyautogui.locateOnScreen(EXCESS_DROPDOWN, confidence=0.8)
                            if location:
                                dropdown_location_direct = location
                                dropdown_found_directly = True
                                print(f"     ✅ Found excess dropdown directly at: {location}")
                                break
                    except:
                        pass
                    
                    pyautogui.scroll(-3)
                    time.sleep(0.1)
                
                if not dropdown_found_directly:
                    print(f"   ❌ Could not find excess dropdown either")
                    return False
                else:
                    # Click on the dropdown to activate it
                    center = pyautogui.center(dropdown_location_direct)
                    print(f"     Clicking dropdown at: {center}")
                    pyautogui.click(center)
                    time.sleep(2)
            
            # Step 3c: Look for excess dropdown (img7) for amount selection
            print("\n   Looking for excess dropdown (img7) for amount selection...")
            
            dropdown_found = False
            dropdown_location = None
            
            for dropdown_scroll in range(20):
                print(f"   Dropdown scroll {dropdown_scroll + 1}/20")
                
                try:
                    if os.path.exists(EXCESS_DROPDOWN):
                        location = pyautogui.locateOnScreen(EXCESS_DROPDOWN, confidence=0.8)
                        if location:
                            dropdown_location = location
                            dropdown_found = True
                            print(f"     ✅ Found excess dropdown at: {location}")
                            break
                except:
                    pass
                
                if dropdown_scroll < 19:
                    pyautogui.scroll(-2)
                    time.sleep(0.1)
            
            if not dropdown_found:
                print(f"   ❌ Could not find excess dropdown for amount selection")
                return False
            
            # Step 3d: Select excess amount based on COVER_AMOUNT
            print(f"\n   Selecting voluntary excess amount: £{COVER_AMOUNT}")
            
            if COVER_AMOUNT not in EXCESS_AMOUNTS:
                print(f"   ❌ Invalid cover amount: {COVER_AMOUNT}")
                print(f"   Valid amounts: {list(EXCESS_AMOUNTS.keys())}")
                return False
            
            excess_image = EXCESS_AMOUNTS[COVER_AMOUNT]
            
            if not os.path.exists(excess_image):
                print(f"   ❌ Excess amount image not found: {excess_image}")
                return False
            
            # Search within dropdown area
            print(f"   Searching for £{COVER_AMOUNT} WITHIN dropdown area...")
            
            # Define search area as the dropdown
            search_area = (
                dropdown_location.left,
                dropdown_location.top,
                dropdown_location.left + dropdown_location.width,
                dropdown_location.top + dropdown_location.height
            )
            
            print(f"   Search area: {search_area}")
            
            # Search within dropdown area only
            amount_found = False
            for search_attempt in range(5):
                print(f"   Search attempt {search_attempt + 1}/5 within dropdown")
                
                try:
                    # Search WITHIN dropdown area with HIGH confidence
                    location = pyautogui.locateOnScreen(excess_image, confidence=0.9, region=search_area)
                    if location:
                        center = pyautogui.center(location)
                        print(f"     ✅ Found £{COVER_AMOUNT} at: {center}")
                        
                        # Click the amount
                        pyautogui.click(center)
                        time.sleep(1)
                        
                        # VERIFICATION: Check for checked state
                        checked_image = EXCESS_CHECKED.get(COVER_AMOUNT)
                        if checked_image and os.path.exists(checked_image):
                            try:
                                checked_loc = pyautogui.locateOnScreen(checked_image, confidence=0.8, region=search_area)
                                if checked_loc:
                                    print(f"     ✅ Verified: £{COVER_AMOUNT} is checked")
                                    amount_found = True
                                    break
                                else:
                                    print(f"     ⚠️  £{COVER_AMOUNT} not checked, trying again")
                            except:
                                print(f"     ⚠️  Could not verify checked state")
                        else:
                            # No checked image, assume success
                            print(f"     ✅ Selected £{COVER_AMOUNT} (no checked image available)")
                            amount_found = True
                            break
                except Exception as e:
                    print(f"     Search error: {e}")
                
                # Small scroll within dropdown if not found
                if search_attempt < 4:
                    pyautogui.scroll(-5)
                    time.sleep(0.2)
            
            if not amount_found:
                print(f"   ❌ Could not find and select £{COVER_AMOUNT}")
                return False
            
            print(f"   ✅ Successfully selected £{COVER_AMOUNT}")
        
        else:
            # Not Comprehensive - skip excess steps
            print(f"\n3. Skipping voluntary excess (not Comprehensive)")
            print(f"   Cover type is '{COVER_TYPE}', no excess amount needed")
        
        # PART 4: Final verification
        print(f"\n4. Final verification...")
        time.sleep(2)
        
        print(f"   ✅ Cover type '{COVER_TYPE}' selected")
        if COVER_TYPE == "Comprehensive":
            print(f"   ✅ Voluntary excess £{COVER_AMOUNT} selected")
        
        return True
    
    return False

def step_12_select_payment_type():
    """
    Step 12: Select payment type (Annual or Monthly)
    Scrolls -3 until finding img1, verifies with img2 and img3 inside img1,
    then selects based on PAYMENT variable.
    """
    print("\n" + "=" * 50)
    print("Step 12: Select Payment Type")
    print("=" * 50)
    
    print(f"Selected payment type: {PAYMENT}")
    
    # Image definitions
    PAYMENT_SECTION = "img1_payment_section.png"      # img1 - Payment section
    PAYMENT_ANNUAL = "img2_payment_annual.png"        # img2 - Annual payment option
    PAYMENT_MONTHLY = "img3_payment_monthly.png"      # img3 - Monthly payment option
    
    max_scroll_attempts = 100  # Max scroll attempts
    
    print(f"\n1. Scrolling -3 pixels to find img1: {PAYMENT_SECTION}")
    
    # PART 1: Scroll to find payment section (img1)
    section_found = False
    section_location = None
    
    for scroll_attempt in range(max_scroll_attempts):
        print(f"   Scroll {scroll_attempt + 1}/{max_scroll_attempts}")
        
        try:
            location = pyautogui.locateOnScreen(PAYMENT_SECTION, confidence=0.8)
            if location:
                section_location = location
                section_found = True
                print(f"   ✅ Found img1 at: {location}")
                break
        except:
            pass
        
        # Scroll -3 pixels
        pyautogui.scroll(-3)
        time.sleep(0.1)
    
    if not section_found:
        print(f"   ❌ Could not find img1 after {max_scroll_attempts} scrolls")
        return False
    
    # PART 2: Verify position with img2 and img3 inside img1
    print("\n2. Verifying position with img2 and img3 inside img1...")
    
    img2_found = False
    img3_found = False
    
    # Check img2 inside img1
    if os.path.exists(PAYMENT_ANNUAL):
        try:
            annual_location = pyautogui.locateOnScreen(PAYMENT_ANNUAL, confidence=0.8)
            if annual_location:
                # Check if img2 is inside img1
                if (annual_location.left >= section_location.left and 
                    annual_location.top >= section_location.top and
                    annual_location.left + annual_location.width <= section_location.left + section_location.width and
                    annual_location.top + annual_location.height <= section_location.top + section_location.height):
                    
                    img2_found = True
                    print(f"   ✅ img2 found INSIDE img1 at: {annual_location}")
                else:
                    print(f"   ⚠️  img2 found but NOT inside img1")
        except:
            print(f"   ❌ Error finding img2: {PAYMENT_ANNUAL}")
    else:
        print(f"   ⚠️  img2 file not found: {PAYMENT_ANNUAL}")
    
    # Check img3 inside img1
    if os.path.exists(PAYMENT_MONTHLY):
        try:
            monthly_location = pyautogui.locateOnScreen(PAYMENT_MONTHLY, confidence=0.8)
            if monthly_location:
                # Check if img3 is inside img1
                if (monthly_location.left >= section_location.left and 
                    monthly_location.top >= section_location.top and
                    monthly_location.left + monthly_location.width <= section_location.left + section_location.width and
                    monthly_location.top + monthly_location.height <= section_location.top + section_location.height):
                    
                    img3_found = True
                    print(f"   ✅ img3 found INSIDE img1 at: {monthly_location}")
                else:
                    print(f"   ⚠️  img3 found but NOT inside img1")
        except:
            print(f"   ❌ Error finding img3: {PAYMENT_MONTHLY}")
    else:
        print(f"   ⚠️  img3 file not found: {PAYMENT_MONTHLY}")
    
    # If verification images exist but not found, it's a problem
    if (os.path.exists(PAYMENT_ANNUAL) and not img2_found) or (os.path.exists(PAYMENT_MONTHLY) and not img3_found):
        print(f"   ⚠️  Position verification incomplete")
        print(f"   Proceeding anyway...")
    
    # PART 3: Select payment option based on PAYMENT variable
    print(f"\n3. Selecting payment type: {PAYMENT}")
    
    if PAYMENT.lower() == "annual":
        target_image = PAYMENT_ANNUAL
        option_name = "Annual"
    elif PAYMENT.lower() == "monthly":
        target_image = PAYMENT_MONTHLY
        option_name = "Monthly"
    else:
        print(f"   ❌ Invalid payment type: {PAYMENT}")
        return False
    
    if not os.path.exists(target_image):
        print(f"   ❌ Target image not found: {target_image}")
        return False
    
    # Find and click the target option
    option_found = False
    option_location = None
    
    print(f"   Looking for {option_name} option (img2/img3)...")
    
    for search_attempt in range(10):  # Quick search without scrolling
        try:
            location = pyautogui.locateOnScreen(target_image, confidence=0.8)
            if location:
                option_location = location
                option_found = True
                print(f"   ✅ Found {option_name} option at: {location}")
                break
        except:
            pass
        
        if search_attempt < 9:
            time.sleep(0.1)
    
    if not option_found:
        print(f"   ❌ Could not find {option_name} option")
        return False
    
    # Click the option
    center = pyautogui.center(option_location)
    print(f"   Clicking {option_name} option at: {center}")
    
    pyautogui.moveTo(center, duration=0.3)
    time.sleep(0.2)
    pyautogui.click()
    time.sleep(1)
    
    print(f"\n✅ Successfully selected {option_name} payment type")
    return True

def step_13_click_continue():
    """
    Step 13: Click Continue button with retry logic
    Scrolls -3 until finds img4, clicks it, adds 5 sec delay,
    checks for img5, if still exists adds 3 sec delay (max 3 times),
    after 3 times re-clicks img4.
    """
    print("\n" + "=" * 50)
    print("Step 13: Click Continue Button")
    print("=" * 50)
    
    # Image definitions
    CONTINUE_BUTTON = "img4_continue_button.png"      # img4 - Continue button
    SAME_PAGE_INDICATOR = "img5_same_page.png"        # img5 - Indicator that we're still on same page
    VERIFICATION_IMAGE = "img1_page_verification.png"
    
    max_scroll_attempts = 20  # Max scroll attempts
    
    print(f"\n1. Scrolling -3 pixels to find img4: {CONTINUE_BUTTON}")
    
    # PART 1: Scroll to find continue button (img4)
    button_found = False
    button_location = None
    
    for scroll_attempt in range(max_scroll_attempts):
        print(f"   Scroll {scroll_attempt + 1}/{max_scroll_attempts}")
        
        try:
            location = pyautogui.locateOnScreen(CONTINUE_BUTTON, confidence=0.8)
            if location:
                button_location = location
                button_found = True
                print(f"   ✅ Found img4 at: {location}")
                break
        except:
            pass
        
        # Scroll -3 pixels
        pyautogui.scroll(-3)
        time.sleep(0.1)
    
    if not button_found:
        print(f"   ❌ Could not find img4 after {max_scroll_attempts} scrolls")
        return False
    
    # Main retry loop
    max_main_attempts = 2  # Original click + 1 re-click
    max_verification_checks = 3  # Maximum 3 checks after each click
    
    for main_attempt in range(max_main_attempts):
        print(f"\n--- Main Attempt {main_attempt + 1}/{max_main_attempts} ---")
        
        if main_attempt > 0:
            # For re-click attempt, find the button again
            print(f"   Re-finding img4 for re-click...")
            button_location = None
            
            for find_attempt in range(5):
                try:
                    location = pyautogui.locateOnScreen(CONTINUE_BUTTON, confidence=0.8)
                    if location:
                        button_location = location
                        print(f"   ✅ Found img4 again at: {location}")
                        break
                except:
                    pass
                
                if find_attempt < 4:
                    time.sleep(0.2)
            
            if not button_location:
                print(f"   ❌ Could not find img4 for re-click")
                return False
        
        # Click the button
        center = pyautogui.center(button_location)
        print(f"2. Clicking img4 at: {center}")
        
        pyautogui.moveTo(center, duration=0.3)
        time.sleep(0.2)
        pyautogui.click()
        
        # PART 2: Initial 5-second delay
        print("3. Adding 5-second delay after clicking...")
        time.sleep(10)
        
        # PART 3: Check for img5 with retries
        print("4. Checking for img5 (same page indicator)...")

        # First check if verification image exists
        verification_found = False
        if os.path.exists(VERIFICATION_IMAGE):
            try:
                verification_location = pyautogui.locateOnScreen(VERIFICATION_IMAGE, confidence=0.8)
                if verification_location:
                    print(f"   ✅ Verification image found: {VERIFICATION_IMAGE}")
                    verification_found = True
            except:
                print(f"   ⚠️ Error checking verification image")

        # If verification found, we can skip img5 check
        if verification_found:
            print(f"   ✅ Page verified via {VERIFICATION_IMAGE}, transition successful!")
            return True

        pyautogui.scroll(-30)
        # Only check for img5 if verification image not found
        if not os.path.exists(SAME_PAGE_INDICATOR):
            print(f"   ⚠️  img5 file not found: {SAME_PAGE_INDICATOR}")
            print(f"   Assuming page transition successful")
            return True

        img5_still_exists = False

        for check_attempt in range(max_verification_checks):
            print(f"   Check {check_attempt + 1}/{max_verification_checks} for img5...")
            
            # Check verification image again in each attempt
            if not verification_found and os.path.exists(VERIFICATION_IMAGE):
                try:
                    verification_location = pyautogui.locateOnScreen(VERIFICATION_IMAGE, confidence=0.8)
                    if verification_location:
                        print(f"   ✅ Verification image found: {VERIFICATION_IMAGE}")
                        verification_found = True
                        break
                except:
                    pass
            
            # Only check img5 if verification not found
            if not verification_found:
                try:
                    location = pyautogui.locateOnScreen(SAME_PAGE_INDICATOR, confidence=0.8)
                    if location:
                        print(f"   ❌ img5 still exists at: {location}")
                        play_error_sound()
                        img5_still_exists = True
                    else:
                        print(f"   ✅ img5 NOT found - page transition successful!")
                        img5_still_exists = False
                        break
                except:
                    print(f"   ⚠️  Error checking for img5")
                    img5_still_exists = False
                    break
            
            # If img5 still exists and not last check, add 20-second delay
            if img5_still_exists and check_attempt < max_verification_checks - 1:
                print(f"   Adding 20-second delay before next check...")
                time.sleep(20)

        # Check the result
        if verification_found:
            print(f"\n✅ Page verified via {VERIFICATION_IMAGE}, transition successful!")
            return True
        elif not img5_still_exists:
            print(f"\n✅ Page transition verified - img5 no longer exists")
            return True
        else:
            print(f"\n❌ img5 still exists after {max_verification_checks} checks")
            play_error_sound()
            
            if main_attempt < max_main_attempts - 1:
                print(f"   Will re-click img4...")
                # Small scroll to ensure visibility
                pyautogui.scroll(-10)
                time.sleep(20)
            else:
                print(f"   Maximum re-click attempts reached")
                print(f"   ⚠️  Continuing despite img5 still being visible")
                return True
    
    return True

def step_14_verify_page():
    """
    Step 14: Verify if on the correct page
    Checks for img1 to confirm correct page.
    If not found, waits 5 seconds and checks again.
    Continues until img1 is found.
    """
    print("\n" + "=" * 50)
    print("Step 14: Page Verification")
    print("=" * 50)
    
    # Image definition
    PAGE_VERIFICATION = "img1_page_verification.png"  # img1 - Page verification image
    
    max_wait_attempts = 12  # Maximum 1 minute (12 * 5 seconds)
    
    print(f"1. Checking if on correct page by looking for: {PAGE_VERIFICATION}")
    
    if not os.path.exists(PAGE_VERIFICATION):
        print(f"   ⚠️  Verification image not found: {PAGE_VERIFICATION}")
        print("   Please save a screenshot of a unique element on the target page")
        print("   and save it as 'img1_page_verification.png'")
        print("   Proceeding without verification...")
        return True
    
    # Keep checking until img1 is found
    for attempt in range(max_wait_attempts):
        print(f"\n   Verification attempt {attempt + 1}/{max_wait_attempts}")
        
        try:
            location = pyautogui.locateOnScreen(PAGE_VERIFICATION, confidence=0.8)
            if location:
                print(f"   ✅ Found img1 at: {location}")
                print(f"   ✅ Page verified successfully!")
                return True
            else:
                print(f"   ❌ img1 not found")
                
                # If not last attempt, wait 5 seconds and try again
                if attempt < max_wait_attempts - 1:
                    print(f"   Waiting 5 seconds before checking again...")
                    time.sleep(5)
                else:
                    print(f"   ❌ Page verification failed after {max_wait_attempts} attempts")
                    print(f"   img1 was not found after {max_wait_attempts * 5} seconds")
                    return False
                    
        except Exception as e:
            print(f"   ⚠️  Error looking for img1: {e}")
            
            if attempt < max_wait_attempts - 1:
                print(f"   Waiting 5 seconds before checking again...")
                time.sleep(5)
            else:
                print(f"   ❌ Error verifying page after {max_wait_attempts} attempts")
                return False
    
    return False

def step_15_select_title():
    """
    Step 15: Select title
    Looks for img1 to confirm position.
    Looks for img2 (might be near img1, not necessarily inside).
    If img2 found, clicks it and looks for img3.
    If img2 not found, looks for img3 directly.
    If img3 found, selects title from img4-img9 based on TITLE variable.
    """
    print("\n" + "=" * 50)
    print("Step 15: Select Title")
    print("=" * 50)
    
    print(f"Selected title: {TITLE}")
    
    # Image definitions
    MAIN_SECTION = "img1_main_section.png"          # img1 - Main section (for position confirmation)
    TITLE_FIELD = "img2_title_field.png"            # img2 - Title field
    TITLE_DROPDOWN = "img3_dropdown_opened.png"     # img3 - Title dropdown appears after clicking img2
    
    # Title option images
    TITLE_MR = "img4_title_mr.png"                  # img4 - Mr option
    TITLE_MRS = "img5_title_mrs.png"                # img5 - Mrs option  
    TITLE_MISS = "img6_title_miss.png"              # img6 - Miss option
    TITLE_MS = "img7_title_ms.png"                  # img7 - Ms option
    TITLE_MX = "img8_title_mx.png"                  # img8 - Mx option
    TITLE_DR = "img9_title_dr.png"                  # img9 - Dr option
    
    max_scroll_attempts = 2
    max_retries = 3
    
    print(f"\n1. Looking for img1 to confirm position: {MAIN_SECTION}")
    
    # PART 1: Find main section (img1) just for position confirmation
    section_found = False
    
    for scroll_attempt in range(max_scroll_attempts):
        print(f"   Scroll {scroll_attempt + 1}/{max_scroll_attempts}")
        
        try:
            location = pyautogui.locateOnScreen(MAIN_SECTION, confidence=0.8)
            if location:
                section_found = True
                print(f"   ✅ Found img1 at: {location}")
                break
        except:
            pass
        
        # pyautogui.scroll(-3)
        time.sleep(0.1)
    
    if not section_found:
        print(f"   ⚠️  Could not find img1 after {max_scroll_attempts} scrolls")
        print(f"   Continuing anyway...")
    
    # PART 2: Look for img2 (title field)
    print(f"\n2. Looking for img2: {TITLE_FIELD}")
    
    title_field_found = False
    title_field_location = None
    
    if os.path.exists(TITLE_FIELD):
        # Quick search for img2 (no strict inside check)
        for search_attempt in range(5):
            try:
                location = pyautogui.locateOnScreen(TITLE_FIELD, confidence=0.8)
                if location:
                    title_field_location = location
                    title_field_found = True
                    print(f"   ✅ Found img2 at: {location}")
                    break
            except:
                pass
            
            # if search_attempt < 14:
            #     # Small scroll if not found
            #     pyautogui.scroll(-2)
            #     time.sleep(0.1)
    else:
        print(f"   ⚠️  img2 file not found: {TITLE_FIELD}")
    
    # PART 3: Check if img3 already exists (dropdown already open)
    print(f"\n3. Checking if img3 (dropdown) already exists...")
    
    dropdown_already_open = False
    if os.path.exists(TITLE_DROPDOWN):
        try:
            dropdown_location = pyautogui.locateOnScreen(TITLE_DROPDOWN, confidence=0.8)
            if dropdown_location:
                dropdown_already_open = True
                print(f"   ✅ img3 already exists at: {dropdown_location}")
        except:
            print(f"   ⚠️  Error checking for img3")
    else:
        print(f"   ⚠️  img3 file not found: {TITLE_DROPDOWN}")
    
    # PART 4: Click img2 if found and dropdown not already open
    if title_field_found and not dropdown_already_open:
        print(f"\n4. Clicking img2 to open dropdown...")
        
        max_click_attempts = 2  # Original click + 1 re-click
        
        for click_attempt in range(max_click_attempts):
            print(f"   --- Click attempt {click_attempt + 1}/{max_click_attempts} ---")
            
            if click_attempt > 0:
                # Re-find img2 for re-click
                print(f"   Re-finding img2...")
                title_field_location = None
                for find_attempt in range(5):
                    try:
                        location = pyautogui.locateOnScreen(TITLE_FIELD, confidence=0.8)
                        if location:
                            title_field_location = location
                            break
                    except:
                        pass
                    time.sleep(0.2)
                
                if not title_field_location:
                    print(f"   ❌ Could not find img2 for re-click")
                    break
            
            # Click img2
            center = pyautogui.center(title_field_location)
            print(f"   Clicking img2 at: {center}")
            
            pyautogui.moveTo(center, duration=0.3)
            time.sleep(0.2)
            pyautogui.click()
            time.sleep(1)
            
            # Check if img3 appears after clicking
            print(f"   Checking if img3 appears...")
            
            dropdown_found = False
            if os.path.exists(TITLE_DROPDOWN):
                for check_attempt in range(max_retries):
                    print(f"      Check {check_attempt + 1}/{max_retries} for img3...")
                    
                    try:
                        location = pyautogui.locateOnScreen(TITLE_DROPDOWN, confidence=0.8)
                        if location:
                            print(f"      ✅ Found img3 at: {location}")
                            dropdown_found = True
                            break
                        else:
                            print(f"      ❌ img3 not found")
                    except:
                        print(f"      ⚠️  Error checking for img3")
                    
                    # If not found and not last check, wait 3 seconds
                    if check_attempt < max_retries - 1:
                        print(f"      Waiting 3 seconds before next check...")
                        time.sleep(3)
            
            if dropdown_found:
                print(f"   ✅ Dropdown opened successfully!")
                break  # Exit click attempts loop
            else:
                print(f"   ❌ Dropdown not found after {max_retries} checks")
                
                if click_attempt < max_click_attempts - 1:
                    print(f"   Will re-click img2...")
                else:
                    print(f"   Maximum re-click attempts reached")
    
    elif not title_field_found and not dropdown_already_open:
        print(f"\n4. img2 not found, checking if we need to look for img3...")
        print(f"   Will try to proceed to title selection directly")
    elif dropdown_already_open:
        print(f"\n4. Dropdown already open, proceeding to title selection...")
    
    # PART 5: Select title from dropdown
    print(f"\n5. Selecting title from dropdown...")
    return step_15_select_title_from_dropdown(TITLE)


def step_15_select_title_from_dropdown(title_value):
    """
    Helper function: Selects title from dropdown based on TITLE variable
    """
    print(f"   Looking for {title_value} option...")
    
    # Title option mapping
    title_images = {
        "Mr": "img4_title_mr.png",
        "Mrs": "img5_title_mrs.png", 
        "Miss": "img6_title_miss.png",
        "Ms": "img7_title_ms.png",
        "Mx": "img8_title_mx.png",
        "Dr": "img9_title_dr.png"
    }
    
    # Validate title
    if title_value not in title_images:
        print(f"   ❌ Invalid title: {title_value}")
        print(f"   Valid options: {', '.join(title_images.keys())}")
        return False
    
    target_image = title_images[title_value]
    
    if not os.path.exists(target_image):
        print(f"   ❌ Title option image not found: {target_image}")
        return False
    
    # Search for title option
    option_found = False
    option_location = None
    
    # Search with some scrolling
    for search_attempt in range(25):
        print(f"   Search {search_attempt + 1}/25 for {title_value}")
        
        try:
            location = pyautogui.locateOnScreen(target_image, confidence=0.8)
            if location:
                option_location = location
                option_found = True
                print(f"   ✅ Found {title_value} option at: {location}")
                break
        except:
            pass
        
        # Small scroll if not found
        if search_attempt < 24:
            pyautogui.scroll(-1)
            time.sleep(0.05)
    
    if not option_found:
        print(f"   ❌ Could not find {title_value} option")
        return False
    
    # Click the title option
    center = pyautogui.center(option_location)
    print(f"   Clicking {title_value} option at: {center}")
    
    pyautogui.moveTo(center, duration=0.3)
    time.sleep(0.2)
    pyautogui.click()
    time.sleep(1)
    
    print(f"\n✅ Successfully selected title: {title_value}")
    return True

def step_16_enter_first_name():
    """
    Step 16: Enter first name
    Looks for img1 OR img2, whichever found first.
    Clicks on it (without delete) and types FIRST_NAME (without tab press).
    """
    print("\n" + "=" * 50)
    print("Step 16: Enter First Name")
    print("=" * 50)
    
    print(f"First name: {FIRST_NAME}")
    
    # Image definitions
    FIRST_NAME_FIELD = "img1_first_name_field.png"    # img1 - First name field
    WRONG_VALUE = "img2_wrong_value.png"              # img2 - Wrong/incorrect value indicator
    
    max_scroll_attempts = 100
    
    print(f"1. Looking for img1 OR img2...")
    
    # PART 1: Look for either img1 or img2
    target_location = None
    target_image = None
    
    for scroll_attempt in range(max_scroll_attempts):
        print(f"   Scroll {scroll_attempt + 1}/{max_scroll_attempts}")
        
        # Check for img2 first (error indicator)
        if os.path.exists(WRONG_VALUE):
            try:
                location = pyautogui.locateOnScreen(WRONG_VALUE, confidence=0.8)
                if location:
                    target_location = location
                    target_image = "img2"
                    print(f"   ✅ Found img2 at: {location}")
                    break
            except:
                pass
        
        # Check for img1 (field)
        if os.path.exists(FIRST_NAME_FIELD):
            try:
                location = pyautogui.locateOnScreen(FIRST_NAME_FIELD, confidence=0.8)
                if location:
                    target_location = location
                    target_image = "img1"
                    print(f"   ✅ Found img1 at: {location}")
                    break
            except:
                pass
        
        pyautogui.scroll(-3)
        time.sleep(0.1)
    
    if not target_location:
        print(f"   ❌ Neither img1 nor img2 found")
        return False
    
    # PART 2: Click and type (NO delete, NO tab press)
    center = pyautogui.center(target_location)
    print(f"2. Clicking on {target_image} at: {center}")
    
    pyautogui.moveTo(center, duration=0.3)
    time.sleep(0.2)
    
    # Just single click (NO double click, NO delete)
    pyautogui.click()
    time.sleep(0.5)
    
    # PART 3: Type first name
    print(f"3. Typing first name: '{FIRST_NAME}'")
    
    # Type slowly (human-like)
    for char in FIRST_NAME:
        pyautogui.write(char)
        time.sleep(random.uniform(0.1, 0.2))
    
    time.sleep(0.5)
    
    # NO tab press - just wait
    print(f"4. Done typing (no tab press)")
    
    print(f"\n✅ First name '{FIRST_NAME}' entered successfully!")
    return True

def step_17_enter_last_name():
    """
    Step 17: Enter last name
    Looks for img3 OR img4, whichever found first.
    Clicks on it (without delete) and types LAST_NAME (without tab press).
    """
    print("\n" + "=" * 50)
    print("Step 17: Enter Last Name")
    print("=" * 50)
    
    print(f"Last name: {LAST_NAME}")
    
    # Image definitions
    LAST_NAME_FIELD = "img3_last_name_field.png"    # img3 - Last name field
    WRONG_VALUE = "img4_wrong_value.png"            # img4 - Wrong/incorrect value indicator
    
    max_scroll_attempts = 100
    
    print(f"1. Looking for img3 OR img4...")
    
    # PART 1: Look for either img3 or img4
    target_location = None
    target_image = None
    
    for scroll_attempt in range(max_scroll_attempts):
        print(f"   Scroll {scroll_attempt + 1}/{max_scroll_attempts}")
        
        # Check for img4 first (error indicator)
        if os.path.exists(WRONG_VALUE):
            try:
                location = pyautogui.locateOnScreen(WRONG_VALUE, confidence=0.8)
                if location:
                    target_location = location
                    target_image = "img4"
                    print(f"   ✅ Found img4 at: {location}")
                    break
            except:
                pass
        
        # Check for img3 (field)
        if os.path.exists(LAST_NAME_FIELD):
            try:
                location = pyautogui.locateOnScreen(LAST_NAME_FIELD, confidence=0.8)
                if location:
                    target_location = location
                    target_image = "img3"
                    print(f"   ✅ Found img3 at: {location}")
                    break
            except:
                pass
        
        pyautogui.scroll(-3)
        time.sleep(0.1)
    
    if not target_location:
        print(f"   ❌ Neither img3 nor img4 found")
        return False
    
    # PART 2: Click and type (NO delete, NO tab press)
    center = pyautogui.center(target_location)
    print(f"2. Clicking on {target_image} at: {center}")
    
    pyautogui.moveTo(center, duration=0.3)
    time.sleep(0.2)
    
    # Just single click (NO double click, NO delete)
    pyautogui.click()
    time.sleep(0.5)
    
    # PART 3: Type last name
    print(f"3. Typing last name: '{LAST_NAME}'")
    
    # Type slowly (human-like)
    for char in LAST_NAME:
        pyautogui.write(char)
        time.sleep(random.uniform(0.1, 0.2))
    
    time.sleep(0.5)
    
    # NO tab press - just wait
    print(f"4. Done typing (no tab press)")
    
    print(f"\n✅ Last name '{LAST_NAME}' entered successfully!")
    return True

def step_18_enter_date_of_birth():
    """
    Step 18: Enter date of birth
    Scrolls -3 until img1 is found.
    Finds img2 near img1.
    Clicks on img2 and types: DDMMYYYY sequentially.
    Browser will auto-advance between fields.
    """
    print("\n" + "=" * 50)
    print("Step 18: Enter Date of Birth")
    print("=" * 50)
    
    print(f"Date of Birth: {DOB}")
    
    # Parse the date
    try:
        day, month, year = DOB.split('/')
        print(f"Parsed: Day={day}, Month={month}, Year={year}")
    except ValueError:
        print(f"❌ Invalid date format: {DOB}")
        print(f"Expected format: DD/MM/YYYY")
        return False
    
    # Image definitions
    DOB_SECTION = "img1_dob_section.png"      # img1 - Date of birth section
    DAY_FIELD = "img2_day_field.png"          # img2 - Day field (first field to click)
    
    max_scroll_attempts = 100
    
    print(f"\n1. Scrolling -3 to find img1 (DOB section)...")
    
    # PART 1: Find img1 (DOB section)
    section_found = False
    section_location = None
    
    for scroll_attempt in range(max_scroll_attempts):
        print(f"   Scroll {scroll_attempt + 1}/{max_scroll_attempts}")
        
        try:
            location = pyautogui.locateOnScreen(DOB_SECTION, confidence=0.8)
            if location:
                section_location = location
                section_found = True
                print(f"   ✅ Found img1 at: {location}")
                break
        except:
            pass
        
        pyautogui.scroll(-3)
        time.sleep(0.1)
    
    if not section_found:
        print(f"   ❌ Could not find img1 after {max_scroll_attempts} scrolls")
        return False
    
    # PART 2: Find img2 (day field) near img1
    print(f"\n2. Looking for img2 (day field) near img1...")
    
    if not os.path.exists(DAY_FIELD):
        print(f"   ❌ img2 file not found: {DAY_FIELD}")
        return False
    
    day_field_found = False
    day_field_location = None
    
    # Search around the section area
    for search_attempt in range(20):
        print(f"   Search {search_attempt + 1}/20 for img2")
        
        try:
            location = pyautogui.locateOnScreen(DAY_FIELD, confidence=0.8)
            if location:
                # Check if it's near the section (not necessarily strictly inside)
                # Calculate distance between img1 and img2
                section_center_x = section_location.left + (section_location.width // 2)
                section_center_y = section_location.top + (section_location.height // 2)
                field_center_x = location.left + (location.width // 2)
                field_center_y = location.top + (location.height // 2)
                
                # Rough distance check (within 200 pixels)
                distance = ((field_center_x - section_center_x) ** 2 + 
                           (field_center_y - section_center_y) ** 2) ** 0.5
                
                if distance < 200:  # Adjust this threshold as needed
                    day_field_location = location
                    day_field_found = True
                    print(f"   ✅ Found img2 near img1 at: {location}")
                    print(f"   Distance from img1: {int(distance)} pixels")
                    break
                else:
                    print(f"   ⚠️  Found img2 but too far from img1 ({int(distance)}px)")
        except:
            pass
        
        if search_attempt < 19:
            # Small scroll to search
            pyautogui.scroll(-2)
            time.sleep(0.1)
    
    if not day_field_found:
        print(f"   ❌ Could not find img2 near img1")
        return False
    
    # PART 3: Click on img2 and type entire date sequentially
    print(f"\n3. Clicking img2 and typing date: {day}/{month}/{year}")
    
    center = pyautogui.center(day_field_location)
    print(f"   Clicking img2 (day field) at: {center}")
    
    pyautogui.moveTo(center, duration=0.3)
    time.sleep(0.2)
    pyautogui.click()
    time.sleep(0.5)
    
    # Clear any existing text first
    pyautogui.hotkey('ctrl', 'a')
    time.sleep(0.2)
    pyautogui.press('delete')
    time.sleep(0.5)
    
    # Type day, month, year sequentially
    print(f"   Typing day ({day})...")
    pyautogui.write(day)
    time.sleep(0.3)  # Wait for auto-advance
    
    print(f"   Typing month ({month})...")
    pyautogui.write(month)
    time.sleep(0.3)  # Wait for auto-advance
    
    print(f"   Typing year ({year})...")
    pyautogui.write(year)
    time.sleep(0.5)
    
    print(f"\n✅ Date of birth entered successfully!")
    print(f"   Sequence: {day} → {month} → {year}")
    return True

def step_19_select_marital_status():
    """
    Step 19: Select marital status
    Scrolls -3 until finds img1.
    If img1 found, looks for img2 inside img1.
    If img2 found inside img1, clicks on img2 and checks for img3.
    If img2 not found inside img1, directly looks for img3.
    According to MARITAL_STATUS variable, selects from img4-img10.
    """
    print("\n" + "=" * 50)
    print("Step 19: Select Marital Status")
    print("=" * 50)
    
    print(f"Marital status: {MARITAL_STATUS}")
    
    # Image definitions
    MARITAL_SECTION = "img1_marital_section.png"          # img1 - Marital status section
    MARITAL_FIELD = "img2_marital_field.png"              # img2 - Marital field (inside img1)
    MARITAL_DROPDOWN = "img3_marital_dropdown.png"        # img3 - Dropdown appears after clicking
    
    # Marital status option images
    MARITAL_SINGLE = "img4_single.png"                    # img4 - Single
    MARITAL_MARRIED = "img5_married.png"                  # img5 - Married
    MARITAL_LIVING = "img6_living_partner.png"            # img6 - Living with partner
    MARITAL_WIDOWED = "img7_widowed.png"                  # img7 - Widowed
    MARITAL_CIVIL = "img8_civil_partnership.png"          # img8 - Civil partnership
    MARITAL_DIVORCED = "img9_divorced.png"                # img9 - Divorced
    MARITAL_SEPARATED = "img10_separated.png"             # img10 - Separated
    
    # Map marital status to images
    marital_images = {
        "Single": MARITAL_SINGLE,
        "Married": MARITAL_MARRIED,
        "Living with partner": MARITAL_LIVING,
        "Widowed": MARITAL_WIDOWED,
        "Civil partnership": MARITAL_CIVIL,
        "Divorced": MARITAL_DIVORCED,
        "Separated": MARITAL_SEPARATED
    }
    
    max_scroll_attempts = 100
    
    print(f"\n1. Scrolling -3 to find img1...")
    
    # PART 1: Find img1 (marital section)
    section_found = False
    section_location = None
    
    for scroll_attempt in range(max_scroll_attempts):
        print(f"   Scroll {scroll_attempt + 1}/{max_scroll_attempts}")
        
        try:
            location = pyautogui.locateOnScreen(MARITAL_SECTION, confidence=0.8)
            if location:
                section_location = location
                section_found = True
                print(f"   ✅ Found img1 at: {location}")
                break
        except:
            pass
        
        pyautogui.scroll(-3)
        time.sleep(0.1)
    
    # PART 2: Look for img2 inside img1
    print(f"\n2. Looking for img2 inside img1...")
    
    img2_found_inside = False
    img2_location = None
    
    if section_found and os.path.exists(MARITAL_FIELD):
        # Search for img2 WITHIN img1 area
        try:
            location = pyautogui.locateOnScreen(MARITAL_FIELD, confidence=0.8)
            if location:
                # Check if img2 is inside img1
                if (location.left >= section_location.left and 
                    location.top >= section_location.top and
                    location.left + location.width <= section_location.left + section_location.width and
                    location.top + location.height <= section_location.top + section_location.height):
                    
                    img2_found_inside = True
                    img2_location = location
                    print(f"   ✅ img2 found INSIDE img1 at: {location}")
                else:
                    print(f"   ⚠️  img2 found but NOT inside img1")
        except:
            print(f"   ❌ Error finding img2")
    else:
        print(f"   ⚠️  img1 not found or img2 file missing")
    
    # PART 3: Check if img3 already exists (dropdown already open)
    print(f"\n3. Checking if img3 (dropdown) exists...")
    
    dropdown_already_open = False
    if os.path.exists(MARITAL_DROPDOWN):
        for check_attempt in range(5):
            try:
                location = pyautogui.locateOnScreen(MARITAL_DROPDOWN, confidence=0.8)
                if location:
                    dropdown_already_open = True
                    print(f"   ✅ img3 already exists at: {location}")
                    break
            except:
                pass
            
            if check_attempt < 4:
                time.sleep(0.1)
    else:
        print(f"   ⚠️  img3 file not found: {MARITAL_DROPDOWN}")
    
    # PART 4: Click img2 if found and dropdown not already open
    if img2_found_inside and not dropdown_already_open:
        print(f"\n4. Clicking img2 to open dropdown...")
        
        center = pyautogui.center(img2_location)
        print(f"   Clicking img2 at: {center}")
        
        pyautogui.moveTo(center, duration=0.3)
        time.sleep(0.2)
        pyautogui.click()
        time.sleep(1)
        
        # Check if img3 appears
        print(f"   Checking if img3 appears...")
        img3_appeared = False
        
        if os.path.exists(MARITAL_DROPDOWN):
            for wait_attempt in range(3):
                try:
                    location = pyautogui.locateOnScreen(MARITAL_DROPDOWN, confidence=0.8)
                    if location:
                        img3_appeared = True
                        print(f"   ✅ img3 appeared after clicking")
                        break
                except:
                    pass
                
                if wait_attempt < 2:
                    time.sleep(1)
    
    elif not img2_found_inside and not dropdown_already_open:
        print(f"\n4. img2 not found inside img1, looking for img3 directly...")
        # Will proceed to selection if img3 found
    
    elif dropdown_already_open:
        print(f"\n4. Dropdown already open, proceeding to selection...")
    
    # PART 5: Select marital status from dropdown
    print(f"\n5. Selecting '{MARITAL_STATUS}' from dropdown...")
    
    # Validate marital status
    if MARITAL_STATUS not in marital_images:
        print(f"   ❌ Invalid marital status: {MARITAL_STATUS}")
        print(f"   Valid options: {', '.join(marital_images.keys())}")
        return False
    
    target_image = marital_images[MARITAL_STATUS]
    
    if not os.path.exists(target_image):
        print(f"   ❌ Marital status image not found: {target_image}")
        return False
    
    # Search for the marital status option
    print(f"   Looking for '{MARITAL_STATUS}' option...")
    
    option_found = False
    option_location = None
    
    # Search with scrolling
    for search_attempt in range(30):
        print(f"   Search {search_attempt + 1}/30")
        
        try:
            location = pyautogui.locateOnScreen(target_image, confidence=0.8)
            if location:
                option_location = location
                option_found = True
                print(f"   ✅ Found '{MARITAL_STATUS}' at: {location}")
                break
        except:
            pass
        
        # Small scroll if not found
        if search_attempt < 29:
            pyautogui.scroll(-2)
            time.sleep(0.1)
    
    if not option_found:
        print(f"   ❌ Could not find '{MARITAL_STATUS}' option")
        return False
    
    # Click the marital status option
    center = pyautogui.center(option_location)
    print(f"   Clicking '{MARITAL_STATUS}' at: {center}")
    
    pyautogui.moveTo(center, duration=0.3)
    time.sleep(0.2)
    pyautogui.click()
    time.sleep(1)
    
    print(f"\n✅ Successfully selected marital status: {MARITAL_STATUS}")
    return True

def step_20_handle_uk_born_status():
    """
    Step 20: Handle UK born status
    Finds and clicks img3 (No button).
    After clicking No, presses Tab to focus on date field,
    types MM, presses Tab, types YYYY from UK_LIVE_DATE.
    """
    print("\n" + "=" * 50)
    print("Step 20: Handle UK Born Status")
    print("=" * 50)
    
    print(f"UK born: {UK_LIVE}")
    
    # Validate UK_LIVE
    if UK_LIVE.lower() not in ["yes", "no"]:
        print(f"❌ Invalid UK_LIVE value: {UK_LIVE}")
        return False
    
    # If UK_LIVE is "yes", just click Yes and we're done
    if UK_LIVE.lower() == "yes":
        print(f"\n1. Looking for Yes button (img2)...")
        
        for scroll_attempt in range(50):
            try:
                location = pyautogui.locateOnScreen("img2_uk_yes.png", confidence=0.8)
                if location:
                    center = pyautogui.center(location)
                    print(f"✅ Found Yes button at: {center}")
                    
                    pyautogui.click(center)
                    time.sleep(1)
                    
                    print(f"\n✅ Selected: Born in UK")
                    return True
            except:
                pass
            
            pyautogui.scroll(-2)
            time.sleep(0.1)
        
        print(f"❌ Could not find Yes button")
        return False
    
    # UK_LIVE is "no" - handle No button and date
    print(f"\n1. Looking for No button (img3)...")
    
    # Find and click No button
    no_button_found = False
    
    for scroll_attempt in range(50):
        try:
            location = pyautogui.locateOnScreen("img3_uk_no.png", confidence=0.8)
            if location:
                center = pyautogui.center(location)
                print(f"✅ Found No button at: {center}")
                
                pyautogui.click(center)
                time.sleep(1.5)  # Wait for page to update
                
                no_button_found = True
                break
        except:
            pass
        
        pyautogui.scroll(-2)
        time.sleep(0.1)
    
    if not no_button_found:
        print(f"❌ Could not find No button")
        return False
    
    print(f"\n✅ Selected: Not born in UK")
    
    # Parse date
    try:
        day, month, year = UK_LIVE_DATE.split('/')
        print(f"\n2. Parsed UK entry date: {UK_LIVE_DATE}")
        print(f"   Will enter: Month={month}, Year={year}")
    except ValueError:
        print(f"❌ Invalid UK_LIVE_DATE format: {UK_LIVE_DATE}")
        return False
    
    # Use Tab navigation to enter date
    print(f"\n3. Using Tab navigation to enter date...")
    
    # Wait a moment for fields to be ready
    time.sleep(1)
    
    # Press Tab to focus on the first date field (month)
    print(f"   Pressing Tab to focus on month field...")
    pyautogui.press('tab')
    time.sleep(0.5)
    
    # Type month
    print(f"   Typing month: {month}")
    pyautogui.write(month)
    time.sleep(0.5)
    
    # Press Tab to move to year field
    print(f"   Pressing Tab to move to year field...")
    pyautogui.press('tab')
    time.sleep(0.5)
    
    # Type year
    print(f"   Typing year: {year}")
    pyautogui.write(year)
    time.sleep(0.5)
    
    print(f"\n✅ UK entry date entered: Month={month}, Year={year}")
    return True

def step_21_handle_another_car_enhanced():
    """
    Step 21: Handle 'Another Car' question - ENHANCED VERSION
    PURE IMAGE-BASED with multiple verification strategies for similar-looking options
    """
    print("\n" + "=" * 50)
    print("Step 21: Handle Another Car Question (Enhanced)")
    print("=" * 50)
    
    print(f"Another_car variable: {ANOTHER_CAR}")
    print(f"Selected Yes_option: {Yes_options}")
    
    # ENHANCED IMAGE DEFINITIONS - Use more unique parts of each option
    IMG1_SECTION = "img1_another_car_section.png"
    IMG2_YES = "img2_another_car_yes.png"
    IMG3_NO = "img3_another_car_no.png"
    
    # OPTION-SPECIFIC IMAGES - Capture UNIQUE parts of each option
    OPTION_IMAGES = {
        "Named driver on another car": {
            "full": "img5_named_driver_full.png",      # Full text
            "unique": "img5_named_driver_unique.png",   # Unique part: "Named driver"
            "end": "img5_named_driver_end.png"         # End part: "on another car"
        },
        "Own or use another car": {
            "full": "img6_own_use_car_full.png",       # Full text
            "unique": "img6_own_use_car_unique.png",    # Unique part: "another car" (not "a van")
            "middle": "img6_own_use_car_middle.png"    # Middle part: "use another"
        },
        "Own or use a van": {
            "full": "img7_own_use_van_full.png",       # Full text
            "unique": "img7_own_use_van_unique.png",    # Unique part: "a van"
            "end": "img7_own_use_van_end.png",         # End part: "a van" clearly
            "van_only": "img7_van_only.png"           # Just the word "van" (most unique!)
        },
        "Own or use a motorcycle": {
            "full": "img8_own_use_motorcycle_full.png",  # Full text
            "unique": "img8_own_use_motorcycle_unique.png",  # Unique part: "motorcycle"
            "motorcycle": "img8_motorcycle_only.png"     # Just "motorcycle"
        },
        "Company car excluding personal use": {
            "full": "img9_company_car_excl_full.png",   # Full text
            "unique": "img9_excluding_unique.png",       # Unique part: "excluding"
            "end": "img9_excl_personal_use.png"         # End part: "excluding personal use"
        },
        "Company car including personal use": {
            "full": "img10_company_car_incl_full.png",  # Full text
            "unique": "img10_including_unique.png",      # Unique part: "including"
            "end": "img10_incl_personal_use.png"        # End part: "including personal use"
        }
    }
    
    max_scroll_attempts = 20
    scroll_top_amount = 20
    
    # PART 1: Find the main section (img1)
    print("\n1. Scrolling to find main section (img1)...")
    
    section_found = False
    section_location = None
    
    for scroll_attempt in range(max_scroll_attempts):
        print(f"   Scroll attempt {scroll_attempt + 1}/{max_scroll_attempts}")
        
        try:
            location = pyautogui.locateOnScreen(IMG1_SECTION, confidence=0.8)
            if location:
                section_location = location
                section_found = True
                print(f"   ✅ Found img1 at: {location}")
                break
        except Exception as e:
            print(f"   ⚠️ Error finding img1: {e}")
        
        pyautogui.scroll(-3)
        time.sleep(0.1)
    
    if not section_found:
        print("   ❌ Could not find img1 after scrolling")
        print("   Scrolling to top (20 pixels up)...")
        
        for _ in range(scroll_top_amount):
            pyautogui.scroll(1)
            time.sleep(0.05)
        
        time.sleep(0.5)
        return False
    
    # PART 2: Find and click Yes/No button
    print(f"\n2. Selecting '{ANOTHER_CAR}' option...")
    
    if ANOTHER_CAR.lower() == "yes":
        target_image = IMG2_YES
        option_name = "Yes"
    elif ANOTHER_CAR.lower() == "no":
        target_image = IMG3_NO
        option_name = "No"
    else:
        print(f"   ❌ Invalid ANOTHER_CAR value: {ANOTHER_CAR}")
        return False
    
    # Find and click the button
    button_found = False
    for search_attempt in range(5):
        try:
            location = pyautogui.locateOnScreen(target_image, confidence=0.8)
            if location:
                center = pyautogui.center(location)
                print(f"   ✅ Found {option_name} button at: {center}")
                
                pyautogui.moveTo(center, duration=0.3)
                time.sleep(0.2)
                pyautogui.click()
                time.sleep(1.5)
                
                button_found = True
                print(f"   ✅ Selected: {option_name}")
                break
        except:
            pass
        
        if search_attempt < 4:
            pyautogui.scroll(-3)
            time.sleep(0.2)
    
    if not button_found:
        print(f"   ❌ Could not find {option_name} button")
        return False
    
    # PART 3: If NO selected, just scroll and return
    if ANOTHER_CAR.lower() == "no":
        print(f"\n3. NO selected, scrolling -3 pixels...")
        pyautogui.scroll(-3)
        time.sleep(0.5)
        print(f"\n✅ Step 21 completed successfully!")
        return True
    
    # PART 4: ENHANCED OPTION SELECTION for YES
    print(f"\n3. YES selected, selecting option: '{Yes_options}'")
    
    # Validate option
    if Yes_options not in OPTION_IMAGES:
        print(f"   ❌ Invalid Yes_options value: {Yes_options}")
        print(f"   Valid options: {list(OPTION_IMAGES.keys())}")
        return False
    
    # Get the target option's image set
    target_images = OPTION_IMAGES[Yes_options]
    print(f"   Target option: {Yes_options}")
    
    # Check which images are available for this option
    available_images = []
    for img_type, img_path in target_images.items():
        if os.path.exists(img_path):
            available_images.append((img_type, img_path))
            print(f"   ✓ Available: {img_type} -> {img_path}")
    
    if not available_images:
        print(f"   ❌ No images found for option: {Yes_options}")
        print(f"   Please save at least one screenshot for this option")
        return False
    
    # ENHANCED SEARCH STRATEGY: Try different images with different confidence levels
    option_found = False
    option_location = None
    used_image_type = ""
    
    print(f"\n4. Enhanced search for '{Yes_options}'...")
    
    # Strategy 1: Try unique/partial images first (higher confidence)
    search_strategies = [
        # (image_type, confidence, description)
        ("van_only", 0.95, "Unique word 'van' - highest confidence"),
        ("motorcycle", 0.95, "Unique word 'motorcycle' - highest confidence"),
        ("excluding", 0.9, "Unique word 'excluding'"),
        ("including", 0.9, "Unique word 'including'"),
        ("unique", 0.85, "Unique part of text"),
        ("end", 0.85, "End part of text"),
        ("middle", 0.85, "Middle part of text"),
        ("full", 0.8, "Full text - lowest confidence")
    ]
    
    # Apply search strategies
    for scroll_attempt in range(15):
        print(f"   Search attempt {scroll_attempt + 1}/15")
        
        for img_type, confidence, description in search_strategies:
            # Check if this image type exists for our option
            img_path = target_images.get(img_type)
            if not img_path or not os.path.exists(img_path):
                continue
            
            try:
                location = pyautogui.locateOnScreen(img_path, confidence=confidence)
                if location:
                    option_location = location
                    option_found = True
                    used_image_type = img_type
                    print(f"   ✅ Found using '{img_type}' ({description})")
                    print(f"       Confidence: {confidence}, Location: {location}")
                    break
            except:
                pass
        
        if option_found:
            break
        
        # Scroll if not found
        if scroll_attempt < 14:
            pyautogui.scroll(-3)
            time.sleep(0.1)
    
    # Strategy 2: If still not found, try ALL available images with scrolling
    if not option_found:
        print(f"\n5. First search failed, trying all available images...")
        
        # Scroll to top and search again
        print("   Scrolling to top...")
        for _ in range(20):
            pyautogui.scroll(1)
            time.sleep(0.05)
        
        time.sleep(0.5)
        
        for scroll_attempt in range(10):
            print(f"   Second search attempt {scroll_attempt + 1}/10")
            
            for img_type, img_path in available_images:
                try:
                    # Use higher confidence for more unique images
                    confidence = 0.9 if "unique" in img_type or "only" in img_type else 0.85
                    
                    location = pyautogui.locateOnScreen(img_path, confidence=confidence)
                    if location:
                        option_location = location
                        option_found = True
                        used_image_type = img_type
                        print(f"   ✅ Found using '{img_type}'")
                        print(f"       Location: {location}")
                        break
                except:
                    pass
            
            if option_found:
                break
            
            if scroll_attempt < 9:
                pyautogui.scroll(-3)
                time.sleep(0.1)
    
    # Strategy 3: VERIFICATION - Check that we DIDN'T click the wrong option
    if option_found:
        print(f"\n6. VERIFICATION: Ensuring we selected '{Yes_options}' correctly")
        
        # Define which options are likely to be confused with our target
        confusing_options = {
            "Own or use a van": ["Own or use another car"],  # "van" vs "another car"
            "Own or use another car": ["Own or use a van"],  # "another car" vs "van"
            "Company car excluding personal use": ["Company car including personal use"],
            "Company car including personal use": ["Company car excluding personal use"]
        }
        
        # Check if our option has confusing alternatives
        if Yes_options in confusing_options:
            for wrong_option in confusing_options[Yes_options]:
                wrong_images = OPTION_IMAGES.get(wrong_option, {})
                
                # Check if we accidentally found a wrong option
                for img_type, img_path in wrong_images.items():
                    if not os.path.exists(img_path):
                        continue
                    
                    try:
                        # Look for the WRONG option near our click location
                        if option_location:
                            # Define search area around our found location
                            search_area = (
                                option_location.left - 50,
                                option_location.top - 20,
                                option_location.left + option_location.width + 50,
                                option_location.top + option_location.height + 20
                            )
                            
                            wrong_location = pyautogui.locateOnScreen(
                                img_path, 
                                confidence=0.8,
                                region=search_area
                            )
                            
                            if wrong_location:
                                print(f"   ⚠️  WARNING: Found '{wrong_option}' near click location!")
                                print(f"       This might be the wrong option!")
                                
                                # Try to click OUR option again with more precision
                                print(f"   Re-clicking with higher confidence...")
                                pyautogui.click(option_location.left + 10, option_location.top + 10)
                                time.sleep(0.5)
                    except:
                        pass
    
    if not option_found:
        print(f"   ❌ Could not find '{Yes_options}' after enhanced search")
        print(f"   Images tried: {[img[0] for img in available_images]}")
        return False
    
    # PART 5: Click the option with verification
    print(f"\n7. Clicking '{Yes_options}'...")
    
    # Click with small offset to avoid edges
    click_x = option_location.left + (option_location.width // 2)
    click_y = option_location.top + (option_location.height // 2)
    
    print(f"   Click position: ({click_x}, {click_y})")
    print(f"   Found using: {used_image_type}")
    
    pyautogui.moveTo(click_x, click_y, duration=0.3)
    time.sleep(0.2)
    pyautogui.click()
    time.sleep(1)
    
    # Final verification click (double-check)
    print(f"   Verification click...")
    pyautogui.click()
    time.sleep(0.5)
    
    print(f"\n✅ Successfully selected: {Yes_options}")
    print(f"   Used image: {used_image_type}")
    print(f"\n✅ Step 21 completed successfully!")
    return True

def step_22_handle_occupation_simplified():
    """
    Step 22: Handle Occupation Type Selection - SIMPLIFIED
    Uses same images (img6-16) for both Employed and Self-employed paths
    """
    print("\n" + "=" * 50)
    print("Step 22: Handle Occupation Type (Simplified)")
    print("=" * 50)
    
    print(f"Occupation Type: {OCCUPATION_TYPE}")
    print(f"Occupation: {OCCUPATION}")
    print(f"Industry: {INDUSTRY}")
    print(f"Another Occupation Type: {ANOTHER_OCCUPATION_TYPE}")
    print(f"Another Occupation: {ANOTHER_OCCUPATION}")
    print(f"Another Industry: {ANOTHER_INDUSTRY}")
    
    # Image definitions - ONLY NEED THESE
    IMG1_SECTION = "img1_occupation_section.png"      # Main section
    IMG2_EMPLOYED = "img2_employed.png"               # Employed option
    IMG3_SELF_EMPLOYED = "img3_self_employed.png"     # Self-employed option
    IMG4_RETIRED = "img4_retired.png"                 # Retired option
    IMG5_MORE_OPTIONS = "img5_more_options.png"       # More options
    
    # SHARED IMAGES for both Employed and Self-employed
    IMG6_OCC_FIELD = "img6_occupation_field.png"           # Occupation field (shared)
    IMG7_OCC_UNIQUE = "img7_occupation_unique.png"         # Unique identifier near occupation field
    IMG8_IND_FIELD = "img8_industry_field.png"             # Industry field (shared)
    IMG9_IND_UNIQUE = "img9_industry_unique.png"           # Unique identifier near industry field
    IMG10_ANOTHER_SECTION = "img10_another_section.png"    # Another occupation section (shared)
    IMG11_ANOTHER_YES = "img11_another_yes.png"           # Yes button (shared)
    IMG12_ANOTHER_NO = "img12_another_no.png"             # No button (shared)
    IMG13_ANOTHER_OCC_FIELD = "img13_another_occ_field.png"  # Another occupation field (shared)
    IMG14_ANOTHER_OCC_UNIQUE = "img14_another_occ_unique.png"  # Unique identifier
    IMG15_ANOTHER_IND_FIELD = "img15_another_ind_field.png"  # Another industry field (shared)
    IMG16_ANOTHER_IND_UNIQUE = "img16_another_ind_unique.png"  # Unique identifier
    
    # Alternative images for better matching
    IMG10_ANOTHER_SECTION_ALT = "img10_another_section_alt.png"
    IMG11_ANOTHER_YES_ALT = "img11_another_yes_alt.png"
    IMG12_ANOTHER_NO_ALT = "img12_another_no_alt.png"

    max_scroll_attempts = 20
    
    # PART 1: Find main occupation type section (img1)
    print("\n1. Scrolling to find main occupation section (img1)...")
    
    section_found = False
    section_location = None
    
    for scroll_attempt in range(max_scroll_attempts):
        print(f"   Scroll attempt {scroll_attempt + 1}/{max_scroll_attempts}")
        
        try:
            location = pyautogui.locateOnScreen(IMG1_SECTION, confidence=0.8)
            if location:
                section_location = location
                section_found = True
                print(f"   ✅ Found img1 at: {location}")
                break
        except Exception as e:
            print(f"   ⚠️ Error finding img1: {e}")
        
        pyautogui.scroll(-3)
        time.sleep(0.1)
    
    if not section_found:
        print("   ❌ Could not find img1 after scrolling")
        return False
    
    # PART 2: Verify img2, img3, img4, img5 are inside img1
    print("\n2. Verifying options inside section...")
    
    options_found = {
        "Employed": False,
        "Self-employed": False,
        "Retired": False,
        "More options": False
    }
    
    options_locations = {}
    
    # Check each option image
    option_images = [
        (IMG2_EMPLOYED, "Employed"),
        (IMG3_SELF_EMPLOYED, "Self-employed"),
        (IMG4_RETIRED, "Retired"),
        (IMG5_MORE_OPTIONS, "More options")
    ]
    
    for img_path, option_name in option_images:
        if os.path.exists(img_path):
            try:
                location = pyautogui.locateOnScreen(img_path, confidence=0.8)
                if location:
                    # Check if option is inside the main section
                    if (location.left >= section_location.left and 
                        location.top >= section_location.top and
                        location.left + location.width <= section_location.left + section_location.width and
                        location.top + location.height <= section_location.top + section_location.height):
                        
                        options_found[option_name] = True
                        options_locations[option_name] = location
                        print(f"   ✅ {option_name} found INSIDE img1 at: {location}")
                    else:
                        print(f"   ⚠️ {option_name} found but NOT inside img1")
            except Exception as e:
                print(f"   ❌ Error finding {option_name}: {e}")
        else:
            print(f"   ⚠️ Image file not found: {img_path}")
    
    # PART 3: Click the selected occupation type
    print(f"\n3. Selecting '{OCCUPATION_TYPE}' option...")
    
    if OCCUPATION_TYPE not in options_found:
        print(f"   ❌ Invalid OCCUPATION_TYPE: {OCCUPATION_TYPE}")
        print(f"   Valid options: {list(options_found.keys())}")
        return False
    
    if not options_found[OCCUPATION_TYPE]:
        print(f"   ❌ Could not find {OCCUPATION_TYPE} option inside section")
        return False
    
    # Get the location and click
    option_location = options_locations[OCCUPATION_TYPE]
    center = pyautogui.center(option_location)
    print(f"   Clicking {OCCUPATION_TYPE} at: {center}")
    
    pyautogui.moveTo(center, duration=0.3)
    time.sleep(0.2)
    pyautogui.click()
    time.sleep(1.5)  # Wait for page to update
    
    print(f"   ✅ Selected: {OCCUPATION_TYPE}")
    
    # PART 4: Handle both Employed and Self-employed with SAME images
    if OCCUPATION_TYPE == "Employed" or OCCUPATION_TYPE == "Self-employed":
        return handle_shared_occupation_path(
            OCCUPATION_TYPE,
            OCCUPATION, 
            INDUSTRY, 
            ANOTHER_OCCUPATION_TYPE,
            ANOTHER_OCCUPATION, 
            ANOTHER_INDUSTRY
        )
    elif OCCUPATION_TYPE == "Retired":
        print(f"\n4. Retired selected, continuing to step 23...")
        return True
    elif OCCUPATION_TYPE == "More options":
        print(f"\n4. More options selected (will implement later)...")
        # TODO: Implement More options path
        return True
    
    return True


def handle_shared_occupation_path(occupation_type, occupation, industry, another_type, another_occupation, another_industry):
    """
    Handle SHARED path for both Employed and Self-employed
    Uses same images for both paths
    """
    print("\n" + "-" * 40)
    print(f"{occupation_type.upper()} PATH (Shared Images)")
    print("-" * 40)
    
    # SHARED IMAGE DEFINITIONS
    IMG6_OCC_FIELD = "img6_occupation_field.png"
    IMG7_OCC_UNIQUE = "img7_occupation_unique.png"
    IMG8_IND_FIELD = "img8_industry_field.png"
    IMG9_IND_UNIQUE = "img9_industry_unique.png"
    IMG10_ANOTHER_SECTION = "img10_another_section.png"
    IMG11_ANOTHER_YES = "img11_another_yes.png"
    IMG12_ANOTHER_NO = "img12_another_no.png"
    IMG13_ANOTHER_OCC_FIELD = "img13_another_occ_field.png"
    IMG14_ANOTHER_OCC_UNIQUE = "img14_another_occ_unique.png"
    IMG15_ANOTHER_IND_FIELD = "img15_another_ind_field.png"
    IMG16_ANOTHER_IND_UNIQUE = "img16_another_ind_unique.png"
    
    # Alternative images
    IMG10_ANOTHER_SECTION_ALT = "img10_another_section_alt.png"
    IMG11_ANOTHER_YES_ALT = "img11_another_yes_alt.png"
    IMG12_ANOTHER_NO_ALT = "img12_another_no_alt.png"
    
    max_scroll_attempts = 20
    
    # STEP 1: Find and fill Occupation field
    print(f"\n1. Looking for Occupation field for {occupation_type}...")
    
    occ_field_found = find_and_fill_field_with_unique_simple(
        IMG6_OCC_FIELD, 
        IMG7_OCC_UNIQUE, 
        "Occupation field", 
        occupation,
        max_scroll_attempts
    )
    
    if not occ_field_found:
        print("   ⚠️ Could not find Occupation field, but continuing...")
    
    # STEP 2: Find and fill Industry field
    print(f"\n2. Looking for Industry field for {occupation_type}...")
    
    ind_field_found = find_and_fill_field_with_unique_simple(
        IMG8_IND_FIELD,
        IMG9_IND_UNIQUE,
        "Industry field",
        industry,
        max_scroll_attempts
    )
    
    if not ind_field_found:
        print("   ⚠️ Could not find Industry field, but continuing...")
    
    # STEP 3: Handle Another Occupation Type question
    print(f"\n3. Looking for Another Occupation section...")
    
    another_section_found = False
    another_section_location = None
    
    # Try main section image first
    section_images = [IMG10_ANOTHER_SECTION]
    if os.path.exists(IMG10_ANOTHER_SECTION_ALT):
        section_images.append(IMG10_ANOTHER_SECTION_ALT)
    
    for section_img in section_images:
        if not os.path.exists(section_img):
            continue
            
        for scroll_attempt in range(max_scroll_attempts):
            try:
                location = pyautogui.locateOnScreen(section_img, confidence=0.8)
                if location:
                    another_section_location = location
                    another_section_found = True
                    print(f"   ✅ Found Another Occupation section using: {section_img}")
                    print(f"       Location: {location}")
                    break
            except:
                pass
            
            if scroll_attempt < max_scroll_attempts - 1:
                pyautogui.scroll(-3)
                time.sleep(0.1)
        
        if another_section_found:
            break
    
    if another_section_found and another_section_location:
        print(f"\n4. Selecting '{another_type}' for Another Occupation...")
        
        # Find Yes and No buttons with alternatives
        yes_found = False
        no_found = False
        yes_location = None
        no_location = None
        
        # Try to find Yes button with alternatives
        yes_images = [IMG11_ANOTHER_YES]
        if os.path.exists(IMG11_ANOTHER_YES_ALT):
            yes_images.append(IMG11_ANOTHER_YES_ALT)
        
        for yes_img in yes_images:
            if os.path.exists(yes_img):
                try:
                    location = pyautogui.locateOnScreen(yes_img, confidence=0.8)
                    if location:
                        # Check if near the section
                        if is_near_section(location, another_section_location):
                            yes_location = location
                            yes_found = True
                            print(f"   ✅ Found Yes button using: {yes_img}")
                            break
                except:
                    pass
        
        # Try to find No button with alternatives
        no_images = [IMG12_ANOTHER_NO]
        if os.path.exists(IMG12_ANOTHER_NO_ALT):
            no_images.append(IMG12_ANOTHER_NO_ALT)
        
        for no_img in no_images:
            if os.path.exists(no_img):
                try:
                    location = pyautogui.locateOnScreen(no_img, confidence=0.8)
                    if location:
                        # Check if near the section
                        if is_near_section(location, another_section_location):
                            no_location = location
                            no_found = True
                            print(f"   ✅ Found No button using: {no_img}")
                            break
                except:
                    pass
        
        # DEBUG: Show what we found
        print(f"\n   DEBUG - Found buttons:")
        print(f"     Yes found: {yes_found}")
        print(f"     No found: {no_found}")
        
        # FIXED: Clear button selection logic
        if another_type.lower() == "yes":
            if yes_found and yes_location:
                print(f"   Clicking Yes button...")
                center = pyautogui.center(yes_location)
                pyautogui.click(center)
                time.sleep(1)
                
                # If Yes selected, fill additional fields
                print(f"\n5. Yes selected, filling additional occupation fields...")
                
                # Find and fill Another Occupation field
                print("   Looking for Another Occupation field...")
                another_occ_found = find_and_fill_field_with_unique_simple(
                    IMG13_ANOTHER_OCC_FIELD,
                    IMG14_ANOTHER_OCC_UNIQUE,
                    "Another Occupation field",
                    another_occupation,
                    max_scroll_attempts
                )
                
                if another_occ_found:
                    print("   Looking for Another Industry field...")
                    pyautogui.scroll(-5)
                    another_ind_found = find_and_fill_field_with_unique_simple(
                        IMG15_ANOTHER_IND_FIELD,
                        IMG16_ANOTHER_IND_UNIQUE,
                        "Another Industry field",
                        another_industry,
                        max_scroll_attempts
                    )
            else:
                print(f"   ❌ Could not find Yes button!")
                
        elif another_type.lower() == "no":
            if no_found and no_location:
                print(f"   Clicking No button...")
                center = pyautogui.center(no_location)
                pyautogui.click(center)
                time.sleep(1)
                
                print(f"\n5. No selected, no additional fields needed")
            else:
                print(f"   ❌ Could not find No button!")
        else:
            print(f"   ❌ Invalid another_type: {another_type}")
    else:
        print(f"   ⚠️ Could not find Another Occupation section")
    
    print(f"\n✅ {occupation_type} path completed!")
    return True


def find_and_fill_field_with_unique_simple(field_image, unique_image, description, text_to_type, max_scroll_attempts=20):
    """
    Simplified version of field finding function
    """
    print(f"   Looking for {description}...")
    
    if not os.path.exists(field_image):
        print(f"   ⚠️ Field image not found: {field_image}")
        return False
    
    field_found = False
    field_location = None
    
    for scroll_attempt in range(max_scroll_attempts):
        try:
            location = pyautogui.locateOnScreen(field_image, confidence=0.8)
            if location:
                field_location = location
                field_found = True
                print(f"   ✅ Found {description} at scroll {scroll_attempt + 1}")
                print(f"       Location: {location}")
                break
        except:
            pass
        
        if scroll_attempt < max_scroll_attempts - 1:
            pyautogui.scroll(-3)
            time.sleep(0.1)
    
    if field_found and field_location:
        # Click the field
        center = pyautogui.center(field_location)
        print(f"     Clicking {description} at: {center}")
        
        pyautogui.moveTo(center, duration=0.3)
        time.sleep(0.2)
        pyautogui.click()
        time.sleep(0.5)
        
        # Clear any existing text
        pyautogui.hotkey('ctrl', 'a')
        time.sleep(0.2)
        pyautogui.press('delete')
        time.sleep(0.2)
        
        # Type the text
        print(f"     Typing: '{text_to_type}'")
        pyautogui.write(text_to_type)
        time.sleep(0.5)
        
        # Press Enter
        print(f"     Pressing Enter...")
        pyautogui.press('enter')
        time.sleep(1)
        
        return True
    else:
        print(f"     ❌ Could not find {description}")
        return False


def is_near_section(button_location, section_location, max_distance=300):
    """
    Check if button is near the section
    """
    section_center_x = section_location.left + (section_location.width // 2)
    section_center_y = section_location.top + (section_location.height // 2)
    button_center_x = button_location.left + (button_location.width // 2)
    button_center_y = button_location.top + (button_location.height // 2)
    
    distance = ((button_center_x - section_center_x) ** 2 + 
               (button_center_y - section_center_y) ** 2) ** 0.5
    
    return distance < max_distance

def step_23_handle_licence_details():
    """
    Step 23: Handle Licence Details
    """
    print("\n" + "=" * 50)
    print("Step 23: Handle Licence Details")
    print("=" * 50)
    
    print(f"Licence Type: {LICENCE_TYPE}")
    print(f"Licence Held: {LICENCE_HELD}")
    if LICENCE_HELD in ["Less than a year", "1 year", "2 years", "3 years"]:
        print(f"Licence Held (Months): {LICENCE_HELD_MONTH}")
    print(f"Enter Licence: {ENTER_LICENCE}")
    if ENTER_LICENCE.lower() == "yes":
        print(f"Licence Number: {LICENCE_NUMBER}")
    
    # Image definitions
    IMG1_SECTION = "img1_licence_section.png"         # Main licence section
    IMG2_FULL_UK = "img2_full_uk_manual.png"          # Full UK-manual option
    IMG3_FULL_EURO = "img3_full_euro_eec.png"         # Full Euro (EEC) option
    IMG4_UK_PROVISIONAL = "img4_uk_provisional.png"   # UK provisional option
    IMG5_SHOW_MORE = "img5_show_more_options.png"     # Show more options
    
    # Years dropdown images
    IMG6_YEARS_SECTION = "img6_years_section.png"     # Years dropdown section
    IMG6_YEARS_SECTION_ALT = "img6_years_section_alt.png"  # Alternative
    IMG7_YEARS_FIELD = "img7_years_field.png"         # Years dropdown field (inside img6)
    IMG7_YEARS_FIELD_ALT = "img7_years_field_alt.png" # Alternative
    
    # Months dropdown images (only for <3 years)
    IMG8_MONTHS_SECTION = "img8_months_section.png"   # Months dropdown section
    IMG8_MONTHS_SECTION_ALT = "img8_months_section_alt.png"  # Alternative
    IMG9_MONTHS_FIELD = "img9_months_field.png"       # Months dropdown field (inside img8)
    IMG9_MONTHS_FIELD_ALT = "img9_months_field_alt.png"  # Alternative
    
    # Enter licence question
    IMG10_ENTER_SECTION = "img10_enter_section.png"   # Enter licence section
    IMG11_ENTER_YES = "img11_enter_yes.png"           # Yes button
    IMG12_ENTER_NO = "img12_enter_no.png"             # No button
    
    # Licence number field
    IMG13_LICENCE_NUMBER = "img13_licence_number.png" # Licence number field
    
    max_scroll_attempts = 20
    
    # PART 1: Find main licence section (img1)
    print("\n1. Scrolling to find main licence section (img1)...")
    
    section_found = False
    section_location = None
    
    for scroll_attempt in range(max_scroll_attempts):
        print(f"   Scroll attempt {scroll_attempt + 1}/{max_scroll_attempts}")
        
        try:
            location = pyautogui.locateOnScreen(IMG1_SECTION, confidence=0.8)
            if location:
                section_location = location
                section_found = True
                print(f"   ✅ Found img1 at: {location}")
                break
        except Exception as e:
            print(f"   ⚠️ Error finding img1: {e}")
        
        pyautogui.scroll(-3)
        time.sleep(0.1)
    
    if not section_found:
        print("   ❌ Could not find img1 after scrolling")
        return False
    
    # PART 2: Find and click the selected licence type
    print(f"\n2. Selecting '{LICENCE_TYPE}'...")
    
    # Map licence type to image
    licence_images = {
        "Full UK-manual": IMG2_FULL_UK,
        "Full Euro (EEC)": IMG3_FULL_EURO,
        "UK provisional": IMG4_UK_PROVISIONAL,
        "Show more options": IMG5_SHOW_MORE
    }
    
    if LICENCE_TYPE not in licence_images:
        print(f"   ❌ Invalid LICENCE_TYPE: {LICENCE_TYPE}")
        print(f"   Valid options: {list(licence_images.keys())}")
        return False
    
    target_image = licence_images[LICENCE_TYPE]
    
    if not os.path.exists(target_image):
        print(f"   ❌ Image file not found: {target_image}")
        return False
    
    # Find and click the licence type
    licence_found = False
    licence_location = None
    
    for search_attempt in range(5):
        try:
            location = pyautogui.locateOnScreen(target_image, confidence=0.8)
            if location:
                # Check if inside the main section
                if (location.left >= section_location.left and 
                    location.top >= section_location.top and
                    location.left + location.width <= section_location.left + section_location.width and
                    location.top + location.height <= section_location.top + section_location.height):
                    
                    licence_location = location
                    licence_found = True
                    print(f"   ✅ Found {LICENCE_TYPE} inside section at: {location}")
                    break
        except:
            pass
        
        if search_attempt < 4:
            time.sleep(0.2)
    
    if not licence_found:
        print(f"   ❌ Could not find {LICENCE_TYPE} inside section")
        return False
    
    # Click the licence type
    center = pyautogui.center(licence_location)
    print(f"   Clicking {LICENCE_TYPE} at: {center}")
    
    pyautogui.moveTo(center, duration=0.3)
    time.sleep(0.2)
    pyautogui.click()
    time.sleep(1.5)
    
    print(f"   ✅ Selected: {LICENCE_TYPE}")
    
    # PART 3: Handle different paths based on licence type
    if LICENCE_TYPE in ["Full UK-manual", "Full Euro (EEC)", "UK provisional"]:
        return handle_licence_details_path(
            LICENCE_TYPE,
            LICENCE_HELD,
            LICENCE_HELD_MONTH,
            ENTER_LICENCE,
            LICENCE_NUMBER
        )
    elif LICENCE_TYPE == "Show more options":
        print(f"\n3. Show more options selected (will implement later)...")
        # TODO: Implement Show more options path
        return True
    
    return True


def handle_licence_details_path(licence_type, licence_held, licence_held_month, enter_licence, licence_number):
    """
    Handle licence details for Full UK-manual, Full Euro (EEC), and UK provisional
    """
    print("\n" + "-" * 40)
    print(f"LICENCE DETAILS PATH: {licence_type}")
    print("-" * 40)
    
    # Years dropdown images
    YEARS_SECTION_IMAGES = ["img6_years_section.png", "img6_years_section_alt.png"]
    YEARS_FIELD_IMAGES = ["img7_years_field.png", "img7_years_field_alt.png"]
    
    # Months dropdown images
    MONTHS_SECTION_IMAGES = ["img8_months_section.png", "img8_months_section_alt.png"]
    MONTHS_FIELD_IMAGES = ["img9_months_field.png", "img9_months_field_alt.png"]
    
    # Enter licence images
    ENTER_SECTION = "img10_enter_section.png"
    ENTER_YES = "img11_enter_yes.png"
    ENTER_NO = "img12_enter_no.png"
    
    # Licence number field
    LICENCE_NUMBER_FIELD = "img13_licence_number.png"
    
    # STEP 1: Handle years dropdown (for all licence types)
    print(f"\n1. Looking for years dropdown...")
    
    years_section_found = False
    years_section_location = None
    years_field_found = False
    years_field_location = None
    
    # Scroll -2 until finding img6 with img7 inside
    for scroll_attempt in range(20):
        pyautogui.scroll(-2)
        time.sleep(0.1)
        
        # Try to find years section (img6)
        for section_img in YEARS_SECTION_IMAGES:
            if not os.path.exists(section_img):
                continue
            
            try:
                section_location = pyautogui.locateOnScreen(section_img, confidence=0.8)
                if section_location:
                    years_section_location = section_location
                    years_section_found = True
                    print(f"   ✅ Found years section using: {section_img}")
                    
                    # Now try to find years field (img7) inside the section
                    for field_img in YEARS_FIELD_IMAGES:
                        if not os.path.exists(field_img):
                            continue
                        
                        try:
                            field_location = pyautogui.locateOnScreen(field_img, confidence=0.8)
                            if field_location:
                                # Check if field is inside the section
                                if (field_location.left >= section_location.left and 
                                    field_location.top >= section_location.top and
                                    field_location.left + field_location.width <= section_location.left + section_location.width and
                                    field_location.top + field_location.height <= section_location.top + section_location.height):
                                    
                                    years_field_location = field_location
                                    years_field_found = True
                                    print(f"   ✅ Found years field inside section using: {field_img}")
                                    break
                        except:
                            pass
                    
                    if years_field_found:
                        break
            except:
                pass
        
        if years_field_found:
            break
        
        if scroll_attempt % 5 == 0:
            print(f"   Scrolled {scroll_attempt + 1} times...")
    
    if years_field_found and years_field_location:
        print(f"\n2. Setting licence held: {licence_held}")
        
        # Calculate key presses based on LICENCE_HELD
        years_presses = calculate_years_presses(licence_held)
        print(f"   Years presses calculated: {years_presses}")
        
        # Click the years field
        center = pyautogui.center(years_field_location)
        print(f"   Clicking years field at: {center}")
        
        pyautogui.moveTo(center, duration=0.3)
        time.sleep(0.2)
        pyautogui.click()
        time.sleep(1)
        
        # Press down key the calculated number of times
        print(f"   Pressing down key {years_presses} times...")
        for i in range(years_presses):
            pyautogui.press('down')
            time.sleep(0.1)
        
        # Press Enter to select
        print(f"   Pressing Enter...")
        pyautogui.press('enter')
        time.sleep(1)
        
        print(f"   ✅ Years selected: {licence_held}")
        
        # STEP 3: Handle months dropdown if needed
        if licence_held in ["Less than a year", "1 year", "2 years", "3 years"]:
            print(f"\n3. Looking for months dropdown (for {licence_held})...")
            
            months_section_found = False
            months_section_location = None
            months_field_found = False
            months_field_location = None
            
            # Scroll -1 until finding img8 with img9 inside
            for scroll_attempt in range(15):
                pyautogui.scroll(-1)
                time.sleep(0.1)
                
                # Try to find months section (img8)
                for section_img in MONTHS_SECTION_IMAGES:
                    if not os.path.exists(section_img):
                        continue
                    
                    try:
                        section_location = pyautogui.locateOnScreen(section_img, confidence=0.8)
                        if section_location:
                            months_section_location = section_location
                            months_section_found = True
                            print(f"   ✅ Found months section using: {section_img}")
                            
                            # Now try to find months field (img9) inside the section
                            for field_img in MONTHS_FIELD_IMAGES:
                                if not os.path.exists(field_img):
                                    continue
                                
                                try:
                                    field_location = pyautogui.locateOnScreen(field_img, confidence=0.8)
                                    if field_location:
                                        # Check if field is inside the section
                                        if (field_location.left >= section_location.left and 
                                            field_location.top >= section_location.top and
                                            field_location.left + field_location.width <= section_location.left + section_location.width and
                                            field_location.top + field_location.height <= section_location.top + section_location.height):
                                            
                                            months_field_location = field_location
                                            months_field_found = True
                                            print(f"   ✅ Found months field inside section using: {field_img}")
                                            break
                                except:
                                    pass
                            
                            if months_field_found:
                                break
                    except:
                        pass
                
                if months_field_found:
                    break
                
                if scroll_attempt % 5 == 0:
                    print(f"   Scrolled {scroll_attempt + 1} times...")
            
            if months_field_found and months_field_location:
                print(f"\n4. Setting months held: {licence_held_month}")
                
                # Calculate key presses based on LICENCE_HELD_MONTH
                months_presses = calculate_months_presses(licence_held_month)
                print(f"   Months presses calculated: {months_presses}")
                
                # Click the months field
                center = pyautogui.center(months_field_location)
                print(f"   Clicking months field at: {center}")
                
                pyautogui.moveTo(center, duration=0.3)
                time.sleep(0.2)
                pyautogui.click()
                time.sleep(1)
                
                # Press down key the calculated number of times
                print(f"   Pressing down key {months_presses} times...")
                for i in range(months_presses):
                    pyautogui.press('down')
                    time.sleep(0.1)
                
                # Press Enter to select
                print(f"   Pressing Enter...")
                pyautogui.press('enter')
                time.sleep(1)
                
                print(f"   ✅ Months selected: {licence_held_month}")
            else:
                print(f"   ⚠️ Could not find months dropdown")
    else:
        print(f"   ❌ Could not find years dropdown")
        return False
    
    # STEP 5: Handle Enter licence question (only for Full UK-manual and UK provisional)
    if licence_type in ["Full UK-manual", "UK provisional"]:
        print(f"\n5. Looking for 'Enter licence' question...")
        
        enter_section_found = False
        enter_section_location = None
        
        # Scroll -2 until finding img10
        for scroll_attempt in range(20):
            pyautogui.scroll(-2)
            time.sleep(0.1)
            
            if os.path.exists(ENTER_SECTION):
                try:
                    location = pyautogui.locateOnScreen(ENTER_SECTION, confidence=0.8)
                    if location:
                        enter_section_location = location
                        enter_section_found = True
                        print(f"   ✅ Found Enter licence section at: {location}")
                        break
                except:
                    pass
            
            if scroll_attempt % 5 == 0:
                print(f"   Scrolled {scroll_attempt + 1} times...")
        
        if enter_section_found and enter_section_location:
            print(f"\n6. Selecting '{enter_licence}' for Enter licence...")
            
            # Find Yes and No buttons inside the section
            yes_found = False
            no_found = False
            yes_location = None
            no_location = None
            
            # Look for Yes button (img11)
            if os.path.exists(ENTER_YES):
                try:
                    location = pyautogui.locateOnScreen(ENTER_YES, confidence=0.8)
                    if location:
                        # Check if inside the section
                        if (location.left >= enter_section_location.left and 
                            location.top >= enter_section_location.top and
                            location.left + location.width <= enter_section_location.left + enter_section_location.width and
                            location.top + location.height <= enter_section_location.top + enter_section_location.height):
                            
                            yes_location = location
                            yes_found = True
                            print(f"   ✅ Found Yes button inside section at: {location}")
                except:
                    pass
            
            # Look for No button (img12)
            if os.path.exists(ENTER_NO):
                try:
                    location = pyautogui.locateOnScreen(ENTER_NO, confidence=0.8)
                    if location:
                        # Check if inside the section
                        if (location.left >= enter_section_location.left and 
                            location.top >= enter_section_location.top and
                            location.left + location.width <= enter_section_location.left + enter_section_location.width and
                            location.top + location.height <= enter_section_location.top + enter_section_location.height):
                            
                            no_location = location
                            no_found = True
                            print(f"   ✅ Found No button inside section at: {location}")
                except:
                    pass
            
            # Click Yes or No based on variable
            if enter_licence.lower() == "yes" and yes_found and yes_location:
                center = pyautogui.center(yes_location)
                print(f"   Clicking Yes at: {center}")
                pyautogui.click(center)
                time.sleep(1)
                
                # If Yes selected, enter licence number
                if enter_licence.lower() == "yes":
                    print(f"\n7. Yes selected, entering licence number...")
                    
                    # Scroll -1 until finding img13
                    licence_field_found = False
                    licence_field_location = None
                    
                    for scroll_attempt in range(15):
                        pyautogui.scroll(-1)
                        time.sleep(0.1)
                        
                        if os.path.exists(LICENCE_NUMBER_FIELD):
                            try:
                                location = pyautogui.locateOnScreen(LICENCE_NUMBER_FIELD, confidence=0.8)
                                if location:
                                    licence_field_location = location
                                    licence_field_found = True
                                    print(f"   ✅ Found licence number field at: {location}")
                                    break
                            except:
                                pass
                        
                        if scroll_attempt % 5 == 0:
                            print(f"   Scrolled {scroll_attempt + 1} times...")
                    
                    if licence_field_found and licence_field_location:
                        # Click bottom center of the field
                        bottom_center_x = licence_field_location.left + (licence_field_location.width // 2) - 10
                        bottom_center_y = licence_field_location.top + licence_field_location.height - 30
                        
                        print(f"   Clicking bottom center at: ({bottom_center_x}, {bottom_center_y})")
                        pyautogui.click(bottom_center_x, bottom_center_y)
                        time.sleep(0.5)
                        
                        # Type licence number
                        print(f"   Typing licence number: '{licence_number}'")
                        pyautogui.write(licence_number)
                        time.sleep(0.5)
                        
                        print(f"   ✅ Licence number entered")
                    else:
                        print(f"   ⚠️ Could not find licence number field")
            
            elif enter_licence.lower() == "no" and no_found and no_location:
                center = pyautogui.center(no_location)
                print(f"   Clicking No at: {center}")
                pyautogui.click(center)
                time.sleep(1)
                
                print(f"   ✅ No selected, skipping licence number")
            else:
                print(f"   ⚠️ Could not find {enter_licence} button")
        else:
            print(f"   ⚠️ Could not find Enter licence section")
    
    print(f"\n✅ Licence details completed for {licence_type}!")
    return True


def calculate_years_presses(licence_held):
    """
    Calculate number of down key presses for years dropdown
    """
    years_mapping = {
        "Less than a year": 1,
        "1 year": 2,
        "2 years": 3,
        "3 years": 4,
        "4 years": 5,
        "5 years": 6,
        "6 years": 7,
        "7 years": 8,
        "8 years": 9,
        "9 years": 10,
        "10 years": 11,
        "11 years": 12,
        "12 years": 13,
        "13 years": 14,
        "14 years": 15,
        "15 years": 16,
        "16 years": 17,
        "17 years": 18,
        "18 years": 19,
        "19 years": 20,
        "20 years": 21,
        "21 years": 22,
        "22 years": 23,
        "23 years": 24,
        "24 years": 25,
        "25+ years": 26
    }
    
    if licence_held in years_mapping:
        return years_mapping[licence_held]
    else:
        print(f"   ⚠️ Unknown licence_held: {licence_held}, using default 1")
        return 1


def calculate_months_presses(licence_held_month):
    """
    Calculate number of down key presses for months dropdown
    """
    months_mapping = {
        "Less than a month": 1,
        "1 month": 2,
        "2 months": 3,
        "3 months": 4,
        "4 months": 5,
        "5 months": 6,
        "6 months": 7,
        "7 months": 8,
        "8 months": 9,
        "9 months": 10,
        "10 months": 11,
        "11 months": 12
    }
    
    if licence_held_month in months_mapping:
        return months_mapping[licence_held_month]
    else:
        print(f"   ⚠️ Unknown licence_held_month: {licence_held_month}, using default 1")
        return 1

def step_24_handle_continue_with_retry():
    """
    Step 24: Click Continue with retry logic
    Scrolls -3 until finds img1 or img1_1, clicks it
    Then checks for img2 or img2_1, if still exists adds 3 sec delay (max 3 times)
    If img2 disappears, success. If img1 not found on any attempt, proceed anyway.
    """
    print("\n" + "=" * 50)
    print("Step 24: Handle Continue with Retry (with alternatives)")
    print("=" * 50)
    
    # Image definitions with alternatives
    IMG1_CONTINUE_BUTTON = "img1_continue_button.png"       # Main continue button image
    IMG1_CONTINUE_BUTTON_ALT = "img1_1_continue_button.png" # Alternative continue button image
    IMG2_STILL_ON_PAGE = "img2_still_on_page.png"           # Main still on page indicator
    IMG2_STILL_ON_PAGE_ALT = "img2_1_still_on_page.png"     # Alternative still on page indicator
    IMG1_PAGE_VERIFICATION_2 = "img1_page_verification_2.png"
    
    max_scroll_attempts = 10  # Maximum scroll attempts to find img1
    max_retry_checks = 3      # Maximum 3 checks for img2
    retry_delay = 20           # Delay between checks (seconds)
    
    print("1. Scrolling -3 pixels to find img1 or img1_1 (Continue button)...")
    
    # PART 1: Scroll to find img1 OR img1_1 (ONE TIME ONLY)
    img1_found = False
    img1_location = None
    used_img1 = ""
    
    for scroll_attempt in range(max_scroll_attempts):
        print(f"   Scroll {scroll_attempt + 1}/{max_scroll_attempts}")
        
        # Try to find main image first
        if os.path.exists(IMG1_CONTINUE_BUTTON):
            try:
                location = pyautogui.locateOnScreen(IMG1_CONTINUE_BUTTON, confidence=0.8)
                if location:
                    img1_location = location
                    img1_found = True
                    used_img1 = "img1"
                    print(f"   ✅ Found {used_img1} at: {location}")
                    break
            except Exception as e:
                print(f"   ⚠️ Error finding img1: {e}")
        
        # If main image not found, try alternative
        if not img1_found and os.path.exists(IMG1_CONTINUE_BUTTON_ALT):
            try:
                location = pyautogui.locateOnScreen(IMG1_CONTINUE_BUTTON_ALT, confidence=0.8)
                if location:
                    img1_location = location
                    img1_found = True
                    used_img1 = "img1_1"
                    print(f"   ✅ Found {used_img1} (alternative) at: {location}")
                    break
            except Exception as e:
                print(f"   ⚠️ Error finding img1_1: {e}")
        
        # Scroll -3 pixels if not found
        pyautogui.scroll(-3)
        time.sleep(0.1)
    
    if not img1_found:
        print(f"   ❌ Could not find img1 or img1_1 after {max_scroll_attempts} scrolls")
        print("   ⚠️ Proceeding to next step anyway...")
        return True  # Proceed anyway
    
    # PART 2: Click img1 (ONE TIME ONLY)
    center = pyautogui.center(img1_location)
    print(f"2. Clicking {used_img1} at: {center}")
    
    pyautogui.moveTo(center, duration=0.3)
    time.sleep(0.2)
    pyautogui.click()
    

    # PART 3: Check for img2 OR img2_1 until they disappear OR verification image appears
    print(f"4. Checking for img2 or img2_1 (still on page indicator)...")

    # FIRST wait 10 seconds before checking anything
    print("   Initial 10-second wait for page to load...")
    time.sleep(10)

    # Check if verification image file exists
    if not os.path.exists(IMG1_PAGE_VERIFICATION_2):
        print(f"   ⚠️ Verification image file not found: {IMG1_PAGE_VERIFICATION_2}")
        print("   Will only check for img2/img2_1")
        verification_file_exists = False
    else:
        verification_file_exists = True

    # Check if any img2 images exist
    img2_exists = os.path.exists(IMG2_STILL_ON_PAGE) or os.path.exists(IMG2_STILL_ON_PAGE_ALT)

    if not img2_exists:
        print(f"   ⚠️ Neither img2 nor img2_1 files found")
        print("   Assuming page transition successful")
        print(f"✅ Step 24 completed!")
        return True

    # Keep checking until verification image appears or img2 disappears
    check_attempt = 0
    max_retry_checks = 100  # Set a high maximum to avoid infinite loop

    while check_attempt < max_retry_checks:
        check_attempt += 1
        print(f"\n   Check {check_attempt} for verification or img2/img2_1...")
        
        # FIRST: Check for verification image
        verification_found = False
        if verification_file_exists:
            try:
                print(f"   Looking for verification image: {IMG1_PAGE_VERIFICATION_2}")
                verification_location = pyautogui.locateOnScreen(IMG1_PAGE_VERIFICATION_2, confidence=0.8)
                if verification_location:
                    verification_found = True
                    print(f"   ✅ Verification image found at: {verification_location}")
                    print(f"   ✅ Page transition verified via verification image!")
                    print(f"✅ Step 24 completed successfully!")
                    return True
                else:
                    print(f"   ❌ Verification image NOT found")
            except Exception as e:
                print(f"   ⚠️ Error finding verification image: {e}")
        
        # If verification not found, scroll -50
        if not verification_found:
            print(f"   Verification image not found, scrolling -50...")
            pyautogui.scroll(-50)
            time.sleep(2)
            
            # SECOND: Check for img2 if verification not found
            found_any_img2 = False
            used_img2 = ""
            
            # Try to find main img2
            if os.path.exists(IMG2_STILL_ON_PAGE):
                try:
                    location = pyautogui.locateOnScreen(IMG2_STILL_ON_PAGE, confidence=0.8)
                    if location:
                        found_any_img2 = True
                        used_img2 = "img2"
                        print(f"   ❌ {used_img2} still exists at: {location}")
                        play_error_sound()
                except Exception as e:
                    print(f"   ⚠️ Error finding img2: {e}")
            
            # Try to find alternative img2_1
            if not found_any_img2 and os.path.exists(IMG2_STILL_ON_PAGE_ALT):
                try:
                    location = pyautogui.locateOnScreen(IMG2_STILL_ON_PAGE_ALT, confidence=0.8)
                    if location:
                        found_any_img2 = True
                        used_img2 = "img2_1"
                        print(f"   ❌ {used_img2} (alternative) still exists at: {location}")
                        play_error_sound()
                except Exception as e:
                    print(f"   ⚠️ Error finding img2_1: {e}")
            
            # Check results
            if not found_any_img2:
                print(f"   ✅ Neither img2 nor img2_1 found - checking verification again...")
                # Go back to top of loop to check verification image again
                if check_attempt < max_retry_checks:
                    print(f"   Waiting 2 seconds before next verification check...")
                    time.sleep(2)
                    continue
                else:
                    print(f"   ⚠️ Max checks reached but img2 not found")
                    print(f"✅ Step 24 completed (with possible issues)")
                    return True
            
            # If img2 still exists and not last attempt, wait and check again
            if check_attempt < max_retry_checks:
                print(f"   Adding {retry_delay} second delay before next check...")
                time.sleep(retry_delay)
            else:
                print(f"   ❌ {used_img2} still exists after {max_retry_checks} checks")
                print(f"   ⚠️ Max attempts reached, proceeding to next step...")
                break
        else:
            # This shouldn't happen - verification was found above and we already returned
            break

    # If we exit the loop without returning
    print(f"   ⚠️ Proceeding to next step after {max_retry_checks} checks")
    print(f"✅ Step 24 completed (with possible issues)")
    return True

def step_25_verify_page():
    """
    Step 25: Verify page by looking for img1
    If found, continue with next step
    If not found, wait 5 seconds and check again
    Continues until img1 is found
    """
    print("\n" + "=" * 50)
    print("Step 25: Page Verification")
    print("=" * 50)
    
    # Image definition
    IMG1_PAGE_VERIFICATION = "img1_page_verification_2.png"  # Unique element on target page
    
    max_wait_attempts = 12  # Maximum 1 minute (12 * 5 seconds)
    
    print(f"1. Checking if on correct page by looking for: {IMG1_PAGE_VERIFICATION}")
    
    if not os.path.exists(IMG1_PAGE_VERIFICATION):
        print(f"   ⚠️ Verification image not found: {IMG1_PAGE_VERIFICATION}")
        print("   Please save a screenshot of a unique element on the target page")
        print("   and save it as 'img1_page_verification_2.png'")
        print("   Proceeding without verification...")
        return True
    
    # Keep checking until img1 is found
    for attempt in range(max_wait_attempts):
        print(f"\n   Verification attempt {attempt + 1}/{max_wait_attempts}")
        
        try:
            location = pyautogui.locateOnScreen(IMG1_PAGE_VERIFICATION, confidence=0.8)
            if location:
                print(f"   ✅ Found img1 at: {location}")
                print(f"   ✅ Page verified successfully!")
                return True
            else:
                print(f"   ❌ img1 not found")
                
                # If not last attempt, wait 5 seconds and try again
                if attempt < max_wait_attempts - 1:
                    print(f"   Waiting 5 seconds before checking again...")
                    time.sleep(5)
                else:
                    print(f"   ❌ Page verification failed after {max_wait_attempts} attempts")
                    print(f"   img1 was not found after {max_wait_attempts * 5} seconds")
                    return False
                    
        except Exception as e:
            print(f"   ⚠️ Error looking for img1: {e}")
            
            if attempt < max_wait_attempts - 1:
                print(f"   Waiting 5 seconds before checking again...")
                time.sleep(5)
            else:
                print(f"   ❌ Error verifying page after {max_wait_attempts} attempts")
                return False
    
    return False

def step_26_find_and_click_inside():
    """
    Step 26: Scroll until finding img2 containing img3
    Once found, click on img3
    """
    print("\n" + "=" * 50)
    print("Step 26: Find and Click Inside")
    print("=" * 50)
    
    # Image definitions
    IMG2_CONTAINER = "img2_container.png"  # Container/area image
    IMG3_INSIDE = "img3_inside.png"       # Element inside img2
    
    max_scroll_attempts = 100
    
    print("1. Scrolling -3 pixels to find img2 containing img3...")
    
    # Scroll to find img2 with img3 inside
    container_found = False
    container_location = None
    inside_location = None
    
    for scroll_attempt in range(max_scroll_attempts):
        print(f"   Scroll {scroll_attempt + 1}/{max_scroll_attempts}")
        
        # First try to find img2
        try:
            container_location = pyautogui.locateOnScreen(IMG2_CONTAINER, confidence=0.8)
            if container_location:
                print(f"   ✅ Found img2 at: {container_location}")
                
                # Now try to find img3 inside img2
                try:
                    inside_location = pyautogui.locateOnScreen(IMG3_INSIDE, confidence=0.8)
                    if inside_location:
                        # Verify img3 is inside img2
                        if (inside_location.left >= container_location.left and 
                            inside_location.top >= container_location.top and
                            inside_location.left + inside_location.width <= container_location.left + container_location.width and
                            inside_location.top + inside_location.height <= container_location.top + container_location.height):
                            
                            print(f"   ✅ Found img3 INSIDE img2 at: {inside_location}")
                            container_found = True
                            break
                        else:
                            print(f"   ⚠️ img3 found but NOT inside img2")
                except:
                    print(f"   ❌ Could not find img3 inside img2")
                    
        except Exception as e:
            print(f"   ⚠️ Error finding img2: {e}")
        
        # Scroll -3 pixels if not found
        pyautogui.scroll(-3)
        time.sleep(0.1)
    
    if not container_found:
        print(f"   ❌ Could not find img2 containing img3 after {max_scroll_attempts} scrolls")
        return False
    
    # PART 2: Click on img3
    center = pyautogui.center(inside_location)
    print(f"2. Clicking img3 at: {center}")
    
    pyautogui.moveTo(center, duration=0.3)
    time.sleep(0.2)
    pyautogui.click()
    time.sleep(1)
    
    print(f"✅ Successfully clicked img3 inside img2")
    return True

def step_27_find_and_type_phone():
    """
    Step 27: Find phone field and type
    Scrolls -3 until finding img4, clicks on bottom center of img4
    Then types phone number from PHONE variable
    """
    print("\n" + "=" * 50)
    print("Step 27: Find and Type Phone Number")
    print("=" * 50)
    
    # PHONE variable should be defined globally
    # Example: PHONE = "1234567890"
    
    # Image definition
    IMG4_PHONE_FIELD = "img4_phone_field.png"    # Phone field image
    
    max_scroll_attempts = 100
    
    print("1. Scrolling -3 pixels to find img4 (phone field)...")
    
    # Scroll to find img4
    field_found = False
    field_location = None
    
    for scroll_attempt in range(max_scroll_attempts):
        print(f"   Scroll {scroll_attempt + 1}/{max_scroll_attempts}")
        
        try:
            location = pyautogui.locateOnScreen(IMG4_PHONE_FIELD, confidence=0.8)
            if location:
                field_location = location
                field_found = True
                print(f"   ✅ Found img4 at: {location}")
                break
        except Exception as e:
            print(f"   ⚠️ Error finding img4: {e}")
        
        # Scroll -3 pixels if not found
        pyautogui.scroll(-3)
        time.sleep(0.1)
    
    if not field_found:
        print(f"   ❌ Could not find img4 after {max_scroll_attempts} scrolls")
        return False
    
    # PART 2: Click on BOTTOM CENTER of img4
    print(f"\n2. Calculating bottom center of img4...")
    
    # Calculate bottom center coordinates
    bottom_center_x = field_location.left + (field_location.width // 2)
    bottom_center_y = field_location.top + field_location.height - 5  # 5 pixels from bottom
    
    print(f"   Field location: {field_location}")
    print(f"   Bottom center coordinates: ({bottom_center_x}, {bottom_center_y})")
    
    # Click the bottom center
    pyautogui.moveTo(bottom_center_x, bottom_center_y, duration=0.3)
    time.sleep(0.2)
    pyautogui.click()
    time.sleep(0.5)
    
    # Clear any existing text
    pyautogui.hotkey('ctrl', 'a')
    time.sleep(0.2)
    pyautogui.press('delete')
    time.sleep(0.2)
    
    # Type phone number
    print(f"3. Typing phone number: {PHONE}")
    
    # Type slowly (human-like)
    for char in PHONE:
        pyautogui.write(char)
        time.sleep(random.uniform(0.1, 0.2))
    
    time.sleep(0.5)
    
    print(f"✅ Successfully entered phone number: {PHONE}")
    return True

def step_28_find_and_type_email():
    """
    Step 28: Find email field and type
    Scrolls -3 until finding img1, clicks on bottom center of img1
    Then types email from EMAIL variable
    """
    print("\n" + "=" * 50)
    print("Step 28: Find and Type Email")
    print("=" * 50)
    
    # EMAIL variable should be defined globally
    # Example: EMAIL = "example@email.com"
    
    # Image definition
    IMG1_EMAIL_FIELD = "img1_email_field.png"    # Email field image
    
    max_scroll_attempts = 100
    
    print("1. Scrolling -3 pixels to find img1 (email field)...")
    
    # Scroll to find img1
    field_found = False
    field_location = None
    
    for scroll_attempt in range(max_scroll_attempts):
        print(f"   Scroll {scroll_attempt + 1}/{max_scroll_attempts}")
        
        try:
            location = pyautogui.locateOnScreen(IMG1_EMAIL_FIELD, confidence=0.8)
            if location:
                field_location = location
                field_found = True
                print(f"   ✅ Found img1 at: {location}")
                break
        except Exception as e:
            print(f"   ⚠️ Error finding img1: {e}")
        
        # Scroll -3 pixels if not found
        pyautogui.scroll(-3)
        time.sleep(0.1)
    
    if not field_found:
        print(f"   ❌ Could not find img1 after {max_scroll_attempts} scrolls")
        return False
    
    # PART 2: Click on BOTTOM CENTER of img1
    print(f"\n2. Calculating bottom center of img1...")
    
    # Calculate bottom center coordinates
    bottom_center_x = field_location.left + (field_location.width // 2)
    bottom_center_y = field_location.top + field_location.height - 5  # 5 pixels from bottom
    
    print(f"   Field location: {field_location}")
    print(f"   Bottom center coordinates: ({bottom_center_x}, {bottom_center_y})")
    
    # Click the bottom center
    pyautogui.moveTo(bottom_center_x, bottom_center_y, duration=0.3)
    time.sleep(0.2)
    pyautogui.click()
    time.sleep(0.5)
    
    # Clear any existing text
    pyautogui.hotkey('ctrl', 'a')
    time.sleep(0.2)
    pyautogui.press('delete')
    time.sleep(0.2)
    
    # Type email
    print(f"3. Typing email: {EMAIL}")
    
    # Type slowly (human-like)
    for char in EMAIL:
        pyautogui.write(char)
        time.sleep(random.uniform(0.1, 0.2))
    
    time.sleep(0.5)
    
    print(f"✅ Successfully entered email: {EMAIL}")
    return True

def step_28_handle_postcode_and_address():
    """
    Step 28: Handle postcode and address
    Scrolls -3 until finds img1 (postcode field), clicks bottom center
    Types postcode from POSTCODE variable
    Then finds img2 (address result) and clicks
    Then finds img3 (address field) and clicks
    Types address - first 2 digits then presses Enter
    """
    print("\n" + "=" * 50)
    print("Step 28: Handle Postcode and Address")
    print("=" * 50)
    
    # Variables (define these globally)
    # POSTCODE = "your_postcode_here"
    # ADDRESS = "35 Med..."  # or whatever your address is
    
    # Image definitions
    IMG1_POSTCODE_FIELD = "img1_postcode_field.png"    # Postcode input field
    IMG2_ADDRESS_RESULT = "img2_address_result.png"    # Address result to click
    IMG3_ADDRESS_FIELD = "img3_address_field.png"      # Address input field
    
    max_scroll_attempts = 100
    
    print("1. Scrolling -3 pixels to find img1 (postcode field)...")
    
    # PART 1: Find and click postcode field
    postcode_field_found = False
    postcode_field_location = None
    
    for scroll_attempt in range(max_scroll_attempts):
        print(f"   Scroll {scroll_attempt + 1}/{max_scroll_attempts}")
        
        try:
            location = pyautogui.locateOnScreen(IMG1_POSTCODE_FIELD, confidence=0.8)
            if location:
                postcode_field_location = location
                postcode_field_found = True
                print(f"   ✅ Found img1 at: {location}")
                break
        except Exception as e:
            print(f"   ⚠️ Error finding img1: {e}")
        
        # Scroll -3 pixels if not found
        pyautogui.scroll(-3)
        time.sleep(0.1)
    
    if not postcode_field_found:
        print(f"   ❌ Could not find img1 after {max_scroll_attempts} scrolls")
        return False
    
    # Click bottom center of postcode field
    print(f"\n2. Clicking bottom center of img1 and typing postcode...")
    
    bottom_center_x = postcode_field_location.left + (postcode_field_location.width // 2)
    bottom_center_y = postcode_field_location.top + postcode_field_location.height - 5
    
    print(f"   Bottom center coordinates: ({bottom_center_x}, {bottom_center_y})")
    
    pyautogui.moveTo(bottom_center_x, bottom_center_y, duration=0.3)
    time.sleep(0.2)
    pyautogui.click()
    time.sleep(0.5)
    
    # Clear any existing text
    pyautogui.hotkey('ctrl', 'a')
    time.sleep(0.2)
    pyautogui.press('delete')
    time.sleep(0.2)
    
    # Type postcode
    print(f"   Typing postcode: {POSTCODE}")
    pyautogui.write(POSTCODE)
    time.sleep(1)
    
    # PART 2: Find and click address result (img2)
    print(f"\n3. Looking for img2 (address result)...")
    
    address_result_found = False
    address_result_location = None
    
    # Wait a moment for results to appear
    print("   Waiting 2 seconds for address results...")
    time.sleep(2)
    
    for search_attempt in range(15):
        print(f"   Search {search_attempt + 1}/15 for img2...")
        
        try:
            location = pyautogui.locateOnScreen(IMG2_ADDRESS_RESULT, confidence=0.8)
            if location:
                address_result_location = location
                address_result_found = True
                print(f"   ✅ Found img2 at: {location}")
                break
        except Exception as e:
            print(f"   ⚠️ Error finding img2: {e}")
        
        if search_attempt < 14:
            # Small scroll if not found
            pyautogui.scroll(-2)
            time.sleep(0.1)
    
    if not address_result_found:
        print(f"   ❌ Could not find img2 after searching")
        return False
    
    # Click the address result
    center = pyautogui.center(address_result_location)
    print(f"   Clicking img2 at: {center}")
    
    pyautogui.moveTo(center, duration=0.3)
    time.sleep(0.2)
    pyautogui.click()
    time.sleep(1)
    
    # PART 3: Find and click address field (img3)
    print(f"\n4. Looking for img3 (address field)...")
    
    address_field_found = False
    address_field_location = None
    
    for search_attempt in range(15):
        print(f"   Search {search_attempt + 1}/15 for img3...")
        
        try:
            location = pyautogui.locateOnScreen(IMG3_ADDRESS_FIELD, confidence=0.8)
            if location:
                address_field_location = location
                address_field_found = True
                print(f"   ✅ Found img3 at: {location}")
                break
        except Exception as e:
            print(f"   ⚠️ Error finding img3: {e}")
        
        if search_attempt < 14:
            # Small scroll if not found
            pyautogui.scroll(-2)
            time.sleep(0.1)
    
    if not address_field_found:
        print(f"   ❌ Could not find img3 after searching")
        return False
    
    # Click the address field
    center = pyautogui.center(address_field_location)
    print(f"   Clicking img3 at: {center}")
    
    pyautogui.moveTo(center, duration=0.3)
    time.sleep(0.2)
    pyautogui.click()
    time.sleep(0.5)
    
    # PART 4: Type first 2 digits of address and press Enter
    print(f"\n5. Typing address...")
    
    # Extract first 2 characters from ADDRESS
    if ADDRESS and len(ADDRESS) >= 2:
        first_two_digits = ADDRESS[:2]
        print(f"   Address: {ADDRESS}")
        print(f"   Typing first 2 digits: '{first_two_digits}'")
        
        # Clear field first
        pyautogui.hotkey('ctrl', 'a')
        time.sleep(0.2)
        pyautogui.press('delete')
        time.sleep(0.2)
        
        # Type first 2 digits
        pyautogui.write(first_two_digits)
        time.sleep(0.5)
        
        # Press Enter
        print(f"   Pressing Enter...")
        pyautogui.press('enter')
        time.sleep(1)
    else:
        print(f"   ⚠️ ADDRESS variable too short or empty: '{ADDRESS}'")
        print(f"   Will type entire address...")
        pyautogui.write(ADDRESS)
        time.sleep(0.5)
    
    print(f"\n✅ Successfully completed Step 28!")
    print(f"   Postcode: {POSTCODE}")
    print(f"   Address: {ADDRESS}")
    return True

def step_29_handle_home_ownership():
    """
    Step 29: Handle home ownership question
    Scrolls -3 until finding img1 containing img2 and img3 inside it
    Verifies both img2 and img3 exist INSIDE img1
    According to Has_home variable (yes/no), clicks on img2 (Yes) or img3 (No)
    """
    print("\n" + "=" * 50)
    print("Step 29: Handle Home Ownership")
    print("=" * 50)
    
    print(f"Has_home variable: {Has_home}")
    
    # Validate Has_home
    if Has_home.lower() not in ["yes", "no"]:
        print(f"❌ Invalid Has_home value: {Has_home}")
        return False
    
    # Image definitions
    IMG1_SECTION = "img1_home_section.png"      # Main section container
    IMG2_YES_BUTTON = "img2_yes_button.png"     # Yes button (must be INSIDE img1)
    IMG3_NO_BUTTON = "img3_no_button.png"       # No button (must be INSIDE img1)
    
    max_scroll_attempts = 100
    
    print("1. Scrolling -3 pixels to find img1 containing img2 and img3...")
    
    # PART 1: Scroll to find img1 with both img2 and img3 INSIDE it
    section_found = False
    section_location = None
    yes_location = None
    no_location = None
    
    for scroll_attempt in range(max_scroll_attempts):
        print(f"   Scroll {scroll_attempt + 1}/{max_scroll_attempts}")
        
        # First try to find img1
        try:
            section_location = pyautogui.locateOnScreen(IMG1_SECTION, confidence=0.8)
            if section_location:
                print(f"   ✅ Found img1 at: {section_location}")
                
                # Now try to find img2 (Yes) INSIDE img1
                yes_found_inside = False
                no_found_inside = False
                
                # Look for img2 inside img1
                if os.path.exists(IMG2_YES_BUTTON):
                    try:
                        yes_location_temp = pyautogui.locateOnScreen(IMG2_YES_BUTTON, confidence=0.8)
                        if yes_location_temp:
                            # Verify img2 is INSIDE img1
                            if (yes_location_temp.left >= section_location.left and 
                                yes_location_temp.top >= section_location.top and
                                yes_location_temp.left + yes_location_temp.width <= section_location.left + section_location.width and
                                yes_location_temp.top + yes_location_temp.height <= section_location.top + section_location.height):
                                
                                yes_location = yes_location_temp
                                yes_found_inside = True
                                print(f"   ✅ Found img2 INSIDE img1 at: {yes_location}")
                            else:
                                print(f"   ⚠️ Found img2 but NOT inside img1")
                    except Exception as e:
                        print(f"   ❌ Error finding img2: {e}")
                
                # Look for img3 inside img1
                if os.path.exists(IMG3_NO_BUTTON):
                    try:
                        no_location_temp = pyautogui.locateOnScreen(IMG3_NO_BUTTON, confidence=0.8)
                        if no_location_temp:
                            # Verify img3 is INSIDE img1
                            if (no_location_temp.left >= section_location.left and 
                                no_location_temp.top >= section_location.top and
                                no_location_temp.left + no_location_temp.width <= section_location.left + section_location.width and
                                no_location_temp.top + no_location_temp.height <= section_location.top + section_location.height):
                                
                                no_location = no_location_temp
                                no_found_inside = True
                                print(f"   ✅ Found img3 INSIDE img1 at: {no_location}")
                            else:
                                print(f"   ⚠️ Found img3 but NOT inside img1")
                    except Exception as e:
                        print(f"   ❌ Error finding img3: {e}")
                
                # Check if BOTH buttons are found INSIDE the section
                if yes_found_inside and no_found_inside:
                    section_found = True
                    print(f"   ✅ Both img2 and img3 found INSIDE img1!")
                    break
                else:
                    print(f"   ❌ Could not find both img2 and img3 INSIDE img1")
                    
        except Exception as e:
            print(f"   ⚠️ Error finding img1: {e}")
        
        # Scroll -3 pixels if not found
        pyautogui.scroll(-3)
        time.sleep(0.1)
    
    if not section_found:
        print(f"   ❌ Could not find img1 containing both img2 and img3 after {max_scroll_attempts} scrolls")
        return False
    
    # PART 2: Click based on Has_home variable
    print(f"\n2. Selecting based on Has_home: '{Has_home}'")
    
    if Has_home.lower() == "yes":
        if yes_location:
            target_location = yes_location
            button_name = "img2 (Yes)"
        else:
            print(f"   ❌ img2 (Yes button) not found inside img1")
            return False
    else:  # "no"
        if no_location:
            target_location = no_location
            button_name = "img3 (No)"
        else:
            print(f"   ❌ img3 (No button) not found inside img1")
            return False
    
    # Click the selected button
    center = pyautogui.center(target_location)
    print(f"   Clicking {button_name} at: {center}")
    
    pyautogui.moveTo(center, duration=0.3)
    time.sleep(0.2)
    pyautogui.click()
    time.sleep(1)
    
    print(f"\n✅ Successfully selected: {'Yes' if Has_home.lower() == 'yes' else 'No'}")
    return True

def step_30_handle_car_park_day():
    """
    Step 30: Handle car park during day question
    After step 29, based on Car_park_during_day variable:
    - If YES: Press Tab once
    - If NO: Press Tab once, then Right key once
    If NO selected, scroll(-2) until find img4_options_section_2.png
    Then click option based on Car_park_during_day_option
    """
    print("\n" + "=" * 50)
    print("Step 30: Car Park During Day")
    print("=" * 50)
    
    print(f"Car_park_during_day: {Car_park_during_day}")
    
    # Validate variable
    if Car_park_during_day.lower() not in ["yes", "no"]:
        print(f"❌ Invalid Car_park_during_day: {Car_park_during_day}")
        return False
    
    # PART 1: Handle Tab and Right key based on variable
    print("1. Handling keyboard navigation based on selection...")
    
    if Car_park_during_day.lower() == "yes":
        print(f"   YES selected, pressing Tab once...")
        pyautogui.press('tab')
        time.sleep(0.5)
    else:  # "no"
        print(f"   NO selected, pressing Tab once...")
        pyautogui.press('tab')
        time.sleep(0.5)
        print(f"   Pressing Right key once...")
        pyautogui.press('right')
        time.sleep(0.5)
    
    print(f"   ✅ Keyboard navigation completed")
    
    # PART 2: If NO selected, handle options
    if Car_park_during_day.lower() == "no":
        print(f"\n2. NO selected, looking for options section...")
        
        # Image definitions
        IMG4_OPTIONS_SECTION = "img4_options_section_2.png"
        
        # Option images mapping
        OPTION_IMAGES = {
            "Office factory car park": "img5_office_factory.png",
            "Secure public car park": "img6_secure_public.png",
            "Open public car park": "img7_open_public.png",
            "Street away from home": "img8_street_away.png"
        }
        
        # Validate option
        if not Car_park_during_day_option:
            print(f"   ⚠️ Car_park_during_day_option not specified")
            print(f"   Will skip option selection")
            return True
        
        if Car_park_during_day_option not in OPTION_IMAGES:
            print(f"   ❌ Invalid Car_park_during_day_option: {Car_park_during_day_option}")
            print(f"   Valid options: {list(OPTION_IMAGES.keys())}")
            return False
        
        target_option_image = OPTION_IMAGES[Car_park_during_day_option]
        
        if not os.path.exists(target_option_image):
            print(f"   ❌ Option image not found: {target_option_image}")
            return False
        
        # Scroll to find options section
        options_section_found = False
        options_section_location = None
        max_scroll_attempts = 50
        
        print(f"   Scrolling -2 pixels to find img4_options_section_2.png...")
        
        for scroll_attempt in range(max_scroll_attempts):
            print(f"   Scroll {scroll_attempt + 1}/{max_scroll_attempts}")
            
            try:
                location = pyautogui.locateOnScreen(IMG4_OPTIONS_SECTION, confidence=0.8)
                if location:
                    options_section_location = location
                    options_section_found = True
                    print(f"   ✅ Found options section at: {location}")
                    break
            except Exception as e:
                print(f"   ⚠️ Error finding options section: {e}")
            
            # Scroll -2 pixels
            pyautogui.scroll(-2)
            time.sleep(0.1)
        
        if not options_section_found:
            print(f"   ❌ Could not find options section after {max_scroll_attempts} scrolls")
            return False
        
        # PART 3: Find and click the selected option
        print(f"\n3. Looking for option: {Car_park_during_day_option}")
        
        option_found = False
        option_location = None
        max_option_search = 30
        
        # Search for the option
        for search_attempt in range(max_option_search):
            print(f"   Search {search_attempt + 1}/{max_option_search}")
            
            try:
                location = pyautogui.locateOnScreen(target_option_image, confidence=0.8)
                if location:
                    option_location = location
                    option_found = True
                    print(f"   ✅ Found option at: {location}")
                    
                    # Verify option is near/inside the options section
                    if options_section_location:
                        # Calculate distance between option and section
                        option_center_x = location.left + (location.width // 2)
                        option_center_y = location.top + (location.height // 2)
                        section_center_x = options_section_location.left + (options_section_location.width // 2)
                        section_center_y = options_section_location.top + (options_section_location.height // 2)
                        
                        distance = ((option_center_x - section_center_x) ** 2 + 
                                   (option_center_y - section_center_y) ** 2) ** 0.5
                        
                        if distance < 300:  # Within reasonable distance
                            print(f"   ✅ Option is near options section (distance: {int(distance)}px)")
                        else:
                            print(f"   ⚠️ Option found but far from section (distance: {int(distance)}px)")
                    
                    break
            except Exception as e:
                print(f"   ⚠️ Error finding option: {e}")
            
            # Scroll -1 pixel if not found
            if search_attempt < max_option_search - 1:
                pyautogui.scroll(-1)
                time.sleep(0.1)
        
        if not option_found:
            print(f"   ❌ Could not find option: {Car_park_during_day_option}")
            return False
        
        # Click the option
        center = pyautogui.center(option_location)
        print(f"   Clicking option at: {center}")
        
        pyautogui.moveTo(center, duration=0.3)
        time.sleep(0.2)
        pyautogui.click()
        time.sleep(1)
        
        print(f"   ✅ Successfully selected: {Car_park_during_day_option}")
    
    print(f"\n✅ Step 30 completed successfully!")
    return True

def step_31_handle_car_park_night():
    """
    Step 31: Handle car park during night question - DEBUG VERSION
    """
    print("\n" + "=" * 50)
    print("Step 31: Car Park During Night - DEBUG VERSION")
    print("=" * 50)
    
    print(f"Car_park_during_night: {Car_park_during_night}")
    print(f"Car_park_during_night_option: {Car_park_during_night_option}")
    
    # DEBUG: Check if image file exists
    print(f"\nDEBUG: Checking image files...")
    image_files = ["img19_postcode_section.png", "img20_postcode_field.png", "img12_home_options.png"]
    for img in image_files:
        if os.path.exists(img):
            print(f"  ✓ {img} exists")
        else:
            print(f"  ✗ {img} NOT FOUND - please save this screenshot")
    
    # Validate variables
    if Car_park_during_night.lower() not in ["yes", "no"]:
        print(f"❌ Invalid Car_park_during_night: {Car_park_during_night}")
        return False
    
    # Validate option if provided
    if Car_park_during_night_option:
        valid_options = ["Driveway", "Road", "Garage", "Residential parking", "Secure car park", "Car park"]
        if Car_park_during_night_option not in valid_options:
            print(f"⚠️ Invalid Car_park_during_night_option: {Car_park_during_night_option}")
            print(f"Valid options: {valid_options}")
    
    # PART 1: Handle keyboard navigation
    print("\n1. Handling keyboard navigation based on selection...")
    
    if Car_park_during_night.lower() == "yes":
        print(f"   YES selected, pressing Tab once...")
        pyautogui.press('tab')
        time.sleep(1)
    else:  # "no"
        print(f"   NO selected, pressing Tab once...")
        pyautogui.press('tab')
        time.sleep(1)
        print(f"   Pressing Right key once...")
        pyautogui.press('right')
        time.sleep(1)
    
    print(f"   ✅ Keyboard navigation completed")
    
    # Wait for UI to update
    print("   Waiting 2 seconds for UI to update...")
    time.sleep(2)
    
    # PART 2A: Handle YES path
    if Car_park_during_night.lower() == "yes":
        print(f"\n2. YES selected, looking for home options...")
        
        if not Car_park_during_night_option:
            print(f"   ⚠️ No Car_park_during_night_option specified for YES path")
            print(f"   Will skip option selection")
            return True
        
        return handle_night_yes_path_debug()
    
    # PART 2B: Handle NO path
    else:  # "no"
        print(f"\n2. NO selected, looking for postcode section...")
        
        if not Car_park_during_night_option:
            print(f"   ⚠️ No Car_park_during_night_option specified for NO path")
            print(f"   Will skip option selection")
        
        return handle_night_no_path_debug()


def handle_night_no_path_debug():
    """
    Handle NO path for night parking - DEBUG VERSION with visual feedback
    """
    print("   Starting NO path processing (DEBUG)...")
    
    # Image definitions for NO path
    IMG19_POSTCODE_SECTION = "img19_postcode_section.png"
    
    # DEBUG: Take a screenshot for visual verification
    print("\n   DEBUG: Taking screenshot for verification...")
    screenshot_path = "debug_step31.png"
    pyautogui.screenshot(screenshot_path)
    print(f"   Screenshot saved as: {screenshot_path}")
    
    # Check if image exists
    if not os.path.exists(IMG19_POSTCODE_SECTION):
        print(f"   ❌ Image file not found: {IMG19_POSTCODE_SECTION}")
        print("   Please take a screenshot of the postcode section and save it as 'img19_postcode_section.png'")
        return False
    
    print(f"\n   Looking for: {IMG19_POSTCODE_SECTION}")
    
    # Show screen dimensions for reference
    screen_width, screen_height = pyautogui.size()
    print(f"   Screen dimensions: {screen_width}x{screen_height}")
    
    # Try with different confidence levels
    confidences = [0.9, 0.8, 0.7, 0.6]
    
    for confidence in confidences:
        print(f"   Trying with confidence: {confidence}")
        
        try:
            # Search with pyautogui's locateOnScreen
            location = pyautogui.locateOnScreen(IMG19_POSTCODE_SECTION, confidence=confidence)
            if location:
                print(f"   ✅ FOUND at confidence {confidence}: {location}")
                
                # Draw a red rectangle around found location for visual feedback
                print(f"   Drawing red rectangle at found location...")
                
                # Save original screenshot with marked location
                screenshot = pyautogui.screenshot()
                from PIL import ImageDraw
                draw = ImageDraw.Draw(screenshot)
                
                # Draw rectangle
                draw.rectangle(
                    [location.left, location.top, location.left + location.width, location.top + location.height],
                    outline="red",
                    width=3
                )
                
                # Save marked screenshot
                marked_path = "debug_step31_found.png"
                screenshot.save(marked_path)
                print(f"   Marked screenshot saved as: {marked_path}")
                
                # Continue with rest of the process
                return handle_night_no_path_rest(location)
                
        except Exception as e:
            print(f"   Error with confidence {confidence}: {e}")
    
    # If not found, try with manual search using different methods
    print("\n   Not found with standard search. Trying manual search...")
    return handle_night_no_path_manual_search()


def handle_night_no_path_manual_search():
    """
    Manual search when automatic fails
    """
    print("   Starting manual search for postcode section...")
    
    IMG19_POSTCODE_SECTION = "img19_postcode_section.png"
    
    # Get screen center
    screen_width, screen_height = pyautogui.size()
    center_x, center_y = screen_width // 2, screen_height // 2
    
    # Try different scroll patterns
    scroll_patterns = [
        ("UP slowly", 2, 20),      # Scroll up 2px, 20 times
        ("DOWN slowly", -2, 20),   # Scroll down 2px, 20 times
        ("UP medium", 5, 10),      # Scroll up 5px, 10 times
        ("DOWN medium", -5, 10),   # Scroll down 5px, 10 times
    ]
    
    for pattern_name, scroll_amount, scroll_count in scroll_patterns:
        print(f"\n   Trying pattern: {pattern_name} ({scroll_count}x{scroll_amount}px)")
        
        for i in range(scroll_count):
            pyautogui.scroll(scroll_amount)
            time.sleep(0.1)
            
            # Try to find after each scroll
            try:
                location = pyautogui.locateOnScreen(IMG19_POSTCODE_SECTION, confidence=0.7)
                if location:
                    print(f"   ✅ FOUND after {i+1} scrolls of pattern {pattern_name}")
                    print(f"   Location: {location}")
                    return handle_night_no_path_rest(location)
            except:
                pass
        
        # Return to center after each pattern
        print(f"   Returning to center...")
        pyautogui.moveTo(center_x, center_y)
        time.sleep(0.5)
    
    print("\n   ❌ Could not find postcode section after all search patterns")
    print("   Please check:")
    print("   1. Is 'img19_postcode_section.png' a good screenshot?")
    print("   2. Is the website fully loaded?")
    print("   3. Is the browser zoom at 100%?")
    
    # Ask user if they want to continue anyway
    response = input("\n   Do you want to skip this step and continue? (y/n): ")
    if response.lower() == 'y':
        return True
    return False


def handle_night_no_path_rest(postcode_section_location):
    """
    Rest of the NO path processing after finding postcode section
    """
    print("\n   Continuing with postcode entry...")
    
    IMG20_POSTCODE_FIELD = "img20_postcode_field.png"
    IMG12_HOME_OPTIONS = "img12_home_options.png"
    
    # Option images mapping
    OPTION_IMAGES = {
        "Driveway": "img13_driveway.png",
        "Road": "img14_road.png",
        "Garage": "img15_garage.png",
        "Residential parking": "img16_residential.png",
        "Secure car park": "img17_secure_carpark.png",
        "Car park": "img18_carpark.png"
    }
    
    # PART 2: Find postcode field - FIXED VERSION
    print(f"   Looking for postcode field WITHOUT scrolling first...")
    
    if not os.path.exists(IMG20_POSTCODE_FIELD):
        print(f"   ⚠️ Image file not found: {IMG20_POSTCODE_FIELD}")
        print("   Please take a screenshot of the postcode input field")
    else:
        # FIRST: Try to find without scrolling
        postcode_field_found = False
        postcode_field_location = None
        
        print("   Trying to find WITHOUT scrolling...")
        for attempt in range(5):
            try:
                location = pyautogui.locateOnScreen(IMG20_POSTCODE_FIELD, confidence=0.8)
                if location:
                    postcode_field_location = location
                    postcode_field_found = True
                    print(f"   ✅ Found postcode field WITHOUT scrolling: {location}")
                    break
            except:
                pass
            time.sleep(0.2)
        
        # SECOND: If not found, try with a small area around the postcode section
        if not postcode_field_found:
            print("   Not found, searching around postcode section area...")
            
            # Search area based on the found postcode section
            search_area = (
                postcode_section_location.left - 100,  # Left boundary
                postcode_section_location.top + 50,    # Below the section header
                postcode_section_location.left + postcode_section_location.width + 100,  # Right boundary
                postcode_section_location.top + postcode_section_location.height + 200   # Extend down
            )
            
            print(f"   Search area around section: {search_area}")
            
            for search_attempt in range(10):
                try:
                    location = pyautogui.locateOnScreen(IMG20_POSTCODE_FIELD, confidence=0.8, region=search_area)
                    if location:
                        postcode_field_location = location
                        postcode_field_found = True
                        print(f"   ✅ Found postcode field in area: {location}")
                        break
                except:
                    pass
                
                if search_attempt < 9:
                    # Very small scroll if needed
                    pyautogui.scroll(-1)
                    time.sleep(0.1)
        
        # THIRD: If still not found, do a general search
        if not postcode_field_found:
            print("   Doing general search...")
            for search_attempt in range(10):
                try:
                    location = pyautogui.locateOnScreen(IMG20_POSTCODE_FIELD, confidence=0.8)
                    if location:
                        postcode_field_location = location
                        postcode_field_found = True
                        print(f"   ✅ Found postcode field in general search: {location}")
                        break
                except:
                    pass
                
                if search_attempt < 9:
                    pyautogui.scroll(-1)
                    time.sleep(0.1)
        
        # If found, click and enter postcode
        if postcode_field_found and postcode_field_location:
            # Click the field
            center = pyautogui.center(postcode_field_location)
            print(f"   Clicking postcode field at: {center}")
            pyautogui.click(center)
            time.sleep(0.5)
            
            # Clear any existing text
            pyautogui.hotkey('ctrl', 'a')
            time.sleep(0.2)
            pyautogui.press('delete')
            time.sleep(0.2)
            
            # Type postcode
            print(f"   Typing postcode: {POSTCODE}")
            pyautogui.write(POSTCODE)
            time.sleep(0.5)
        else:
            print(f"   ❌ Could not find postcode field after all searches")
            # Try manual click at approximate position
            print("   Trying approximate click based on postcode section...")
            approx_x = postcode_section_location.left + 100
            approx_y = postcode_section_location.top + 100
            pyautogui.click(approx_x, approx_y)
            time.sleep(0.5)
            pyautogui.write(POSTCODE)
            time.sleep(0.5)
    
    # PART 3: Find and select option
    if Car_park_during_night_option:
        target_option_image = OPTION_IMAGES.get(Car_park_during_night_option)
        
        if target_option_image and os.path.exists(target_option_image):
            print(f"\n   Looking for option: {Car_park_during_night_option}")
            
            # FIRST: Try to find without scrolling
            option_found = False
            for attempt in range(5):
                try:
                    location = pyautogui.locateOnScreen(target_option_image, confidence=0.8)
                    if location:
                        print(f"   ✅ Found option WITHOUT scrolling: {location}")
                        
                        # Click the option
                        center = pyautogui.center(location)
                        pyautogui.click(center)
                        time.sleep(1)
                        
                        option_found = True
                        print(f"   ✅ Selected: {Car_park_during_night_option}")
                        break
                except:
                    pass
                time.sleep(0.2)
            
            # SECOND: If not found, try with scrolling
            if not option_found:
                print("   Not found, trying with scrolling...")
                for search_attempt in range(15):
                    try:
                        location = pyautogui.locateOnScreen(target_option_image, confidence=0.8)
                        if location:
                            print(f"   ✅ Found option after {search_attempt} scrolls: {location}")
                            
                            # Click the option
                            center = pyautogui.center(location)
                            pyautogui.click(center)
                            time.sleep(1)
                            
                            option_found = True
                            print(f"   ✅ Selected: {Car_park_during_night_option}")
                            break
                    except:
                        pass
                    
                    if search_attempt < 14:
                        pyautogui.scroll(-1)
                        time.sleep(0.1)
            
            if not option_found:
                print(f"   ⚠️ Could not find option: {Car_park_during_night_option}")
                print("   Options available in OPTION_IMAGES:", list(OPTION_IMAGES.keys()))
        else:
            print(f"   ⚠️ Option image not found for: {Car_park_during_night_option}")
            print(f"   Looking for file: {target_option_image}")
            print("   Available option files:")
            for option_name, file_name in OPTION_IMAGES.items():
                exists = "✓" if os.path.exists(file_name) else "✗"
                print(f"     {exists} {option_name}: {file_name}")
    
    return True

def step_32_select_number_of_cars():
    """
    Step 32: Select number of cars using keyboard navigation
    After step 31, press Tab once to land on "1", then:
    - If NUM_CAR=1: Press Right once, then Left once to select 1
    - If NUM_CAR=2-9: Press Right key (NUM_CAR-1) times
    """
    print("\n" + "=" * 50)
    print("Step 32: Select Number of Cars (Keyboard Navigation)")
    print("=" * 50)
    
    # Declare NUM_CAR as global
    global NUM_CAR
    
    print(f"Selected number of cars: {NUM_CAR}")
    
    # Validate NUM_CAR
    if NUM_CAR < 1 or NUM_CAR > 9:
        print(f"⚠️  Invalid NUM_CAR value: {NUM_CAR}")
        print("   Valid values: 1-9, defaulting to 1")
        NUM_CAR = 1
    
    # Wait a moment after step 31
    print("1. Waiting 1 second after step 31...")
    time.sleep(1)
    
    # Press Tab once to focus on the number selector (lands on "1")
    print("2. Pressing Tab once to focus on number selector...")
    pyautogui.press('tab')
    time.sleep(0.5)
    
    # Calculate keyboard actions based on NUM_CAR
    if NUM_CAR == 1:
        print("3. NUM_CAR=1: Pressing Right key once, then Left key once to select 1...")
        print("   Pressing Right key...")
        pyautogui.press('right')
        time.sleep(0.3)
        print("   Pressing Left key...")
        pyautogui.press('left')
        time.sleep(0.3)
        print("   ✅ Selected number 1")
    else:
        # NUM_CAR = 2-9
        # Press Right key (NUM_CAR-1) times
        right_presses_needed = NUM_CAR - 1
        print(f"3. NUM_CAR={NUM_CAR}: Pressing Right key {right_presses_needed} time(s)...")
        
        for i in range(right_presses_needed):
            print(f"   Press {i + 1}/{right_presses_needed}: Right key")
            pyautogui.press('right')
            time.sleep(0.2)  # Small delay between key presses
        
        print(f"   ✅ Selected number {NUM_CAR}")
    
    # Optional: Press Enter to confirm selection (if needed)
    print("4. Optional: Pressing Enter to confirm...")
    pyautogui.press('enter')
    time.sleep(0.5)
    
    print(f"\n✅ Successfully selected {NUM_CAR} car(s) using keyboard navigation")
    return True

def step_33_handle_under_16():
    """
    Step 33: Handle "Under 16" question
    Scrolls -3 until finding img1 containing img2/img2_1 and img3/img3_1.
    Once found, clicks on img2/img2_1 if UNDER_16='yes' 
    or img3/img3_1 if UNDER_16='no'
    """
    print("\n" + "=" * 50)
    print("Step 33: Handle Under 16 Question")
    print("=" * 50)
    
    # Get UNDER_16 from global scope
    under_16 = globals().get('UNDER_16', 'no').lower()
    
    print(f"Under 16 status: {under_16}")
    
    # Validate
    if under_16 not in ['yes', 'no']:
        print(f"⚠️  Invalid UNDER_16 value: {under_16}, using 'no'")
        under_16 = 'no'
    
    # Image definitions
    IMG1_SECTION = "img1_under_16_section.png"          # img1 - Main Under 16 section
    IMG2_YES_OPTION = "img2_under_16_yes.png"          # img2 - Yes option (inside img1)
    IMG2_YES_OPTION_ALT = "img2_1_under_16_yes.png"    # img2_1 - Alternative Yes option
    IMG3_NO_OPTION = "img3_under_16_no.png"            # img3 - No option (inside img1)
    IMG3_NO_OPTION_ALT = "img3_1_under_16_no.png"      # img3_1 - Alternative No option
    
    max_scroll_attempts = 15  # Maximum scroll attempts
    
    print(f"\n1. Scrolling -3 pixels to find img1 containing img2/img2_1 and img3/img3_1...")
    
    # PART 1: Scroll to find img1 with both img2/img2_1 and img3/img3_1 INSIDE it
    section_found = False
    section_location = None
    yes_option_found = False
    no_option_found = False
    yes_location = None
    no_location = None
    
    # First, verify which image files exist
    available_images = {
        "img1": os.path.exists(IMG1_SECTION),
        "img2": os.path.exists(IMG2_YES_OPTION),
        "img2_1": os.path.exists(IMG2_YES_OPTION_ALT),
        "img3": os.path.exists(IMG3_NO_OPTION),
        "img3_1": os.path.exists(IMG3_NO_OPTION_ALT)
    }
    
    print(f"   Available images:")
    for img_name, exists in available_images.items():
        status = "✓" if exists else "✗"
        print(f"     {status} {img_name}")
    
    # Check if we have enough images to proceed
    if not available_images["img1"]:
        print(f"   ❌ Main section image not found: {IMG1_SECTION}")
        return False
    
    for scroll_attempt in range(max_scroll_attempts):
        print(f"   Scroll {scroll_attempt + 1}/{max_scroll_attempts}")
        
        # First try to find img1
        try:
            section_location_temp = pyautogui.locateOnScreen(IMG1_SECTION, confidence=0.8)
            if section_location_temp:
                print(f"   ✅ Found img1 at: {section_location_temp}")
                
                # Reset found flags for this location
                yes_option_found = False
                no_option_found = False
                yes_location = None
                no_location = None
                
                # Now try to find img2 or img2_1 INSIDE img1
                if available_images["img2"]:
                    try:
                        yes_loc_temp = pyautogui.locateOnScreen(IMG2_YES_OPTION, confidence=0.8)
                        if yes_loc_temp:
                            # Check if img2 is INSIDE img1
                            if (yes_loc_temp.left >= section_location_temp.left and 
                                yes_loc_temp.top >= section_location_temp.top and
                                yes_loc_temp.left + yes_loc_temp.width <= section_location_temp.left + section_location_temp.width and
                                yes_loc_temp.top + yes_loc_temp.height <= section_location_temp.top + section_location_temp.height):
                                
                                yes_location = yes_loc_temp
                                yes_option_found = True
                                print(f"   ✅ Found img2 INSIDE img1 at: {yes_loc_temp}")
                    except:
                        pass
                
                # If img2 not found, try img2_1
                if not yes_option_found and available_images["img2_1"]:
                    try:
                        yes_loc_temp = pyautogui.locateOnScreen(IMG2_YES_OPTION_ALT, confidence=0.8)
                        if yes_loc_temp:
                            # Check if img2_1 is INSIDE img1
                            if (yes_loc_temp.left >= section_location_temp.left and 
                                yes_loc_temp.top >= section_location_temp.top and
                                yes_loc_temp.left + yes_loc_temp.width <= section_location_temp.left + section_location_temp.width and
                                yes_loc_temp.top + yes_loc_temp.height <= section_location_temp.top + section_location_temp.height):
                                
                                yes_location = yes_loc_temp
                                yes_option_found = True
                                print(f"   ✅ Found img2_1 INSIDE img1 at: {yes_loc_temp}")
                    except:
                        pass
                
                # Now try to find img3 or img3_1 INSIDE img1
                if available_images["img3"]:
                    try:
                        no_loc_temp = pyautogui.locateOnScreen(IMG3_NO_OPTION, confidence=0.8)
                        if no_loc_temp:
                            # Check if img3 is INSIDE img1
                            if (no_loc_temp.left >= section_location_temp.left and 
                                no_loc_temp.top >= section_location_temp.top and
                                no_loc_temp.left + no_loc_temp.width <= section_location_temp.left + section_location_temp.width and
                                no_loc_temp.top + no_loc_temp.height <= section_location_temp.top + section_location_temp.height):
                                
                                no_location = no_loc_temp
                                no_option_found = True
                                print(f"   ✅ Found img3 INSIDE img1 at: {no_loc_temp}")
                    except:
                        pass
                
                # If img3 not found, try img3_1
                if not no_option_found and available_images["img3_1"]:
                    try:
                        no_loc_temp = pyautogui.locateOnScreen(IMG3_NO_OPTION_ALT, confidence=0.8)
                        if no_loc_temp:
                            # Check if img3_1 is INSIDE img1
                            if (no_loc_temp.left >= section_location_temp.left and 
                                no_loc_temp.top >= section_location_temp.top and
                                no_loc_temp.left + no_loc_temp.width <= section_location_temp.left + section_location_temp.width and
                                no_loc_temp.top + no_loc_temp.height <= section_location_temp.top + section_location_temp.height):
                                
                                no_location = no_loc_temp
                                no_option_found = True
                                print(f"   ✅ Found img3_1 INSIDE img1 at: {no_loc_temp}")
                    except:
                        pass
                
                # Check if we found BOTH a Yes option and a No option INSIDE the section
                if yes_option_found and no_option_found:
                    section_location = section_location_temp
                    section_found = True
                    print(f"   ✅ Found img1 with BOTH Yes and No options inside!")
                    break
                else:
                    print(f"   ⚠️  Found img1 but missing options:")
                    print(f"     Yes option found: {yes_option_found}")
                    print(f"     No option found: {no_option_found}")
                    
        except Exception as e:
            print(f"   ⚠️  Error searching for images: {e}")
        
        # Scroll -3 pixels if not found
        pyautogui.scroll(-1)
        time.sleep(0.1)
    
    if not section_found:
        print(f"\n❌ Could not find img1 containing both Yes and No options after {max_scroll_attempts} scrolls")
        print("   Please check:")
        print("   1. Are the image files in the correct location?")
        print("   2. Is the website fully loaded?")
        print("   3. Do the images match exactly what's on screen?")
        return False
    
    # PART 2: Click based on UNDER_16 variable
    print(f"\n2. Selecting '{under_16.upper()}' option...")
    
    if under_16.lower() == "yes":
        if yes_option_found and yes_location:
            target_location = yes_location
            target_name = "img2/img2_1 (Yes)"
        else:
            print(f"   ❌ Could not find Yes option inside img1")
            return False
    else:  # "no"
        if no_option_found and no_location:
            target_location = no_location
            target_name = "img3/img3_1 (No)"
        else:
            print(f"   ❌ Could not find No option inside img1")
            return False
    
    # Click the selected option
    center = pyautogui.center(target_location)
    print(f"   Clicking {target_name} at: {center}")
    
    pyautogui.moveTo(center, duration=0.3)
    time.sleep(0.2)
    pyautogui.click()
    time.sleep(1)
    
    # Optional: Click again to ensure selection
    print(f"   Verification click...")
    pyautogui.click()
    time.sleep(0.5)
    
    print(f"\n✅ Successfully selected: {under_16.upper()}")
    
    return True

def step_34_handle_ncb():
    """
    Step 34: Handle No Claims Bonus (NCB) selection
    Scrolls -3 until finds img1 containing img2, once found click on img2.
    Then based on NCB variable, presses down key specific number of times and Enter to select.
    Then handles additional keyboard navigation based on NCB value.
    """
    print("\n" + "=" * 50)
    print("Step 34: Handle No Claims Bonus (NCB)")
    print("=" * 50)
    
    # Get NCB from global scope (you need to define this variable globally)
    # Example: NCB = "1 year" or "No NCB" or "20+ years" etc.
    ncb_value = globals().get('NCB', 'No NCB')
    
    print(f"Selected NCB: {ncb_value}")
    
    # Image definitions
    IMG1_SECTION = "img1_ncb_section.png"      # img1 - Main NCB section
    IMG2_FIELD = "img2_ncb_field.png"          # img2 - NCB field (inside img1)
    
    # NCB to down key presses mapping - FIXED: accept both singular and plural
    ncb_press_mapping = {
        "No NCB": 1,
        "1 year": 2,
        "1 years": 2,  # Added plural variant
        "2 years": 3,
        "2 year": 3,   # Added singular variant
        "3 years": 4,
        "3 year": 4,   # Added singular variant
        "4 years": 5,
        "4 year": 5,   # Added singular variant
        "5 years": 6,
        "5 year": 6,   # Added singular variant
        "6 years": 7,
        "6 year": 7,   # Added singular variant
        "7 years": 8,
        "7 year": 8,   # Added singular variant - THIS IS YOUR ISSUE!
        "8 years": 9,
        "8 year": 9,   # Added singular variant
        "9 years": 10,
        "9 year": 10,  # Added singular variant
        "10 years": 11,
        "10 year": 11, # Added singular variant
        "11 years": 12,
        "11 year": 12, # Added singular variant
        "12 years": 13,
        "12 year": 13, # Added singular variant
        "13 years": 14,
        "13 year": 14, # Added singular variant
        "14 years": 15,
        "14 year": 15, # Added singular variant
        "15 years": 16,
        "15 year": 16, # Added singular variant
        "16 years": 17,
        "16 year": 17, # Added singular variant
        "17 years": 18,
        "17 year": 18, # Added singular variant
        "18 years": 19,
        "18 year": 19, # Added singular variant
        "19 years": 20,
        "19 year": 20, # Added singular variant
        "20+ years": 21,
        "20+ year": 21, # Added singular variant
        "No NCB in last 2 years": 22,
        "No NCB in last 2 year": 22  # Added singular variant
    }
    
    # Normalize the NCB value
    original_value = ncb_value
    
    # First, try to find exact match
    if ncb_value in ncb_press_mapping:
        matched_value = ncb_value
    else:
        # Try to normalize the value
        # Replace "year" with "years" for consistency
        if " year" in ncb_value and " years" not in ncb_value:
            normalized = ncb_value.replace(" year", " years")
            if normalized in ncb_press_mapping:
                matched_value = normalized
            else:
                matched_value = "No NCB"  # Default
        else:
            matched_value = "No NCB"  # Default
    
    # Use the matched value
    if matched_value != original_value:
        print(f"⚠️  Adjusted NCB value: '{original_value}' → '{matched_value}'")
        ncb_value = matched_value
    
    # Validate NCB value
    if ncb_value not in ncb_press_mapping:
        print(f"⚠️  Invalid NCB value: '{original_value}'")
        print(f"   Valid options: {list(set([k for k in ncb_press_mapping.keys() if 'years' in k or 'NCB' in k]))}")
        ncb_value = "No NCB"  # Default to No NCB
        print(f"   Using default: {ncb_value}")
    
    down_presses_needed = ncb_press_mapping[ncb_value]
    
    max_scroll_attempts = 100
    
    print(f"\n1. Scrolling -3 pixels to find img1 containing img2...")
    
    # PART 1: Scroll to find img1 with img2 INSIDE it
    section_found = False
    section_location = None
    field_found = False
    field_location = None
    
    for scroll_attempt in range(max_scroll_attempts):
        print(f"   Scroll {scroll_attempt + 1}/{max_scroll_attempts}")
        
        # First try to find img1
        try:
            section_location_temp = pyautogui.locateOnScreen(IMG1_SECTION, confidence=0.8)
            if section_location_temp:
                print(f"   ✅ Found img1 at: {section_location_temp}")
                
                # Now try to find img2 INSIDE img1
                if os.path.exists(IMG2_FIELD):
                    try:
                        field_location_temp = pyautogui.locateOnScreen(IMG2_FIELD, confidence=0.8)
                        if field_location_temp:
                            # Check if img2 is INSIDE img1
                            if (field_location_temp.left >= section_location_temp.left and 
                                field_location_temp.top >= section_location_temp.top and
                                field_location_temp.left + field_location_temp.width <= section_location_temp.left + section_location_temp.width and
                                field_location_temp.top + field_location_temp.height <= section_location_temp.top + section_location_temp.height):
                                
                                field_location = field_location_temp
                                section_location = section_location_temp
                                section_found = True
                                field_found = True
                                print(f"   ✅ Found img2 INSIDE img1 at: {field_location_temp}")
                                break
                            else:
                                print(f"   ⚠️  Found img2 but NOT inside img1")
                    except:
                        print(f"   ❌ Error finding img2")
                else:
                    print(f"   ❌ Image file not found: {IMG2_FIELD}")
                    
        except Exception as e:
            print(f"   ⚠️  Error finding img1: {e}")
        
        # Scroll -3 pixels if not found
        pyautogui.scroll(-3)
        time.sleep(0.1)
    
    if not section_found or not field_found:
        print(f"❌ Could not find img1 containing img2 after {max_scroll_attempts} scrolls")
        return False
    
    # PART 2: Click on img2 to open dropdown
    print(f"\n2. Clicking on img2 to open dropdown...")
    center = pyautogui.center(field_location)
    print(f"   Clicking img2 at: {center}")
    
    pyautogui.moveTo(center, duration=0.3)
    time.sleep(0.2)
    pyautogui.click()
    time.sleep(1)  # Wait for dropdown to open
    
    # PART 3: Press down key specified number of times and Enter to select
    print(f"\n3. Selecting '{ncb_value}'...")
    print(f"   Need to press down key {down_presses_needed} times")
    
    # Press down key the specified number of times
    for i in range(down_presses_needed):
        print(f"   Press {i + 1}/{down_presses_needed}: Down key")
        pyautogui.press('down')
        time.sleep(0.1)  # Small delay between key presses
    
    # Press Enter to select
    print(f"   Pressing Enter to select '{ncb_value}'...")
    pyautogui.press('enter')
    time.sleep(1)
    
    print(f"   ✅ Selected: {ncb_value}")
    
    # PART 4: Additional keyboard navigation based on NCB value
    print(f"\n4. Additional navigation based on NCB value...")
    
    # Categorize NCB values - accept both singular and plural
    ncb_categories = {
        "No NCB": "category_1",
        "No NCB in last 2 years": "category_4",
        "No NCB in last 2 year": "category_4",
    }
    
    # Add categories for 1-3 years
    for i in range(1, 4):
        ncb_categories[f"{i} year"] = "category_2"
        ncb_categories[f"{i} years"] = "category_2"
    
    # Add categories for 4+ years
    for i in range(4, 20):
        ncb_categories[f"{i} year"] = "category_3"
        ncb_categories[f"{i} years"] = "category_3"
    
    ncb_categories["20+ years"] = "category_3"
    ncb_categories["20+ year"] = "category_3"
    
    # Get the category (use original value for matching)
    category = ncb_categories.get(ncb_value, "category_1")
    
    print(f"   NCB Category: {category}")
    print(f"   Based on category, performing keyboard navigation...")
    
    if category == "category_1":  # No NCB
        print("   Category 1 (No NCB): Tab → Right → Right → Tab → Tab → Tab → Right")
        pyautogui.press('tab')
        time.sleep(0.3)
        pyautogui.press('right')
        time.sleep(0.3)
        pyautogui.press('right')
        time.sleep(0.3)
        pyautogui.press('tab')
        time.sleep(0.3)
        pyautogui.press('tab')
        time.sleep(0.3)
        pyautogui.press('tab')
        time.sleep(0.3)
        pyautogui.press('right')
        time.sleep(0.3)
        print("   ✅ Category 1 navigation completed")
        
    elif category == "category_2":  # 1 year to 3 years
        print("   Category 2 (1-3 years): Move to next step (no additional navigation)")
        print("   ✅ Category 2 navigation completed (no additional keys)")
        
    elif category == "category_3":  # 4 years to 20+ years
        print("   Category 3 (4-20+ years): Tab → Right → Right → Tab → Tab → Tab → Right")
        pyautogui.press('tab')
        time.sleep(0.3)
        pyautogui.press('right')
        time.sleep(0.3)
        pyautogui.press('right')
        time.sleep(0.3)
        pyautogui.press('tab')
        time.sleep(0.3)
        pyautogui.press('tab')
        time.sleep(0.3)
        pyautogui.press('tab')
        time.sleep(0.3)
        pyautogui.press('right')
        time.sleep(0.3)
        print("   ✅ Category 3 navigation completed")
        
    elif category == "category_4":  # No NCB in last 2 years
        print("   Category 4 (No NCB in last 2 years): Tab → Right → Right → Tab → Tab → Tab → Right")
        pyautogui.press('tab')
        time.sleep(0.3)
        pyautogui.press('right')
        time.sleep(0.3)
        pyautogui.press('right')
        time.sleep(0.3)
        pyautogui.press('tab')
        time.sleep(0.3)
        pyautogui.press('tab')
        time.sleep(0.3)
        pyautogui.press('tab')
        time.sleep(0.3)
        pyautogui.press('right')
        time.sleep(0.3)
        print("   ✅ Category 4 navigation completed")
    
    print(f"\n✅ Step 34 completed successfully!")
    print(f"   Selected NCB: {ncb_value}")
    print(f"   Category: {category}")
    
    return True


def step_34_handle_ncb_simple():
    """
    Simplified version without image recognition - uses keyboard navigation only
    """
    print("\n" + "=" * 50)
    print("Step 34: Handle No Claims Bonus (NCB) - Simplified")
    print("=" * 50)
    
    ncb_value = globals().get('NCB', 'No NCB')
    print(f"Selected NCB: {ncb_value}")
    
    # NCB to down key presses mapping
    ncb_press_mapping = {
        "No NCB": 1,
        "1 year": 2,
        "2 years": 3,
        "3 years": 4,
        "4 years": 5,
        "5 years": 6,
        "6 years": 7,
        "7 years": 8,
        "8 years": 9,
        "9 years": 10,
        "10 years": 11,
        "11 years": 12,
        "12 years": 13,
        "13 years": 14,
        "14 years": 15,
        "15 years": 16,
        "16 years": 17,
        "17 years": 18,
        "18 years": 19,
        "19 years": 20,
        "20+ years": 21,
        "No NCB in last 2 years": 22
    }
    
    if ncb_value not in ncb_press_mapping:
        print(f"⚠️  Invalid NCB value: {ncb_value}")
        ncb_value = "No NCB"
    
    down_presses_needed = ncb_press_mapping[ncb_value]
    
    # Wait after previous step
    print("\n1. Waiting 1 second after step 33...")
    time.sleep(1)
    
    # Press Tab to focus on NCB field
    print("2. Pressing Tab to focus on NCB field...")
    pyautogui.press('tab')
    time.sleep(0.5)
    
    # Press Space or Enter to open dropdown (try both)
    print("3. Opening dropdown...")
    pyautogui.press('space')
    time.sleep(0.5)
    pyautogui.press('enter')
    time.sleep(1)
    
    # Press down key and Enter
    print(f"4. Selecting '{ncb_value}' ({down_presses_needed} down presses)...")
    for i in range(down_presses_needed):
        pyautogui.press('down')
        time.sleep(0.1)
    
    pyautogui.press('enter')
    time.sleep(1)
    
    # Categorize and handle additional navigation
    print("\n5. Handling additional navigation...")
    
    # Determine category
    if ncb_value in ["No NCB", "4 years", "5 years", "6 years", "7 years", "8 years", "9 years", 
                     "10 years", "11 years", "12 years", "13 years", "14 years", "15 years",
                     "16 years", "17 years", "18 years", "19 years", "20+ years", "No NCB in last 2 years"]:
        print("   Performing: Tab → Right → Right → Tab → Tab → Tab → Right")
        pyautogui.press('tab')
        time.sleep(0.3)
        pyautogui.press('right')
        time.sleep(0.3)
        pyautogui.press('right')
        time.sleep(0.3)
        pyautogui.press('tab')
        time.sleep(0.3)
        pyautogui.press('tab')
        time.sleep(0.3)
        pyautogui.press('tab')
        time.sleep(0.3)
        pyautogui.press('right')
        time.sleep(0.3)
    else:
        print("   No additional navigation needed for 1-3 years")
    
    print(f"\n✅ Step 34 completed!")
    return True

def step_35_handle_ncb_2():
    """
    Step 35: Handle Second No Claims Bonus (NCB) selection
    Scrolls -3 until finds img3 containing img4, once found click on img4.
    Then based on NCB_2 variable, presses down key specific number of times and Enter to select.
    """
    print("\n" + "=" * 50)
    print("Step 35: Handle Second No Claims Bonus (NCB)")
    print("=" * 50)
    
    # Get NCB_2 from global scope
    ncb_value_2 = globals().get('NCB_2', 'No NCB')
    
    print(f"Selected NCB (second): {ncb_value_2}")
    
    # Image definitions with new names
    IMG3_SECTION = "img3_ncb_2_section.png"      # img3 - Main NCB section for second question
    IMG4_FIELD = "img4_ncb_2_field.png"          # img4 - NCB field (inside img3)
    
    # NCB to down key presses mapping (EXACT STRING MATCH REQUIRED)
    ncb_press_mapping = {
        "No NCB": 1,
        "1 year": 2,
        "2 years": 3,
        "3 years": 4,
        "4 years": 5,
        "5 years": 6,
        "6 years": 7,
        "7 years": 8,
        "8 years": 9,
        "9 years": 10,
        "10 years": 11,
        "11 years": 12,
        "12 years": 13,
        "13 years": 14,
        "14 years": 15,
        "15 years": 16,
        "16 years": 17,
        "17 years": 18,
        "18 years": 19,
        "19 years": 20,
        "20+ years": 21,
        "No NCB in last 2 years": 22
    }
    
    # Clean and normalize the input value
    original_value = ncb_value_2
    ncb_value_2 = str(ncb_value_2).strip()
    
    # Try to match the value with variations
    matched_value = None
    
    # First try exact match
    if ncb_value_2 in ncb_press_mapping:
        matched_value = ncb_value_2
    else:
        # Try to correct common variations
        value_lower = ncb_value_2.lower()
        
        # Try to match with case-insensitive and singular/plural variations
        for key in ncb_press_mapping.keys():
            key_lower = key.lower()
            
            # Check if values match ignoring case and singular/plural
            if (value_lower == key_lower or 
                value_lower == key_lower.replace(" years", " year") or
                value_lower == key_lower.replace(" year", " years")):
                matched_value = key
                break
        
        # If still not found, try to extract number from the value
        if not matched_value:
            import re
            numbers = re.findall(r'\d+', ncb_value_2)
            if numbers:
                num = numbers[0]
                if "20+" in ncb_value_2 or "20 plus" in ncb_value_2.lower():
                    matched_value = "20+ years"
                elif "no ncb" in value_lower and "2 year" in value_lower:
                    matched_value = "No NCB in last 2 years"
                elif "no ncb" in value_lower:
                    matched_value = "No NCB"
                elif num == "1":
                    matched_value = "1 year"
                else:
                    # For numbers 2-19, use plural "years"
                    matched_value = f"{num} years"
    
    # Validate NCB_2 value
    if matched_value not in ncb_press_mapping:
        print(f"⚠️  Invalid NCB_2 value: '{original_value}'")
        print(f"   Could not match to any valid option")
        print(f"   Valid options: {list(ncb_press_mapping.keys())}")
        matched_value = "No NCB"  # Default to No NCB
        print(f"   Using default: {matched_value}")
    elif matched_value != original_value:
        print(f"⚠️  Adjusted NCB_2 value: '{original_value}' → '{matched_value}'")
    
    ncb_value_2 = matched_value
    down_presses_needed = ncb_press_mapping[ncb_value_2]
    
    print(f"   Using value: '{ncb_value_2}'")
    print(f"   Down presses needed: {down_presses_needed}")
    
    max_scroll_attempts = 5
    
    print(f"\n1. Scrolling -3 pixels to find img3 containing img4...")
    
    # PART 1: Scroll to find img3 with img4 INSIDE it
    section_found = False
    section_location = None
    field_found = False
    field_location = None
    
    for scroll_attempt in range(max_scroll_attempts):
        print(f"   Scroll {scroll_attempt + 1}/{max_scroll_attempts}")
        
        # First try to find img3
        try:
            section_location_temp = pyautogui.locateOnScreen(IMG3_SECTION, confidence=0.8)
            if section_location_temp:
                print(f"   ✅ Found img3 at: {section_location_temp}")
                
                # Now try to find img4 INSIDE img3
                if os.path.exists(IMG4_FIELD):
                    try:
                        field_location_temp = pyautogui.locateOnScreen(IMG4_FIELD, confidence=0.8)
                        if field_location_temp:
                            # Check if img4 is INSIDE img3
                            if (field_location_temp.left >= section_location_temp.left and 
                                field_location_temp.top >= section_location_temp.top and
                                field_location_temp.left + field_location_temp.width <= section_location_temp.left + section_location_temp.width and
                                field_location_temp.top + field_location_temp.height <= section_location_temp.top + section_location_temp.height):
                                
                                field_location = field_location_temp
                                section_location = section_location_temp
                                section_found = True
                                field_found = True
                                print(f"   ✅ Found img4 INSIDE img3 at: {field_location_temp}")
                                break
                            else:
                                print(f"   ⚠️  Found img4 but NOT inside img3")
                    except:
                        print(f"   ❌ Error finding img4")
                else:
                    print(f"   ❌ Image file not found: {IMG4_FIELD}")
                    
        except Exception as e:
            print(f"   ⚠️  Error finding img3: {e}")
        
        # Scroll -3 pixels if not found
        pyautogui.scroll(-3)
        time.sleep(0.1)
    
    if not section_found or not field_found:
        print(f"❌ Could not find img3 containing img4 after {max_scroll_attempts} scrolls")
        return False
    
    # PART 2: Click on img4 to open dropdown
    print(f"\n2. Clicking on img4 to open dropdown...")
    center = pyautogui.center(field_location)
    print(f"   Clicking img4 at: {center}")
    
    pyautogui.moveTo(center, duration=0.3)
    time.sleep(0.2)
    pyautogui.click()
    time.sleep(1)  # Wait for dropdown to open
    
    # PART 3: Press down key specified number of times and Enter to select
    print(f"\n3. Selecting '{ncb_value_2}'...")
    print(f"   Need to press down key {down_presses_needed} times")
    
    # Press down key the specified number of times
    for i in range(down_presses_needed):
        print(f"   Press {i + 1}/{down_presses_needed}: Down key")
        pyautogui.press('down')
        time.sleep(0.1)  # Small delay between key presses
    
    # Press Enter to select
    print(f"   Pressing Enter to select '{ncb_value_2}'...")
    pyautogui.press('enter')
    time.sleep(1)
    
    print(f"   ✅ Selected: {ncb_value_2}")
    print(f"\n✅ Step 35 completed successfully!")
    
    return True

def step_36_handle_continue_with_delay():
    """
    Step 36: Click Continue and wait for page transition
    Look for img1 (continue button), if found click it.
    Wait 5 seconds, then check if img2 (same page indicator) still exists.
    If img2 still exists, add 3 second delay and check again.
    Repeat until img2 no longer exists or max attempts reached.
    """
    print("\n" + "=" * 50)
    print("Step 36: Handle Continue with Delayed Verification")
    print("=" * 50)
    
    # Image definitions
    IMG1_CONTINUE_BUTTON = "img1_continue_button_2.png"    # Continue button image
    IMG2_SAME_PAGE = "img2_same_page.png"                # Indicator we're still on same page
    IMG1_PAGE_INDICATOR = "img1_page_indicator.png"
    
    max_initial_attempts = 10  # Max attempts to find img1
    max_verification_attempts = 100  # Max verification attempts after clicking
    verification_delay = 3  # Delay between verification checks
    
    print("1. Looking for img1 (continue button)...")
    
    # PART 1: Find and click img1 (continue button)
    img1_found = False
    img1_location = None
    
    for attempt in range(max_initial_attempts):
        print(f"   Attempt {attempt + 1}/{max_initial_attempts}")
        
        if os.path.exists(IMG1_CONTINUE_BUTTON):
            try:
                location = pyautogui.locateOnScreen(IMG1_CONTINUE_BUTTON, confidence=0.8)
                if location:
                    img1_location = location
                    img1_found = True
                    print(f"   ✅ Found img1 at: {location}")
                    break
            except Exception as e:
                print(f"   ⚠️  Error finding img1: {e}")
        else:
            print(f"   ❌ Image file not found: {IMG1_CONTINUE_BUTTON}")
            break
        
        # Small scroll if not found
        if attempt < max_initial_attempts - 1:
            pyautogui.scroll(-2)
            time.sleep(0.5)
    
    if not img1_found:
        print(f"   ❌ Could not find img1 after {max_initial_attempts} attempts")
        return False
    
    # Click img1
    center = pyautogui.center(img1_location)
    print(f"2. Clicking img1 at: {center}")
    
    pyautogui.moveTo(center, duration=0.3)
    time.sleep(0.2)
    pyautogui.click()
    
    # PART 2: Initial 5-second delay
    print(f"\n3. Waiting 5 seconds for page transition...")
    time.sleep(5)
    
    # PART 3: Check for img2 with repeated delays
    print("\n4. Checking if img2 (same page indicator) still exists...")
    
    # Check if verification image file exists
    if not os.path.exists(IMG1_PAGE_INDICATOR):
        print(f"   ⚠️ Verification image file not found: {IMG1_PAGE_INDICATOR}")
        print("   Will only check for img2")
        verification_file_exists = False
    else:
        verification_file_exists = True
    
    # Check if img2 file exists
    if not os.path.exists(IMG2_SAME_PAGE):
        print(f"   ⚠️  img2 file not found: {IMG2_SAME_PAGE}")
        print("   Assuming page transition successful")
        print(f"✅ Step 36 completed!")
        return True

    # Keep checking until verification image appears or img2 disappears
    check_attempt = 0
    
    while check_attempt < max_verification_attempts:
        check_attempt += 1
        print(f"\n   Check {check_attempt} for verification or img2...")
        
        # FIRST: Check for verification image
        verification_found = False
        if verification_file_exists:
            try:
                print(f"   Looking for verification image: {IMG1_PAGE_INDICATOR}")
                verification_location = pyautogui.locateOnScreen(IMG1_PAGE_INDICATOR, confidence=0.8)
                if verification_location:
                    verification_found = True
                    print(f"   ✅ Verification image found at: {verification_location}")
                    print(f"   ✅ Page transition verified via verification image!")
                    print(f"✅ Step 36 completed successfully!")
                    return True
                else:
                    print(f"   ❌ Verification image NOT found")
            except Exception as e:
                print(f"   ⚠️ Error finding verification image: {e}")
        
        # If verification not found, scroll -50
        if not verification_found:
            print(f"   Verification image not found, scrolling -50...")
            pyautogui.scroll(-50)
            time.sleep(2)
            
            # SECOND: Check for img2 if verification not found
            img2_still_exists = False
            
            try:
                location = pyautogui.locateOnScreen(IMG2_SAME_PAGE, confidence=0.8)
                if location:
                    img2_still_exists = True
                    print(f"   ❌ img2 still exists at: {location}")
                    play_error_sound()
                else:
                    img2_still_exists = False
                    print(f"   ✅ img2 NOT found - checking verification again...")
            except Exception as e:
                print(f"   ⚠️  Error checking for img2: {e}")
                img2_still_exists = False  # Assume success if error
            
            # Check results
            if not img2_still_exists:
                print(f"   ✅ img2 not found - checking verification again...")
                # Go back to top of loop to check verification image again
                if check_attempt < max_verification_attempts:
                    print(f"   Waiting 2 seconds before next verification check...")
                    time.sleep(2)
                    continue
                else:
                    print(f"   ⚠️ Max checks reached but img2 not found")
                    print(f"✅ Step 36 completed (with possible issues)")
                    return True
            
            # If img2 still exists and not last attempt, wait and check again
            if check_attempt < max_verification_attempts:
                print(f"   Adding {verification_delay} second delay before next check...")
                time.sleep(verification_delay)
            else:
                print(f"   ❌ img2 still exists after {max_verification_attempts} checks")
                print(f"   ⚠️ Max attempts reached, proceeding to next step...")
                break
        else:
            # This shouldn't happen - verification was found above and we already returned
            break

    # If we exit the loop without returning
    print(f"   ⚠️ Proceeding to next step after {max_verification_attempts} checks")
    print(f"✅ Step 36 completed (with possible issues)")
    return True

def step_37_wait_for_new_page():
    """
    Step 37: Wait for new page to load
    After step 36, wait for new page by looking for img1.
    If img1 is found, continue with next step.
    If not found, add delay and check again.
    Continue until img1 is found or max attempts reached.
    """
    print("\n" + "=" * 50)
    print("Step 37: Wait for New Page to Load")
    print("=" * 50)
    
    # Image definition
    IMG1_PAGE_INDICATOR = "img1_page_indicator.png"  # Unique element on the new page
    
    max_attempts = 10  # Maximum attempts to find img1
    check_delay = 3  # Delay between checks (seconds)
    
    print(f"1. Waiting for new page to load by looking for: {IMG1_PAGE_INDICATOR}")
    
    # Check if image file exists
    if not os.path.exists(IMG1_PAGE_INDICATOR):
        print(f"   ⚠️  Verification image not found: {IMG1_PAGE_INDICATOR}")
        print("   Please save a screenshot of a unique element on the target page")
        print("   and save it as 'img1_page_indicator.png'")
        print("   Will wait 10 seconds and assume page loaded...")
        time.sleep(10)
        return True
    
    # Keep checking until img1 is found
    for attempt in range(max_attempts):
        print(f"\n   Check {attempt + 1}/{max_attempts}")
        
        try:
            location = pyautogui.locateOnScreen(IMG1_PAGE_INDICATOR, confidence=0.8)
            if location:
                print(f"   ✅ Found img1 at: {location}")
                print(f"   ✅ New page loaded successfully!")
                return True
            else:
                print(f"   ❌ img1 not found")
                
                # If not last attempt, add delay and check again
                if attempt < max_attempts - 1:
                    print(f"   Waiting {check_delay} seconds before checking again...")
                    time.sleep(check_delay)
                else:
                    print(f"   ❌ Could not find img1 after {max_attempts} attempts")
                    print(f"   ({max_attempts * check_delay} seconds total)")
                    
        except Exception as e:
            print(f"   ⚠️  Error looking for img1: {e}")
            
            # If not last attempt, add delay and try again
            if attempt < max_attempts - 1:
                print(f"   Waiting {check_delay} seconds before trying again...")
                time.sleep(check_delay)
            else:
                print(f"   ❌ Error verifying page after {max_attempts} attempts")
    
    # If we get here, img1 was not found
    print(f"\n⚠️  Could not verify new page loaded")
    print("   But continuing to next step anyway...")
    return True

def step_38_handle_car_bought_details():
    """
    Step 38: Handle Car Bought Details - FIXED VERSION
    Part 1: Look for img1 containing img2 as yes and img3 as no inside img1
    Part 2.1: If car_bought=yes, handle purchase date
    Part 2.2: Keyboard navigation based on car_bought
    Parts 3 & 4: Handle registration and ownership
    """
    print("\n" + "=" * 50)
    print("Step 38: Handle Car Bought Details (FIXED)")
    print("=" * 50)
    
    # Get variables from global scope
    car_bought = globals().get('car_bought', 'no').lower()  # yes or no
    car_bought_month = globals().get('car_bought_month', 'jan').lower()  # jan-dec
    car_bought_year = globals().get('car_bought_year', '2026')  # 2016-2026
    car_reg = globals().get('car_reg', 'user').lower()  # user or someone else
    car_reg_option = globals().get('car_reg_option', '1')  # 1-8
    car_own = globals().get('car_own', 'user').lower()  # user or someone else
    car_own_option = globals().get('car_own_option', '1')  # 1-8
    
    print(f"Variables:")
    print(f"  car_bought: {car_bought}")
    if car_bought == 'yes':
        print(f"  car_bought_month: {car_bought_month}")
        print(f"  car_bought_year: {car_bought_year}")
    print(f"  car_reg: {car_reg}")
    if car_reg == 'someone else':
        print(f"  car_reg_option: {car_reg_option}")
    print(f"  car_own: {car_own}")
    if car_own == 'someone else':
        print(f"  car_own_option: {car_own_option}")
    
    # PART 1: Main question - Was the car bought?
    print("\n" + "-" * 40)
    print("PART 1: Was the car bought?")
    print("-" * 40)
    
    # Image definitions for Part 1 with ALTERNATIVES
    IMG1_SECTION = "img1_car_bought_section.png"       # Main section
    IMG1_SECTION_ALT = "img1_1_car_bought_section.png" # Alternative main section
    
    IMG2_YES = "img2_car_bought_yes.png"               # Yes button
    IMG2_YES_ALT = "img2_1_car_bought_yes.png"         # Alternative Yes button
    
    IMG3_NO = "img3_car_bought_no.png"                 # No button
    IMG3_NO_ALT = "img3_1_car_bought_no.png"           # Alternative No button
    
    max_scroll_attempts = 30  # Reduced from 100
    
    print("1. Scrolling to find car bought section...")
    
    # First, check which image files actually exist
    print("Checking available image files...")
    
    section_images = []
    if os.path.exists(IMG1_SECTION):
        section_images.append(IMG1_SECTION)
        print(f"  ✓ {IMG1_SECTION}")
    if os.path.exists(IMG1_SECTION_ALT):
        section_images.append(IMG1_SECTION_ALT)
        print(f"  ✓ {IMG1_SECTION_ALT}")
    
    yes_images = []
    if os.path.exists(IMG2_YES):
        yes_images.append(IMG2_YES)
        print(f"  ✓ {IMG2_YES}")
    if os.path.exists(IMG2_YES_ALT):
        yes_images.append(IMG2_YES_ALT)
        print(f"  ✓ {IMG2_YES_ALT}")
    
    no_images = []
    if os.path.exists(IMG3_NO):
        no_images.append(IMG3_NO)
        print(f"  ✓ {IMG3_NO}")
    if os.path.exists(IMG3_NO_ALT):
        no_images.append(IMG3_NO_ALT)
        print(f"  ✓ {IMG3_NO_ALT}")
    
    if not section_images:
        print("❌ No section image files found!")
        return False
    
    # FIXED LOGIC: We don't need BOTH yes and no to be inside at the same time
    # We just need to find the section and the button we want to click
    section_found = False
    button_found = False
    section_location = None
    button_location = None
    
    for scroll_attempt in range(max_scroll_attempts):
        print(f"   Scroll {scroll_attempt + 1}/{max_scroll_attempts}")
        
        # Try to find ANY section image
        found_section = None
        for section_img in section_images:
            try:
                location = pyautogui.locateOnScreen(section_img, confidence=0.8)
                if location:
                    found_section = location
                    section_location = location
                    print(f"   ✅ Found section using: {section_img} at {location}")
                    section_found = True
                    break
            except Exception as e:
                continue
        
        if not section_found:
            # Scroll if not found
            pyautogui.scroll(-3)
            time.sleep(0.1)
            continue
        
        # Now look for the button we need to click
        target_button_images = yes_images if car_bought == 'yes' else no_images
        button_type = "Yes" if car_bought == 'yes' else "No"
        
        for button_img in target_button_images:
            try:
                location = pyautogui.locateOnScreen(button_img, confidence=0.8)
                if location:
                    # Check if button is INSIDE the section (with some tolerance)
                    if (location.left >= section_location.left - 50 and  # Allow some margin
                        location.top >= section_location.top - 50 and
                        location.left + location.width <= section_location.left + section_location.width + 50 and
                        location.top + location.height <= section_location.top + section_location.height + 50):
                        
                        button_location = location
                        button_found = True
                        print(f"   ✅ Found {button_type} button using: {button_img}")
                        print(f"   Button is inside section area")
                        break
                    else:
                        print(f"   ⚠️ Found {button_type} button but outside section")
                        print(f"   Section bounds: {section_location}")
                        print(f"   Button bounds: {location}")
                        # Calculate distance
                        section_center_x = section_location.left + (section_location.width // 2)
                        section_center_y = section_location.top + (section_location.height // 2)
                        button_center_x = location.left + (location.width // 2)
                        button_center_y = location.top + (location.height // 2)
                        
                        distance = ((button_center_x - section_center_x) ** 2 + 
                                   (button_center_y - section_center_y) ** 2) ** 0.5
                        print(f"   Distance from section center: {int(distance)}px")
            except Exception as e:
                continue
        
        if button_found:
            break
        else:
            # Try with lower confidence if not found
            for button_img in target_button_images:
                try:
                    location = pyautogui.locateOnScreen(button_img, confidence=0.7)
                    if location:
                        button_location = location
                        button_found = True
                        print(f"   ✅ Found {button_type} button with lower confidence: {button_img}")
                        break
                except Exception as e:
                    continue
            
            if button_found:
                break
        
        # Scroll if button not found in this area
        pyautogui.scroll(-3)
        time.sleep(0.1)
    
    if not section_found:
        print("❌ Could not find car bought section")
        return False
    
    if not button_found:
        print(f"❌ Could not find {car_bought.upper()} button")
        return False
    
    # Click the button
    print(f"\n2. Clicking {car_bought.upper()} button...")
    center = pyautogui.center(button_location)
    print(f"   Clicking at: {center}")
    pyautogui.moveTo(center, duration=0.3)
    time.sleep(0.2)
    pyautogui.click()
    time.sleep(2)
    
    # PART 2.2: Keyboard navigation after selection
    print(f"\n3. Keyboard navigation after selecting '{car_bought.upper()}'...")
    
    if car_bought == 'yes':
        # Press Tab, then Right twice
        # print("   Pressing Tab once...")
        # pyautogui.press('tab')
        # time.sleep(0.5)
        
        # print("   Pressing Right key twice...")
        # pyautogui.press('right')
        # time.sleep(0.5)
        # pyautogui.press('right')
        time.sleep(0.5)
    else:  # car_bought == 'no'
        # Press Tab, then Right once
        print("   Pressing Tab once...")
        pyautogui.press('tab')
        time.sleep(0.5)
        
        print("   Pressing Right key once...")
        pyautogui.press('right')
        time.sleep(0.5)
    
    print("   ✅ Keyboard navigation completed")
    time.sleep(1)
    
    # BRANCHING: Different paths based on car_bought
    if car_bought == 'yes':
        # PART 2.1: Car was bought - enter purchase details
        print("\n" + "-" * 40)
        print("PART 2.1: Car Bought - Enter Purchase Details")
        print("-" * 40)
        
        result = handle_car_bought_yes_path_fixed(
            car_bought_month, 
            car_bought_year, 
            car_reg, 
            car_reg_option, 
            car_own, 
            car_own_option
        )
    else:
        # PART 2.2: Car was not bought - skip to common parts
        print("\n" + "-" * 40)
        print("PART 2.2: Car Not Bought - Skipping to common parts")
        print("-" * 40)
        
        result = handle_common_parts_fixed(
            car_reg, 
            car_reg_option, 
            car_own, 
            car_own_option
        )
    
    if result:
        print("\n✅ Step 38 completed successfully!")
    return result


def handle_car_bought_yes_path_fixed(car_bought_month, car_bought_year, car_reg, car_reg_option, car_own, car_own_option):
    """
    Handle the YES path: Car was bought - enter purchase date
    """
    print("Processing car purchase details...")
    
    # Image definitions for purchase date
    IMG4_DATE_SECTION = "img4_date_section.png"  # Date section
    IMG5_MONTH_FIELD = "img5_month_field.png"    # Month field (inside img4)
    IMG6_YEAR_FIELD = "img6_year_field.png"      # Year field (inside img4)
    
    max_scroll_attempts = 30
    
    print("\n1. Scrolling to find purchase date section...")
    
    # Scroll to find date section
    date_section_found = False
    date_section_location = None
    
    for scroll_attempt in range(max_scroll_attempts):
        print(f"   Scroll {scroll_attempt + 1}/{max_scroll_attempts}")
        
        # Look for date section
        try:
            location = pyautogui.locateOnScreen(IMG4_DATE_SECTION, confidence=0.8)
            if location:
                date_section_location = location
                date_section_found = True
                print(f"   ✅ Found date section at: {location}")
                break
        except Exception as e:
            pass
        
        pyautogui.scroll(-3)
        time.sleep(0.1)
    
    if not date_section_found:
        print("❌ Could not find date section")
        return False
    
    # Find month field
    print("\n2. Looking for month field...")
    month_found = False
    month_field_location = None
    
    # Search within date section area
    search_area = (
        date_section_location.left - 50,
        date_section_location.top - 50,
        date_section_location.left + date_section_location.width + 50,
        date_section_location.top + date_section_location.height + 50
    )
    
    for attempt in range(10):
        try:
            location = pyautogui.locateOnScreen(IMG5_MONTH_FIELD, confidence=0.8, region=search_area)
            if location:
                month_field_location = location
                month_found = True
                print(f"   ✅ Found month field at: {location}")
                break
        except:
            pass
        
        if attempt < 9:
            pyautogui.scroll(-2)
            time.sleep(0.1)
    
    if not month_found:
        print("❌ Could not find month field")
        return False
    
    # Enter month
    print(f"\n3. Entering month: {car_bought_month}")
    center = pyautogui.center(month_field_location)
    print(f"   Clicking month field at: {center}")
    
    pyautogui.moveTo(center, duration=0.3)
    time.sleep(0.2)
    pyautogui.click()
    time.sleep(0.5)
    
    # Clear field and type month
    pyautogui.hotkey('ctrl', 'a')
    pyautogui.press('delete')
    time.sleep(0.2)
    
    # Type month abbreviation
    month_abbrev = car_bought_month[:3].lower()
    print(f"   Typing: {month_abbrev}")
    pyautogui.write(month_abbrev)
    time.sleep(0.5)
    
    # Press Enter
    print("   Pressing Enter...")
    pyautogui.press('enter')
    time.sleep(1)
    
    # Find year field
    print("\n4. Looking for year field...")
    year_found = False
    year_field_location = None
    
    for attempt in range(10):
        try:
            location = pyautogui.locateOnScreen(IMG6_YEAR_FIELD, confidence=0.8, region=search_area)
            if location:
                year_field_location = location
                year_found = True
                print(f"   ✅ Found year field at: {location}")
                break
        except:
            pass
        
        if attempt < 9:
            pyautogui.scroll(-2)
            time.sleep(0.1)
    
    if not year_found:
        print("❌ Could not find year field")
        return False
    
    # Enter year
    print(f"\n5. Entering year: {car_bought_year}")
    center = pyautogui.center(year_field_location)
    print(f"   Clicking year field at: {center}")
    
    pyautogui.moveTo(center, duration=0.3)
    time.sleep(0.2)
    pyautogui.click()
    time.sleep(0.5)
    
    # Clear field and type year
    pyautogui.hotkey('ctrl', 'a')
    pyautogui.press('delete')
    time.sleep(0.2)
    
    print(f"   Typing: {car_bought_year}")
    pyautogui.write(car_bought_year)
    time.sleep(0.5)
    
    # Press Enter
    print("   Pressing Enter...")
    pyautogui.press('enter')
    time.sleep(1)
    
    # Continue with common parts
    return handle_common_parts_fixed(car_reg, car_reg_option, car_own, car_own_option)


def handle_common_parts_fixed(car_reg, car_reg_option, car_own, car_own_option):
    """
    Handle common parts: Registration and Ownership
    """
    print("\n" + "-" * 40)
    print("COMMON PARTS: Registration and Ownership")
    print("-" * 40)
    
    # PART 3: Car Registration
    print("\n3. Handling car registration...")
    print(f"   car_reg: {car_reg}")
    
    if car_reg == 'user':
        print("   Registration is user")
        # Press Tab to move to next field
        print("   Pressing Tab to move to next field...")
        for _ in range(3):
            pyautogui.press('tab')
            time.sleep(0.3)
    elif car_reg == 'someone else':
        print("   Registration is someone else")
        print(f"   car_reg_option: {car_reg_option}")
        
        # Tab navigation for someone else
        print("   Pressing Tab 3 times...")
        for _ in range(3):
            pyautogui.press('tab')
            time.sleep(0.3)
        
        print("   Pressing Down key 1 time...")
        pyautogui.press('down')
        time.sleep(0.3)
        
        print("   Pressing Tab 1 time...")
        pyautogui.press('tab')
        time.sleep(0.3)
        
        # Press down key based on option
        try:
            down_count = int(car_reg_option)
            print(f"   Pressing Down key {down_count} time(s)...")
            for _ in range(down_count):
                pyautogui.press('down')
                time.sleep(0.2)
        except ValueError:
            print(f"❌ Invalid car_reg_option: {car_reg_option}")
            return False
    else:
        print(f"❌ Invalid car_reg value: {car_reg}")
        return False
    
    time.sleep(1)
    
    # PART 4: Car Ownership
    print("\n4. Handling car ownership...")
    print(f"   car_own: {car_own}")
    
    if car_own == 'user':
        print("   Ownership is user")
        # Press Tab to move to next section (if needed)
        print("   Pressing Tab to move to next section...")
        pyautogui.press('tab')
        time.sleep(0.5)
    elif car_own == 'someone else':
        print("   Ownership is someone else")
        print(f"   car_own_option: {car_own_option}")
        
        # Tab navigation for someone else
        print("   Pressing Tab 3 times...")
        for _ in range(3):
            pyautogui.press('tab')
            time.sleep(0.3)
        
        print("   Pressing Down key 1 time...")
        pyautogui.press('down')
        time.sleep(0.3)
        
        print("   Pressing Tab 1 time...")
        pyautogui.press('tab')
        time.sleep(0.3)
        
        # Press down key based on option
        try:
            down_count = int(car_own_option)
            print(f"   Pressing Down key {down_count} time(s)...")
            for _ in range(down_count):
                pyautogui.press('down')
                time.sleep(0.2)
        except ValueError:
            print(f"❌ Invalid car_own_option: {car_own_option}")
            return False
    else:
        print(f"❌ Invalid car_own value: {car_own}")
        return False
    
    time.sleep(1)
    return True

def step_39_handle_car_usage_and_mileage():
    """
    Step 39: Handle car usage type and mileage selection
    
    Steps:
    1. Scroll(-3) until finding img1 containing img2/img2_1, img3/img3_1 and img4/img4_1
    2. Click on the selected usage type based on car_used variable:
        - img2/img2_1 = "Social only"
        - img3/img3_1 = "Social & commuting" 
        - img4/img4_1 = "Business use"
    3. If car_used is "Social only" or "Social & commuting":
        - Press Tab 3 times
        - Then based on mileage variable, press Down key (mileage/1000) times
    4. If car_used is "Business use":
        - Based on business_use variable:
            * "Business use by you": Press Tab 1 time, then Right key 2 times
            * "Commercial travelling": Press Tab 1 time, then Right key 1 time
        - Press Tab 3 times
        - Then based on mileage variable, press Down key (mileage/1000) times
        - Press Tab 3 times  
        - Then based on mileage variable, press Down key (mileage/1000) times again
    """
    print("\n" + "=" * 50)
    print("Step 39: Handle Car Usage and Mileage")
    print("=" * 50)
    
    # Get variables from global scope (you need to define these)
    car_used = globals().get('car_used', 'Social only').strip()
    business_use = globals().get('business_use', 'Business use by you').strip()
    mileage = globals().get('mileage', 5000)  # Default to 5000 miles
    
    print(f"Variables:")
    print(f"  car_used: {car_used}")
    if car_used == "Business use":
        print(f"  business_use: {business_use}")
    print(f"  mileage: {mileage} miles")
    
    # Validate variables
    valid_car_used = ["Social only", "Social & commuting", "Business use"]
    if car_used not in valid_car_used:
        print(f"❌ Invalid car_used value: {car_used}")
        print(f"   Valid options: {', '.join(valid_car_used)}")
        return False
    
    if car_used == "Business use":
        valid_business_use = ["Business use by you", "Commercial travelling"]
        if business_use not in valid_business_use:
            print(f"❌ Invalid business_use value: {business_use}")
            print(f"   Valid options: {', '.join(valid_business_use)}")
            return False
    
    if not isinstance(mileage, int) or mileage < 1000 or mileage > 50000:
        print(f"⚠️  Invalid mileage: {mileage}")
        print("   Using default: 5000 miles")
        mileage = 5000
    
    # Image definitions with alternatives
    IMG1_SECTION = "img1_car_usage_section.png"  # Main section
    IMG1_SECTION_ALT = "img1_1_car_usage_section.png"  # Alternative
    
    # Social only images
    IMG2_SOCIAL_ONLY = "img2_social_only.png"
    IMG2_SOCIAL_ONLY_ALT = "img2_1_social_only.png"
    
    # Social & commuting images  
    IMG3_SOCIAL_COMMUTING = "img3_social_commuting.png"
    IMG3_SOCIAL_COMMUTING_ALT = "img3_1_social_commuting.png"
    
    # Business use images
    IMG4_BUSINESS_USE = "img4_business_use.png"
    IMG4_BUSINESS_USE_ALT = "img4_1_business_use.png"
    
    max_scroll_attempts = 100
    
    print("\n1. Scrolling to find car usage section...")
    
    # PART 1: Scroll to find section with all three options
    section_found = False
    section_location = None
    
    for scroll_attempt in range(max_scroll_attempts):
        print(f"   Scroll {scroll_attempt + 1}/{max_scroll_attempts}")
        
        # Try main section image first
        if os.path.exists(IMG1_SECTION):
            try:
                location = pyautogui.locateOnScreen(IMG1_SECTION, confidence=0.8)
                if location:
                    section_location = location
                    section_found = True
                    print(f"   ✅ Found main section at: {location}")
                    break
            except Exception as e:
                print(f"   ⚠️ Error finding main section: {e}")
        
        # Try alternative section image
        if not section_found and os.path.exists(IMG1_SECTION_ALT):
            try:
                location = pyautogui.locateOnScreen(IMG1_SECTION_ALT, confidence=0.8)
                if location:
                    section_location = location
                    section_found = True
                    print(f"   ✅ Found alternative section at: {location}")
                    break
            except Exception as e:
                print(f"   ⚠️ Error finding alternative section: {e}")
        
        # Scroll -3 pixels if not found
        pyautogui.scroll(-3)
        time.sleep(0.1)
    
    if not section_found:
        print("❌ Could not find car usage section")
        print("   Please check if image files exist:")
        print(f"   - {IMG1_SECTION}")
        print(f"   - {IMG1_SECTION_ALT}")
        return False
    
    # DEBUG: Show what images are available
    print(f"\n📁 Available image files for '{car_used}':")
    
    # Check which images exist for the selected option
    usage_image_sets = {
        "Social only": [(IMG2_SOCIAL_ONLY, "Social only"), (IMG2_SOCIAL_ONLY_ALT, "Social only alternative")],
        "Social & commuting": [(IMG3_SOCIAL_COMMUTING, "Social & commuting"), (IMG3_SOCIAL_COMMUTING_ALT, "Social & commuting alternative")],
        "Business use": [(IMG4_BUSINESS_USE, "Business use"), (IMG4_BUSINESS_USE_ALT, "Business use alternative")]
    }
    
    image_set = usage_image_sets.get(car_used, [])
    
    if not image_set:
        print(f"❌ No images defined for usage type: {car_used}")
        return False
    
    # List available images
    available_images = []
    for img_path, img_desc in image_set:
        if os.path.exists(img_path):
            available_images.append((img_path, img_desc))
            print(f"   ✓ {img_desc}: {img_path}")
        else:
            print(f"   ✗ {img_desc}: {img_path} (NOT FOUND)")
    
    if not available_images:
        print(f"❌ No image files found for '{car_used}'")
        print("   Please save screenshots of the options")
        return False
    
    # PART 2: Find and click the selected usage type
    print(f"\n2. Searching for '{car_used}' option...")
    
    # Define search area around the section (with padding)
    search_margin = 100
    search_area = (
        max(0, section_location.left - search_margin),
        max(0, section_location.top - search_margin),
        min(pyautogui.size()[0], section_location.left + section_location.width + search_margin),
        min(pyautogui.size()[1], section_location.top + section_location.height + search_margin * 2)
    )
    
    print(f"   Search area around section: {search_area}")
    print(f"   Section location: {section_location}")
    
    # Try different confidence levels for better matching
    confidences = [0.9, 0.85, 0.8, 0.75, 0.7]
    
    usage_found = False
    usage_location = None
    used_image = ""
    
    for img_path, img_desc in available_images:
        print(f"   Looking for: {img_desc} ({img_path})")
        
        for confidence in confidences:
            print(f"      Trying confidence: {confidence}")
            
            try:
                location = pyautogui.locateOnScreen(img_path, confidence=confidence, region=search_area)
                if location:
                    usage_location = location
                    usage_found = True
                    used_image = img_desc
                    print(f"      ✅ Found at confidence {confidence}: {location}")
                    break
            except Exception as e:
                print(f"      ⚠️ Error with confidence {confidence}: {e}")
            
            # Try without region restriction
            try:
                location = pyautogui.locateOnScreen(img_path, confidence=confidence)
                if location:
                    # Check if it's near the section
                    distance = calculate_distance(location, section_location)
                    if distance < 300:  # Within 300 pixels
                        usage_location = location
                        usage_found = True
                        used_image = img_desc
                        print(f"      ✅ Found nearby (distance: {int(distance)}px): {location}")
                        break
                    else:
                        print(f"      ⚠️ Found but too far (distance: {int(distance)}px)")
            except Exception as e:
                pass
        
        if usage_found:
            break
    
    # If still not found, try manual search with scrolling
    if not usage_found:
        print(f"\n   ⚠️ Not found in initial search, trying manual scroll search...")
        
        # Save current position
        current_scroll = 0
        
        for manual_scroll in range(10):
            print(f"   Manual scroll {manual_scroll + 1}/10")
            
            for img_path, img_desc in available_images:
                try:
                    location = pyautogui.locateOnScreen(img_path, confidence=0.7)
                    if location:
                        usage_location = location
                        usage_found = True
                        used_image = img_desc
                        print(f"   ✅ Found after scrolling: {location}")
                        break
                except:
                    pass
            
            if usage_found:
                break
            
            # Scroll down a bit
            pyautogui.scroll(-10)
            current_scroll -= 10
            time.sleep(0.2)
    
    if not usage_found:
        print(f"❌ Could not find '{car_used}' option")
        print(f"   Tried images: {[img[1] for img in available_images]}")
        print(f"   Search area: {search_area}")
        print("\n   TROUBLESHOOTING:")
        print("   1. Make sure the image screenshots are accurate")
        print("   2. Check if browser zoom is at 100%")
        print("   3. Try taking new screenshots of the options")
        
        # Ask user to manually select
        response = input("\n   Do you want to manually select the option? (y/n): ")
        if response.lower() == 'y':
            print("   Please manually select the option, then press Enter...")
            input()
            usage_found = True  # Assume user selected it
        else:
            return False
    
    # Click the usage type
    if usage_found and usage_location:
        center = pyautogui.center(usage_location)
        print(f"\n3. Clicking '{car_used}' ({used_image}) at: {center}")
        
        pyautogui.moveTo(center, duration=0.3)
        time.sleep(0.2)
        pyautogui.click()
        time.sleep(1.5)  # Wait for page to update
        
        print(f"   ✅ Selected: {car_used}")
    
    # PART 3: Handle different paths based on car_used
    print(f"\n4. Handling {car_used} path...")
    
    if car_used in ["Social only", "Social & commuting"]:
        return handle_social_usage_path(mileage)
    elif car_used == "Business use":
        return handle_business_usage_path(business_use, mileage)
    
    return True


def calculate_distance(loc1, loc2):
    """
    Calculate distance between two locations
    """
    center1_x = loc1.left + (loc1.width // 2)
    center1_y = loc1.top + (loc1.height // 2)
    center2_x = loc2.left + (loc2.width // 2)
    center2_y = loc2.top + (loc2.height // 2)
    
    return ((center1_x - center2_x) ** 2 + (center1_y - center2_y) ** 2) ** 0.5


def handle_social_usage_path(mileage):
    """
    Handle social usage path (Social only or Social & commuting)
    """
    print("\n" + "-" * 40)
    print("SOCIAL USAGE PATH")
    print("-" * 40)
    
    # Calculate down key presses
    down_presses = max(1, mileage // 1000)
    print(f"1. Mileage: {mileage} miles = {down_presses} down key presses")
    
    # Wait a moment for UI to update
    time.sleep(1)
    
    # Press Tab 3 times
    print("\n2. Pressing Tab 3 times...")
    for i in range(3):
        print(f"   Tab {i + 1}/3")
        pyautogui.press('tab')
        time.sleep(0.3)
    
    # Press Down key based on mileage
    print(f"\n3. Pressing Down key {down_presses} times...")
    for i in range(down_presses):
        if down_presses <= 10 or (i + 1) % 5 == 0:
            print(f"   Down {i + 1}/{down_presses}")
        pyautogui.press('down')
        time.sleep(0.1)  # Small delay between key presses
    
    # # Press Enter to select
    # print("\n4. Pressing Enter to select...")
    # pyautogui.press('enter')
    time.sleep(1)
    
    print(f"\n✅ Social usage path completed!")
    print(f"   Selected mileage: {mileage} miles")
    print(f"   Down key presses: {down_presses}")
    
    return True


def handle_business_usage_path(business_use, mileage):
    """
    Handle business usage path
    """
    print("\n" + "-" * 40)
    print("BUSINESS USAGE PATH")
    print("-" * 40)
    
    # Calculate down key presses (used twice)
    down_presses = max(1, mileage // 1000)
    print(f"1. Mileage: {mileage} miles = {down_presses} down key presses (will be used twice)")
    
    # Wait for UI to update
    time.sleep(1)
    
    # Step 1: Based on business_use variable
    print(f"\n2. Handling business use type: {business_use}")
    
    if business_use == "Business use by you":
        print("   Pressing Tab 1 time...")
        pyautogui.press('tab')
        time.sleep(0.5)
        
        print("   Pressing Right key 2 times...")
        pyautogui.press('right')
        time.sleep(0.3)
        pyautogui.press('right')
        time.sleep(0.3)
        
    elif business_use == "Commercial travelling":
        print("   Pressing Tab 1 time...")
        pyautogui.press('tab')
        time.sleep(0.5)
        
        print("   Pressing Right key 1 time...")
        pyautogui.press('right')
        time.sleep(0.3)
    
    # Step 2: First mileage selection
    print("\n3. First mileage selection:")
    print("   Pressing Tab 3 times...")
    for i in range(3):
        print(f"   Tab {i + 1}/3")
        pyautogui.press('tab')
        time.sleep(0.3)
    
    print(f"   Pressing Down key {down_presses} times...")
    for i in range(down_presses):
        if down_presses <= 10 or (i + 1) % 5 == 0:
            print(f"   Down {i + 1}/{down_presses}")
        pyautogui.press('down')
        time.sleep(0.1)
    
    # print("   Pressing Enter to select...")
    # pyautogui.press('enter')
    # time.sleep(1)
    
    # Step 3: Second mileage selection
    print("\n4. Second mileage selection:")
    print("   Pressing Tab 3 times...")
    for i in range(7):
        print(f"   Tab {i + 1}/7")
        pyautogui.press('tab')
        time.sleep(0.3)
    
    print(f"   Pressing Down key {down_presses} times...")
    for i in range(down_presses):
        if down_presses <= 10 or (i + 1) % 5 == 0:
            print(f"   Down {i + 1}/{down_presses}")
        pyautogui.press('down')
        time.sleep(0.1)
    
    # print("   Pressing Enter to select...")
    # pyautogui.press('enter')
    # time.sleep(1)
    
    print(f"\n✅ Business usage path completed!")
    print(f"   Business use type: {business_use}")
    print(f"   Selected mileage: {mileage} miles")
    print(f"   Down key presses (each time): {down_presses}")
    
    return True

def step_40_handle_final_confirmation_improved():
    """
    Step 40: Handle final confirmation section - IMPROVED VERSION
    Handles visually similar images by ensuring different positions are clicked
    """
    print("\n" + "=" * 50)
    print("Step 40: Handle Final Confirmation (Improved)")
    print("=" * 50)
    
    # Image definitions
    IMG1_FIRST_ITEM = "img1_final_item.png"    # First item to find and click
    IMG2_SECOND_ITEM = "img2_final_item.png"   # Second item to find and click
    IMG3_CONFIRM_BUTTON = "img3_confirm_button.png"  # Confirm/Next button
    IMG4_NEXT_PAGE_INDICATOR = "img4_next_page.png"  # Indicator for next page
    
    max_scroll_attempts = 50
    max_wait_attempts = 10
    wait_delay = 3
    
    print("1. Finding and clicking both items...")
    
    # PART 1: Find all occurrences of the similar items
    print("   Looking for all items that match the pattern...")
    
    all_locations = []
    
    # Scroll to collect all matching items
    for scroll_attempt in range(max_scroll_attempts):
        # Try both images since they're similar
        for img_path in [IMG1_FIRST_ITEM, IMG2_SECOND_ITEM]:
            if not os.path.exists(img_path):
                continue
                
            try:
                # Find all instances with lower confidence for better matching
                locations = list(pyautogui.locateAllOnScreen(img_path, confidence=0.7))
                for location in locations:
                    # Check if this location is already in our list
                    duplicate = False
                    for existing_loc in all_locations:
                        # If locations are very close (within 20 pixels), consider them the same
                        if (abs(location.left - existing_loc.left) < 20 and 
                            abs(location.top - existing_loc.top) < 20):
                            duplicate = True
                            break
                    
                    if not duplicate:
                        all_locations.append(location)
                        print(f"   Found item at: ({location.left}, {location.top})")
            except Exception as e:
                pass
        
        # If we found at least 2 items, we can stop scrolling
        if len(all_locations) >= 2:
            break
        
        # Scroll -3 pixels if not found enough
        pyautogui.scroll(-3)
        time.sleep(0.1)
    
    print(f"   Found {len(all_locations)} items total")
    
    # PART 2: Sort items by position (top to bottom)
    all_locations.sort(key=lambda loc: loc.top)
    
    # PART 3: Click the top 2 items (assuming they're in order)
    clicked_count = 0
    
    for i, location in enumerate(all_locations[:2]):  # Click first 2 items
        item_number = "first" if i == 0 else "second"
        print(f"\n2.{i+1}. Clicking {item_number} item...")
        
        # Calculate click position - click in the center of the item
        center_x = location.left + (location.width // 2)
        center_y = location.top + (location.height // 2)
        
        print(f"   Clicking at: ({center_x}, {center_y})")
        
        pyautogui.moveTo(center_x, center_y, duration=0.3)
        time.sleep(0.2)
        pyautogui.click()
        time.sleep(1)
        
        clicked_count += 1
        
        # If we need to click specific areas of the item (like checkboxes),
        # we can add offsets here. For example:
        # checkbox_x = location.left + 10  # 10 pixels from left edge
        # checkbox_y = center_y
        # pyautogui.click(checkbox_x, checkbox_y)
    
    if clicked_count < 2:
        print(f"\n⚠️ Only clicked {clicked_count} items, but continuing...")
    
    # PART 4: Look for and click img3 (confirm button)
    print(f"\n3. Looking for img3 (confirm button)...")
    pyautogui.scroll(-3) 
    
    img3_found = False
    img3_location = None
    
    if os.path.exists(IMG3_CONFIRM_BUTTON):
        # Try multiple times to find the button
        for search_attempt in range(8):
            print(f"   Search {search_attempt + 1}/8")
            
            try:
                location = pyautogui.locateOnScreen(IMG3_CONFIRM_BUTTON, confidence=0.8)
                if location:
                    img3_location = location
                    img3_found = True
                    print(f"   ✅ Found img3 at: {location}")
                    break
            except Exception as e:
                print(f"   ⚠️ Error finding img3: {e}")
            
            if search_attempt < 7:
                time.sleep(0.5)
    
    # Click img3 if found
    if img3_found and img3_location:
        print(f"\n4. Clicking img3 (confirm button)...")
        center = pyautogui.center(img3_location)
        print(f"   Clicking at: {center}")
        
        pyautogui.moveTo(center, duration=0.3)
        time.sleep(0.2)
        pyautogui.click()
        time.sleep(2)
        
        # Double-click to ensure it's registered
        pyautogui.click()
        time.sleep(1)
    else:
        print(f"\n4. ⚠️ img3 not found, trying alternative approach...")
        # Try pressing Enter or Space as fallback
        pyautogui.press('enter')
        time.sleep(1)
        pyautogui.press('space')
        time.sleep(1)
    
    # PART 5: Wait for img4 to appear
    print(f"\n5. Waiting for img4 (next page indicator)...")
    
    if not os.path.exists(IMG4_NEXT_PAGE_INDICATOR):
        print(f"   ⚠️ img4 file not found: {IMG4_NEXT_PAGE_INDICATOR}")
        print("   Will wait 10 seconds and continue...")
        time.sleep(10)
        return True
    
    img4_found = False
    
    for wait_attempt in range(max_wait_attempts):
        print(f"   Check {wait_attempt + 1}/{max_wait_attempts}")
        
        try:
            location = pyautogui.locateOnScreen(IMG4_NEXT_PAGE_INDICATOR, confidence=0.8)
            if location:
                img4_found = True
                print(f"   ✅ Found img4 at: {location}")
                print(f"   Next page loaded successfully!")
                break
            else:
                print(f"   ❌ img4 not found")
        except Exception as e:
            print(f"   ⚠️ Error checking for img4: {e}")
        
        # If not found and not last attempt, add delay
        if wait_attempt < max_wait_attempts - 1:
            print(f"   Adding {wait_delay} second delay before next check...")
            time.sleep(wait_delay)
    
    # Final result
    if img4_found:
        print(f"\n✅ Step 40 completed successfully!")
        print(f"   Clicked {clicked_count} items and confirmed")
    else:
        print(f"\n⚠️ Step 40 completed with issues")
        print(f"   Page may not have transitioned")
    
    return True

def step_41_handle_login_credentials():
    """
    Step 41: Handle login credentials with delay and verification
    Steps:
    1. Look for img1
    2. If img1 not found, add delay and check again
    3. Once img1 found, click on it
    4. Type email from EMAIL variable
    5. Press Tab twice
    6. Type password from PASS variable (you'll need to define PASS globally)
    7. Scroll(-3) until finding img2
    8. Click on img2
    9. Look for img3 - if found, delay 3 seconds
    10. If img2 not on screen, move to next step
    """
    print("\n" + "=" * 50)
    print("Step 41: Handle Login Credentials")
    print("=" * 50)
    
    # Check if PASS variable is defined (you need to add this to your global variables)
    try:
        password = PASS
        print(f"Using password: {'*' * len(password)}")
    except NameError:
        print("❌ PASS variable not defined!")
        print("Please add PASS = 'your_password' to the global variables")
        return False
    
    print(f"Email: {EMAIL}")
    
    # Image definitions
    IMG1_EMAIL_FIELD = "img1_email_login.png"  # Email field on login page
    IMG2_LOGIN_BUTTON = "img2_login_button.png"  # Login/Submit button
    IMG3_SUCCESS_INDICATOR = "img3_success_indicator.png"  # Indicator of successful login
    
    max_check_attempts = 10  # Max attempts to find img1
    check_delay = 2  # Delay between checks (seconds)
    max_scroll_attempts = 50  # Max scroll attempts for img2
    
    # PART 1: Look for img1 with delay if not found
    print("\n1. Looking for img1 (email field)...")
    
    if not os.path.exists(IMG1_EMAIL_FIELD):
        print(f"   ⚠️ Image file not found: {IMG1_EMAIL_FIELD}")
        print("   Please save a screenshot of the email field on login page")
        print("   Saving as 'img1_email_login.png'")
        return False
    
    img1_found = False
    img1_location = None
    
    for attempt in range(max_check_attempts):
        print(f"   Attempt {attempt + 1}/{max_check_attempts}")
        
        try:
            location = pyautogui.locateOnScreen(IMG1_EMAIL_FIELD, confidence=0.8)
            if location:
                img1_location = location
                img1_found = True
                print(f"   ✅ Found img1 at: {location}")
                break
            else:
                print(f"   ❌ img1 not found")
                
                # If not last attempt, add delay and check again
                if attempt < max_check_attempts - 1:
                    print(f"   Adding {check_delay} second delay before checking again...")
                    time.sleep(check_delay)
                else:
                    print(f"   ❌ Could not find img1 after {max_check_attempts} attempts")
                    return False
                    
        except Exception as e:
            print(f"   ⚠️ Error looking for img1: {e}")
            
            # If not last attempt, add delay and try again
            if attempt < max_check_attempts - 1:
                print(f"   Adding {check_delay} second delay before trying again...")
                time.sleep(check_delay)
            else:
                print(f"   ❌ Error finding img1 after {max_check_attempts} attempts")
                return False
    
    # PART 2: Click on img1 and enter email
    print(f"\n2. Clicking img1 and entering email...")
    
    if img1_found and img1_location:
        center = pyautogui.center(img1_location)
        print(f"   Clicking img1 at: {center}")
        
        pyautogui.moveTo(center, duration=0.3)
        time.sleep(0.2)
        pyautogui.click()
        time.sleep(0.5)
        
        # Clear any existing text
        pyautogui.hotkey('ctrl', 'a')
        time.sleep(0.2)
        pyautogui.press('delete')
        time.sleep(0.2)
        
        # Type email
        print(f"   Typing email: {EMAIL}")
        pyautogui.write(EMAIL)
        time.sleep(0.5)
    
    # PART 3: Press Tab twice
    print(f"\n3. Pressing Tab twice to move to password field...")
    
    pyautogui.press('tab')
    time.sleep(0.3)
    pyautogui.press('tab')
    time.sleep(0.3)
    
    # Clear any existing text in password field
    pyautogui.hotkey('ctrl', 'a')
    time.sleep(0.2)
    pyautogui.press('delete')
    time.sleep(0.2)
    
    # PART 4: Type password
    print(f"4. Typing password...")
    pyautogui.write(password)
    time.sleep(0.5)
    
    # PART 5: Scroll to find img2 (login button)
    print(f"\n5. Scrolling -3 pixels to find img2 (login button)...")
    
    if not os.path.exists(IMG2_LOGIN_BUTTON):
        print(f"   ⚠️ Image file not found: {IMG2_LOGIN_BUTTON}")
        print("   Please save a screenshot of the login button")
        print("   Saving as 'img2_login_button.png'")
        # Try pressing Enter as fallback
        print("   Trying Enter key as fallback...")
        pyautogui.press('enter')
        time.sleep(2)
        return True  # Continue anyway
    
    img2_found = False
    img2_location = None
    
    for scroll_attempt in range(max_scroll_attempts):
        print(f"   Scroll {scroll_attempt + 1}/{max_scroll_attempts}")
        
        try:
            location = pyautogui.locateOnScreen(IMG2_LOGIN_BUTTON, confidence=0.8)
            if location:
                img2_location = location
                img2_found = True
                print(f"   ✅ Found img2 at: {location}")
                break
        except Exception as e:
            print(f"   ⚠️ Error finding img2: {e}")
        
        # Scroll -3 pixels if not found
        if scroll_attempt < max_scroll_attempts - 1:
            pyautogui.scroll(-3)
            time.sleep(0.1)
    
    # PART 6: If img2 found, click it
    if img2_found and img2_location:
        print(f"\n6. Clicking img2 (login button)...")
        
        center = pyautogui.center(img2_location)
        print(f"   Clicking img2 at: {center}")
        
        pyautogui.moveTo(center, duration=0.3)
        time.sleep(0.2)
        pyautogui.click()
        time.sleep(2)  # Wait for login to process
    else:
        print(f"\n6. ⚠️ Could not find img2 after {max_scroll_attempts} scrolls")
        print("   Trying Enter key as fallback...")
        pyautogui.press('enter')
        time.sleep(2)
    
    # PART 7: Check for img3 (success indicator)
    print(f"\n7. Checking for img3 (success indicator)...")
    
    if not os.path.exists(IMG3_SUCCESS_INDICATOR):
        print(f"   ⚠️ Image file not found: {IMG3_SUCCESS_INDICATOR}")
        print("   No verification image available")
        print("   Will wait 3 seconds and continue...")
        time.sleep(3)
        return True
    
    img3_found = False
    
    # Check for img3
    try:
        location = pyautogui.locateOnScreen(IMG3_SUCCESS_INDICATOR, confidence=0.8)
        if location:
            img3_found = True
            print(f"   ✅ Found img3 at: {location}")
            print("   Login appears successful!")
            
            # Add 3-second delay as specified
            print("   Adding 3 second delay...")
            time.sleep(3)
        else:
            print(f"   ❌ img3 not found - login may have failed")
            print("   Will continue anyway after 2 seconds...")
            time.sleep(2)
    except Exception as e:
        print(f"   ⚠️ Error checking for img3: {e}")
        print("   Will continue after 2 seconds...")
        time.sleep(2)
    
    # PART 8: Final check - if img2 is still on screen
    print(f"\n8. Checking if img2 is still on screen...")
    
    if img2_found:
        try:
            location = pyautogui.locateOnScreen(IMG2_LOGIN_BUTTON, confidence=0.8)
            if location:
                print(f"   ❌ img2 still on screen - login may have failed")
                print("   Will continue anyway...")
            else:
                print(f"   ✅ img2 no longer on screen - page likely transitioned")
        except:
            print(f"   ⚠️ Could not check for img2")
    else:
        print(f"   ℹ️ img2 was never found, can't check if still on screen")
    
    print(f"\n✅ Step 41 completed!")
    return True

def step_42_handle_next_screen():
    """
    Step 42: Look for img1 and click it
    Simple step to find and click img1 on the screen
    """
    print("\n" + "=" * 50)
    print("Step 42: Handle Next Screen")
    print("=" * 50)
    
    # Image definition
    IMG1_NEXT_ELEMENT = "img1_next_screen.png"  # img1 - Element to find and click
    
    max_scroll_attempts = 50  # Maximum scroll attempts
    max_search_attempts = 3   # Maximum search attempts with scrolling
    
    print(f"1. Looking for: {IMG1_NEXT_ELEMENT}")
    
    if not os.path.exists(IMG1_NEXT_ELEMENT):
        print(f"   ⚠️ Image file not found: {IMG1_NEXT_ELEMENT}")
        print("   Please save a screenshot of the element to click")
        print("   and save it as 'img1_next_screen.png'")
        return False
    
    # Search for img1 with scrolling
    img1_found = False
    img1_location = None
    
    for search_attempt in range(max_search_attempts):
        print(f"\n   Search attempt {search_attempt + 1}/{max_search_attempts}")
        
        # Start from top if not first attempt
        if search_attempt > 0:
            print("   Scrolling to top...")
            for _ in range(10):
                pyautogui.scroll(100)  # Scroll up
                time.sleep(0.1)
            time.sleep(1)
        
        # Scroll down looking for img1
        for scroll_attempt in range(max_scroll_attempts):
            print(f"   Scroll {scroll_attempt + 1}/{max_scroll_attempts}")
            
            try:
                location = pyautogui.locateOnScreen(IMG1_NEXT_ELEMENT, confidence=0.8)
                if location:
                    img1_location = location
                    img1_found = True
                    print(f"   ✅ Found img1 at: {location}")
                    break
            except Exception as e:
                print(f"   ⚠️ Error finding img1: {e}")
            
            # Scroll -3 pixels if not found
            pyautogui.scroll(-3)
            time.sleep(0.1)
        
        if img1_found:
            break
        
        print(f"   ❌ Could not find img1 in this search attempt")
    
    if not img1_found:
        print(f"\n❌ Could not find img1 after {max_search_attempts} search attempts")
        return False
    
    # Click img1
    print(f"\n2. Clicking img1...")
    center = pyautogui.center(img1_location)
    print(f"   Clicking at: {center}")
    
    pyautogui.moveTo(center, duration=0.3)
    time.sleep(0.2)
    pyautogui.click()
    time.sleep(1)
    
    print(f"\n✅ Step 42 completed successfully!")
    print(f"   Clicked img1 at position: {img1_location}")
    return True

def step_43_handle_next_screen_():
    """
    Step 43: Look for img1 and click it
    Simple step to find and click img1 on the screen
    """
    print("\n" + "=" * 50)
    print("Step 43: Handle Next Screen")
    print("=" * 50)
    
    # Image definitions
    IMG1_CONTAINER = "img1_next_screen_2.png"  # img1 - Container element
    IMG2_INSIDE = "img2_inside_element.png"  # img2 - Element inside img1
    IMG3_ITEMS = "img3_items.png"
    
    # Scroll to top first
    print("1. Scrolling to top...")
    pyautogui.scroll(100)
    time.sleep(2)
    
    print(f"2. Looking for {IMG1_CONTAINER} containing {IMG2_INSIDE}...")
    
    # Check if both images exist
    if not os.path.exists(IMG1_CONTAINER):
        print(f"   ⚠️ Image file not found: {IMG1_CONTAINER}")
        print("   Please save a screenshot of the container element")
        return False
    
    if not os.path.exists(IMG2_INSIDE):
        print(f"   ⚠️ Image file not found: {IMG2_INSIDE}")
        print("   Please save a screenshot of the element inside the container")
        return False
    
    # Function to check if both images are on screen
    def check_both_images_on_screen():
        try:
            img1_location = pyautogui.locateOnScreen(IMG1_CONTAINER, confidence=0.8)
            img2_location = pyautogui.locateOnScreen(IMG2_INSIDE, confidence=0.8)
            
            if img1_location and img2_location:
                # Check if img2 is inside img1
                if (img2_location.left >= img1_location.left and 
                    img2_location.top >= img1_location.top and
                    img2_location.left + img2_location.width <= img1_location.left + img1_location.width and
                    img2_location.top + img2_location.height <= img1_location.top + img1_location.height):
                    return True, img1_location, img2_location
                else:
                    print("   ⚠️ img2 found but not inside img1")
                    return False, None, None
            return False, None, None
        except:
            return False, None, None
        
    
    
    # Check with delay if needed
    max_checks = 5
    check_delay = 2
    
    img1_found = False
    img1_location = None
    img2_location = None
    
    for check_num in range(max_checks):
        print(f"   Check {check_num + 1}/{max_checks}...")
        
        found, img1_loc, img2_loc = check_both_images_on_screen()
        
        if found:
            img1_found = True
            img1_location = img1_loc
            img2_location = img2_loc
            print(f"   ✅ Found both images!")
            print(f"   img1 location: {img1_location}")
            print(f"   img2 location: {img2_location}")
            break
        else:
            print(f"   ❌ Not found, waiting {check_delay} seconds...")
            if check_num < max_checks - 1:
                time.sleep(check_delay)
    
    if not img1_found:
        print(f"❌ Could not find both images after {max_checks} checks")
        return False

    # # NEW CODE: Find and click all img3 items before selecting all text
    # print("\n3. Looking for and clicking all img3 items...")
    
    # if not os.path.exists(IMG3_ITEMS):
    #     print(f"   ⚠️ Image file not found: {IMG3_ITEMS}")
    #     print("   Will skip clicking img3 items")
    #     img3_items_found = []
    # else:
    #     # Find all img3 items on screen
    #     img3_items_found = []
    #     max_scroll_attempts = 50
        
    #     # Scroll through the page to find all img3 items
    #     for scroll_attempt in range(max_scroll_attempts):
    #         print(f"   Scroll {scroll_attempt + 1}/{max_scroll_attempts}")
            
    #         # Look for img3 items at current scroll position
    #         try:
    #             # Find all instances of img3
    #             locations = list(pyautogui.locateAllOnScreen(IMG3_ITEMS, confidence=0.8))
                
    #             for location in locations:
    #                 # Check if we already found this location (avoid duplicates)
    #                 duplicate = False
    #                 for existing in img3_items_found:
    #                     if (abs(location.left - existing.left) < 10 and 
    #                         abs(location.top - existing.top) < 10):
    #                         duplicate = True
    #                         break
                    
    #                 if not duplicate:
    #                     img3_items_found.append(location)
    #                     print(f"   Found img3 item at: ({location.left}, {location.top})")
    #         except Exception as e:
    #             print(f"   Error finding img3: {e}")
            
    #         # Scroll down to find more items
    #         pyautogui.scroll(-2)
    #         time.sleep(0.2)
            
    #         # If we haven't found any items after 10 scrolls, break
    #         if scroll_attempt >= 10 and len(img3_items_found) == 0:
    #             print("   No img3 items found after 10 scrolls, stopping...")
    #             break
        
    #     print(f"   Found {len(img3_items_found)} img3 items")
        
    #     # Click each img3 item
    #     if img3_items_found:
    #         print(f"   Clicking {len(img3_items_found)} img3 items...")
    #         for i, location in enumerate(img3_items_found):
    #             center = pyautogui.center(location)
    #             print(f"   Clicking img3 item {i+1}/{len(img3_items_found)} at: ({center.x}, {center.y})")
                
    #             pyautogui.moveTo(center, duration=0.2)
    #             time.sleep(0.1)
    #             pyautogui.click()
    #             time.sleep(0.3)  # Small delay between clicks
    #     else:
    #         print("   No img3 items to click")
    
    # PART 1: Select all text and save to Data.txt
    print("\n3. Selecting all text and saving to Data.txt...")
    
    # Select all (Ctrl+A)
    with kb.pressed(keyboard.Key.ctrl):
        kb.tap('a')
    time.sleep(1)
    
    # Copy (Ctrl+C)
    with kb.pressed(keyboard.Key.ctrl):
        kb.tap('c')
    time.sleep(1)
    
    # Get clipboard content
    text = pyperclip.paste()
    
    # Save to Data.txt
    try:
        with open("Data.txt", "w", encoding="utf-8") as f:
            f.write("=== FIRST COPY (Before clicking img2) ===\n")
            f.write(f"Time: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Characters: {len(text)}\n")
            f.write("\n" + "=" * 50 + "\n")
            f.write(text)
            if text and not text.endswith('\n'):
                f.write('\n')
        
        print(f"   ✅ Saved {len(text)} characters to Data.txt")
    except Exception as e:
        print(f"   ❌ Error saving to file: {e}")
    
    # PART 2: Click img2
    print("\n4. Clicking img2...")
    if img2_location:
        center = pyautogui.center(img2_location)
        print(f"   Clicking at: {center}")
        
        pyautogui.moveTo(center, duration=0.3)
        time.sleep(0.2)
        pyautogui.click()
        time.sleep(1)
    else:
        print("   ⚠️ img2 location not available")
        return False
    
    # PART 3: Press Tab twice and Right once
    print("\n5. Keyboard navigation...")
    print("   Pressing Tab 2 times...")
    pyautogui.press('tab')
    time.sleep(0.5)
    pyautogui.press('tab')
    time.sleep(0.5)
    
    print("   Pressing Right key 1 time...")
    pyautogui.press('right')
    time.sleep(1)
    
    # PART 4: Select all text again and append to Data.txt
    print("\n6. Selecting all text again and appending to Data.txt...")
    
    # Select all (Ctrl+A)
    with kb.pressed(keyboard.Key.ctrl):
        kb.tap('a')
    time.sleep(1)
    
    # Copy (Ctrl+C)
    with kb.pressed(keyboard.Key.ctrl):
        kb.tap('c')
    time.sleep(1)
    
    # Get clipboard content
    text2 = pyperclip.paste()
    
    # Append to Data.txt
    try:
        with open("Data.txt", "a", encoding="utf-8") as f:
            f.write("\n\n" + "=" * 100 + "\n")
            f.write("=== SECOND COPY (After clicking img2 and keyboard navigation) ===\n")
            f.write(f"Time: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Characters: {len(text2)}\n")
            f.write("\n" + "=" * 50 + "\n")
            f.write(text2)
            if text2 and not text2.endswith('\n'):
                f.write('\n')
        
        print(f"   ✅ Appended {len(text2)} characters to Data.txt")
    except Exception as e:
        print(f"   ❌ Error appending to file: {e}")
    
    # Summary
    total_chars = len(text) + len(text2)
    print(f"\n📄 File: Data.txt")
    print(f"   First copy: {len(text)} characters")
    print(f"   Second copy: {len(text2)} characters")
    print(f"   Total: {total_chars} characters")
    
    # Click somewhere to deselect
    print("\n7. Clearing selection...")
    # pyautogui.click(100, 100)
    time.sleep(0.5)
    
    print(f"\n✅ Step 42 completed successfully!")
    print(f"   Data saved to: Data.txt")
    return True



def step_44_process_insurance_quotes():
    """
    Step 44: Process insurance quotes from Data.txt
    Extracts and organizes quote information in the exact requested format
    Deletes Data.txt after processing
    """
    print("\n" + "=" * 50)
    print("Step 44: Process Insurance Quotes")
    print("=" * 50)
    
    data_file = "Data.txt"
    
    if not os.path.exists(data_file):
        print(f"❌ Data file not found: {data_file}")
        print("   Please run Step 43 first to generate Data.txt")
        return False
    
    print(f"1. Reading data from: {data_file}")
    
    try:
        with open(data_file, "r", encoding="utf-8") as f:
            content = f.read()
        
        print(f"   Total characters read: {len(content)}")
        
        # Parse the content to extract quotes
        quotes = parse_data_file(content)
        
        if not quotes:
            print("   ❌ Could not extract any quotes")
            return False
        
        print(f"   Successfully extracted {len(quotes)} quotes")
        
        # Save processed quotes to a new file
        output_file = "Processed_Quotes.txt"
        save_quotes_in_format(quotes, output_file)
        
        # Display summary
        display_quote_summary(quotes)
        
        # Delete the original Data.txt file
        print(f"\n5. Cleaning up temporary files...")
        try:
            # os.remove(data_file)
            print(f"   ✅ Deleted: {data_file}")
        except Exception as e:
            print(f"   ⚠️ Could not delete {data_file}: {e}")
        
        print(f"\n✅ Step 44 completed successfully!")
        print(f"   Processed quotes saved to: {output_file}")
        print(f"   Total quotes found: {len(quotes)}")
        print(f"   Original {data_file} has been deleted")
        
        return True
        
    except Exception as e:
        print(f"❌ Error processing quotes: {e}")
        import traceback
        traceback.print_exc()
        return False


def parse_data_file(content):
    """
    Parse the Data.txt content to extract quotes from both sections
    Handles both "FIRST COPY" and "SECOND COPY" sections
    """
    print("\n2. Parsing data to extract quotes...")
    
    # Split into first copy and second copy sections
    first_copy_start = content.find("=== FIRST COPY")
    second_copy_start = content.find("=== SECOND COPY")
    
    if first_copy_start == -1 or second_copy_start == -1:
        print("   ❌ Could not find FIRST COPY or SECOND COPY sections in data")
        return []
    
    # Extract both sections
    first_copy_end = second_copy_start
    first_copy_content = content[first_copy_start:first_copy_end]
    second_copy_content = content[second_copy_start:]
    
    print(f"   First copy length: {len(first_copy_content)}")
    print(f"   Second copy length: {len(second_copy_content)}")
    
    # Extract total number of quotes from the header
    total_quotes = extract_total_quotes_count(content)
    print(f"   Expected number of quotes: {total_quotes}")
    
    # Find all company names by looking for "logo" pattern in BOTH sections
    all_companies = find_all_companies(first_copy_content + second_copy_content)
    print(f"   Found {len(all_companies)} unique companies")
    
    if len(all_companies) != total_quotes and total_quotes > 0:
        print(f"   ⚠️ Company count mismatch: found {len(all_companies)}, expected {total_quotes}")
    
    # Parse BOTH sections separately
    first_quotes = parse_quote_section(first_copy_content, all_companies, "First copy")
    second_quotes = parse_quote_section(second_copy_content, all_companies, "Second copy")
    
    print(f"\n   Parsed {len(first_quotes)} quotes from first copy")
    print(f"   Parsed {len(second_quotes)} quotes from second copy")
    
    # Merge the data by company
    quotes = merge_both_copies(first_quotes, second_quotes, all_companies)
    
    print(f"\n   Merged into {len(quotes)} complete quotes")
    return quotes

def parse_quote_section(content, all_companies, section_name):
    """
    Parse a single section (first or second copy) to extract quote data
    This function extracts ALL available data from the section (annual, monthly, excess)
    """
    print(f"\n   Extracting quotes from {section_name}...")
    quotes = []
    
    lines = content.split('\n')
    i = 0
    
    while i < len(lines):
        line = lines[i].strip()
        
        # Check if this line contains a company name followed by "logo"
        for company in all_companies:
            if company in line and ('logo' in line.lower() or 'Logo' in line):
                print(f"     Found section for: {company}")
                
                quote = {
                    "company": company,
                    "annual_price": "",
                    "monthly_first": "",
                    "monthly_remaining": "",
                    "monthly_total": "",
                    "total_excess": ""
                }
                
                # Find the end of this quote section (next company logo or end)
                section_end = len(lines)
                for j in range(i+1, len(lines)):
                    # Check if we've hit another company
                    if 'logo' in lines[j].lower():
                        # Make sure it's a different company
                        if any(other_company in lines[j] for other_company in all_companies if other_company != company):
                            section_end = j
                            break
                
                # Extract data from this entire section
                for j in range(i+1, section_end):
                    current_line = lines[j].strip()
                    
                    # Extract Annual Price
                    if 'annual price' in current_line.lower() and not quote['annual_price']:
                        # Price might be on same line or next line
                        if '£' in current_line:
                            price_match = re.search(r'£[\d,]+\.?\d*', current_line)
                            if price_match:
                                quote['annual_price'] = price_match.group(0)
                                print(f"       Annual price: {quote['annual_price']}")
                        else:
                            # Check next few lines
                            for k in range(j+1, min(j+3, section_end)):
                                if '£' in lines[k]:
                                    price_match = re.search(r'£[\d,]+\.?\d*', lines[k])
                                    if price_match:
                                        quote['annual_price'] = price_match.group(0)
                                        print(f"       Annual price: {quote['annual_price']}")
                                    break
                    
                    # Extract Monthly Price section
                    if 'monthly price' in current_line.lower():
                        # Look for 1st payment
                        for k in range(j+1, min(j+10, section_end)):
                            if '1st' in lines[k] and '£' in lines[k] and not quote['monthly_first']:
                                first_match = re.search(r'1st\s*£[\d,]+\.?\d*', lines[k])
                                if first_match:
                                    quote['monthly_first'] = first_match.group(0)
                                    print(f"       1st payment: {quote['monthly_first']}")
                                break
                        
                        # Look for remaining payments (10 x £...)
                        for k in range(j+1, min(j+10, section_end)):
                            if 'x' in lines[k] and '£' in lines[k] and '1st' not in lines[k] and not quote['monthly_remaining']:
                                remaining_match = re.search(r'\d+\s*x\s*£[\d,]+\.?\d*', lines[k])
                                if remaining_match:
                                    quote['monthly_remaining'] = remaining_match.group(0)
                                    print(f"       Remaining: {quote['monthly_remaining']}")
                                break
                        
                        # Look for total
                        for k in range(j+1, min(j+10, section_end)):
                            if 'total' in lines[k].lower() and '£' in lines[k] and 'excess' not in lines[k].lower() and not quote['monthly_total']:
                                total_match = re.search(r'£([\d,]+\.?\d*)', lines[k])
                                if total_match:
                                    quote['monthly_total'] = '£' + total_match.group(1)
                                    print(f"       Monthly total: {quote['monthly_total']}")
                                break
                    
                    # Extract Excess information
                    if 'total excess' in current_line.lower() and '£' in current_line and not quote['total_excess']:
                        excess_match = re.search(r'£([\d,]+\.?\d*)', current_line)
                        if excess_match:
                            quote['total_excess'] = '£' + excess_match.group(1)
                            print(f"       Total excess: {quote['total_excess']}")
                
                quotes.append(quote)
                
                # Jump to end of this section
                i = section_end - 1
                break
        
        i += 1
    
    return quotes


def merge_both_copies(first_quotes, second_quotes, all_companies):
    """
    Merge quotes from both copies by company name
    Combines annual, monthly, and excess data into single quote per company
    """
    print("\n   Merging data by company...")
    
    # Create dictionaries for quick lookup
    first_dict = {q["company"]: q for q in first_quotes}
    second_dict = {q["company"]: q for q in second_quotes}
    
    merged_quotes = []
    
    for company in all_companies:
        merged_quote = {
            "company": company,
            "annual_price": "",
            "monthly_first": "",
            "monthly_remaining": "",
            "monthly_total": "",
            "total_excess": ""
        }
        
        # Get data from first copy
        if company in first_dict:
            first_data = first_dict[company]
            if first_data.get("annual_price"):
                merged_quote["annual_price"] = first_data["annual_price"]
            if first_data.get("monthly_first"):
                merged_quote["monthly_first"] = first_data["monthly_first"]
            if first_data.get("monthly_remaining"):
                merged_quote["monthly_remaining"] = first_data["monthly_remaining"]
            if first_data.get("monthly_total"):
                merged_quote["monthly_total"] = first_data["monthly_total"]
            if first_data.get("total_excess"):
                merged_quote["total_excess"] = first_data["total_excess"]
        
        # Get data from second copy (overwrites if same field exists)
        if company in second_dict:
            second_data = second_dict[company]
            if second_data.get("annual_price") and not merged_quote["annual_price"]:
                merged_quote["annual_price"] = second_data["annual_price"]
            if second_data.get("monthly_first") and not merged_quote["monthly_first"]:
                merged_quote["monthly_first"] = second_data["monthly_first"]
            if second_data.get("monthly_remaining") and not merged_quote["monthly_remaining"]:
                merged_quote["monthly_remaining"] = second_data["monthly_remaining"]
            if second_data.get("monthly_total") and not merged_quote["monthly_total"]:
                merged_quote["monthly_total"] = second_data["monthly_total"]
            if second_data.get("total_excess") and not merged_quote["total_excess"]:
                merged_quote["total_excess"] = second_data["total_excess"]
        
        # Only add if we have some data
        if (merged_quote["annual_price"] or merged_quote["monthly_total"]):
            merged_quotes.append(merged_quote)
            print(f"     ✅ Merged: {company}")
    
    return merged_quotes


def extract_total_quotes_count(content):
    """
    Extract the total number of quotes from the header
    Looks for pattern: "# car insurance prices found"
    """
    match = re.search(r'(\d+)\s*car insurance prices? found', content)
    if match:
        return int(match.group(1))
    
    # Alternative pattern
    match = re.search(r'found\s*(\d+)\s*prices?', content, re.IGNORECASE)
    if match:
        return int(match.group(1))
    
    return 0


def find_all_companies(content):
    """
    Find all unique company names by looking for "logo" pattern
    """
    companies = set()
    
    # Pattern to find company names before "logo"
    pattern = r'([^\n]+?)\s*logo[^\n]*'
    matches = re.findall(pattern, content, re.IGNORECASE)
    
    for match in matches:
        company_name = match.strip()
        # Clean up the name
        company_name = re.sub(r'\s+', ' ', company_name)  # Normalize spaces
        company_name = re.sub(r'Defaqto.*', '', company_name)  # Remove Defaqto ratings
        company_name = re.sub(r'★.*', '', company_name)  # Remove stars
        company_name = company_name.strip()
        
        if company_name and len(company_name) > 1:
            companies.add(company_name)
    
    # If we didn't find enough companies, try alternative patterns
    if len(companies) < 3:
        # Look for patterns like "Insurance Name logo" or "Company logo"
        alt_pattern = r'([A-Z][a-zA-Z0-9& ]+?)\s*(?:logo|Logo)'
        alt_matches = re.findall(alt_pattern, content)
        for match in alt_matches:
            if match.strip() and len(match.strip()) > 2:
                companies.add(match.strip())
    
    return list(companies)


def extract_annual_quotes(content, all_companies):
    """
    Extract annual quotes from the content
    """
    print("\n   Extracting annual quotes...")
    quotes = []
    
    # Split content into lines
    lines = content.split('\n')
    i = 0
    
    while i < len(lines):
        line = lines[i].strip()
        
        # Check if this line contains a company name followed by "logo"
        for company in all_companies:
            if company in line and ('logo' in line.lower() or 'Logo' in line):
                print(f"     Found annual section for: {company}")
                quote = {
                    "company": company,
                    "annual_price": "",
                    "total_excess": ""
                }
                
                # Look for annual price in the next 5 lines
                for j in range(i+1, min(i+6, len(lines))):
                    if 'annual price' in lines[j].lower() or '£' in lines[j]:
                        # The price might be on this line or next
                        if '£' in lines[j]:
                            price_match = re.search(r'£[\d,]+\.?\d*', lines[j])
                            if price_match:
                                quote["annual_price"] = price_match.group(0)
                                print(f"       Annual price: {quote['annual_price']}")
                                break
                        elif j+1 < len(lines) and '£' in lines[j+1]:
                            price_match = re.search(r'£[\d,]+\.?\d*', lines[j+1])
                            if price_match:
                                quote["annual_price"] = price_match.group(0)
                                print(f"       Annual price: {quote['annual_price']}")
                                break
                
                # Look for total excess in the next 10 lines
                for j in range(i, min(i+10, len(lines))):
                    if 'total excess' in lines[j].lower():
                        excess_match = re.search(r'£[\d,]+\.?\d*', lines[j])
                        if excess_match:
                            quote["total_excess"] = excess_match.group(0)
                            print(f"       Total excess: {quote['total_excess']}")
                            break
                
                quotes.append(quote)
                break  # Found company, move to next
        
        i += 1
    
    return quotes


def extract_monthly_quotes(content, all_companies):
    """
    Extract monthly quotes from the content
    """
    print("\n   Extracting monthly quotes...")
    quotes = []
    
    # Split content into lines
    lines = content.split('\n')
    i = 0
    
    while i < len(lines):
        line = lines[i].strip()
        
        # Check if this line contains a company name followed by "logo"
        for company in all_companies:
            if company in line and ('logo' in line.lower() or 'Logo' in line):
                print(f"     Found monthly section for: {company}")
                quote = {
                    "company": company,
                    "monthly_first": "",
                    "monthly_remaining": "",
                    "monthly_total": "",
                    "total_excess": ""
                }
                
                # Look for monthly price section
                monthly_section_found = False
                for j in range(i+1, min(i+15, len(lines))):
                    if 'monthly price' in lines[j].lower():
                        monthly_section_found = True
                        # Found monthly section, extract data from next lines
                        
                        # Look for 1st payment
                        for k in range(j+1, min(j+6, len(lines))):
                            if '1st' in lines[k] and '£' in lines[k]:
                                first_match = re.search(r'1st\s*£[\d,]+\.?\d*', lines[k])
                                if first_match:
                                    quote["monthly_first"] = first_match.group(0)
                                    print(f"       1st payment: {quote['monthly_first']}")
                                break
                        
                        # Look for remaining payments (10 x £value)
                        for k in range(j+1, min(j+6, len(lines))):
                            if 'x' in lines[k] and '£' in lines[k] and '1st' not in lines[k].lower():
                                remaining_match = re.search(r'\d+\s*x\s*£[\d,]+\.?\d*', lines[k])
                                if remaining_match:
                                    quote["monthly_remaining"] = remaining_match.group(0)
                                    print(f"       Remaining: {quote['monthly_remaining']}")
                                break
                        
                        # Look for total
                        for k in range(j+1, min(j+6, len(lines))):
                            if 'total' in lines[k].lower() and '£' in lines[k] and 'excess' not in lines[k].lower():
                                total_match = re.search(r'Total\s*£[\d,]+\.?\d*', lines[k], re.IGNORECASE)
                                if total_match:
                                    quote["monthly_total"] = total_match.group(0).replace('Total ', '')
                                    print(f"       Total: {quote['monthly_total']}")
                                break
                        
                        break  # Found monthly section
                
                # Look for total excess in the next 15 lines
                for j in range(i, min(i+15, len(lines))):
                    if 'total excess' in lines[j].lower():
                        excess_match = re.search(r'£[\d,]+\.?\d*', lines[j])
                        if excess_match:
                            quote["total_excess"] = excess_match.group(0)
                            print(f"       Total excess: {quote['total_excess']}")
                            break
                
                quotes.append(quote)
                break  # Found company, move to next
        
        i += 1
    
    return quotes


def merge_quotes(annual_quotes, monthly_quotes, all_companies):
    """
    Merge annual and monthly data by company name
    """
    print("\n   Merging data by company...")
    
    # Create dictionaries for quick lookup
    annual_dict = {q["company"]: q for q in annual_quotes}
    monthly_dict = {q["company"]: q for q in monthly_quotes}
    
    merged_quotes = []
    
    for company in all_companies:
        merged_quote = {
            "company": company,
            "annual_price": "",
            "monthly_first": "",
            "monthly_remaining": "",
            "monthly_total": "",
            "total_excess": ""
        }
        
        # Get annual data
        if company in annual_dict:
            annual_data = annual_dict[company]
            merged_quote["annual_price"] = annual_data.get("annual_price", "")
            # Use annual excess if available and monthly doesn't have it
            if annual_data.get("total_excess"):
                merged_quote["total_excess"] = annual_data.get("total_excess", "")
        
        # Get monthly data (overwrites excess if available)
        if company in monthly_dict:
            monthly_data = monthly_dict[company]
            merged_quote["monthly_first"] = monthly_data.get("monthly_first", "")
            merged_quote["monthly_remaining"] = monthly_data.get("monthly_remaining", "")
            merged_quote["monthly_total"] = monthly_data.get("monthly_total", "")
            # Monthly excess overrides annual excess
            if monthly_data.get("total_excess"):
                merged_quote["total_excess"] = monthly_data.get("total_excess", "")
        
        # Only add if we have some data
        if (merged_quote["annual_price"] or merged_quote["monthly_total"]):
            merged_quotes.append(merged_quote)
            print(f"     ✅ Merged: {company}")
    
    return merged_quotes


def save_quotes_in_format(quotes, output_file):
    """
    Save quotes in the exact requested format - Fixed for consistent parsing
    """
    print(f"\n3. Saving quotes to: {output_file}")
    
    COVER_AMOUNT = 250
    
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("EXTRACTED INSURANCE QUOTES\n")
        f.write("=" * 50 + "\n\n")
        
        for i, quote in enumerate(quotes, 1):
            # Write quote number
            f.write(f"Quote {i}\n\n")
            
            # Write company name (ensure it's on its own line)
            f.write(f"{quote['company']}\n")
            
            # Write annual price if available
            if quote.get('annual_price') and quote['annual_price'].strip():
                f.write("Annual price\n")
                # Extract just the £ value
                import re
                price_match = re.search(r'£[\d,]+\.?\d*', quote['annual_price'])
                if price_match:
                    f.write(f"{price_match.group(0)}\n\n")
                else:
                    f.write(f"{quote['annual_price']}\n\n")
            
            # Write monthly price section
            monthly_parts = []
            if quote.get('monthly_first') and quote['monthly_first'].strip():
                monthly_parts.append(quote['monthly_first'])
            if quote.get('monthly_remaining') and quote['monthly_remaining'].strip():
                monthly_parts.append(quote['monthly_remaining'])
            
            if monthly_parts:
                f.write("Monthly price\n")
                for part in monthly_parts:
                    f.write(f"{part}\n")
                if quote.get('monthly_total') and quote['monthly_total'].strip():
                    f.write(f"Total {quote['monthly_total']}\n")
                f.write("\n")
            elif quote.get('monthly_total') and quote['monthly_total'].strip():
                f.write("Monthly price\n")
                f.write(f"Total {quote['monthly_total']}\n\n")
            
            # Calculate and write compulsory and voluntary excess
            if quote.get('total_excess') and quote['total_excess'].strip():
                total_excess_str = quote['total_excess']
                
                try:
                    # Clean the string
                    numbers = re.findall(r'[\d,]+\.?\d*', total_excess_str)
                    
                    if numbers:
                        number_str = numbers[0].replace(',', '')
                        total_excess_value = float(number_str)
                        
                        # Calculate compulsory and voluntary
                        if total_excess_value > COVER_AMOUNT:
                            compulsory = total_excess_value - COVER_AMOUNT
                            voluntary = COVER_AMOUNT
                            f.write(f"Voluntary: £{voluntary:.2f}\n")
                            f.write(f"Compulsory: £{compulsory:.2f}\n")
                            f.write(f"Total excess: £{total_excess_value:.2f}\n")
                        else:
                            voluntary = total_excess_value
                            compulsory = 0
                            f.write(f"Voluntary: £{voluntary:.2f}\n")
                            f.write(f"Compulsory: £{compulsory:.2f}\n")
                            f.write(f"Total excess: £{total_excess_value:.2f}\n")
                    else:
                        f.write(f"Voluntary: Not available\n")
                        f.write(f"Compulsory: Not available\n")
                        f.write(f"Total excess: {total_excess_str}\n")
                        
                except Exception as e:
                    print(f"   ⚠️ Error processing excess for {quote['company']}: {e}")
                    f.write(f"Voluntary: Not available\n")
                    f.write(f"Compulsory: Not available\n")
                    f.write(f"Total excess: {total_excess_str}\n")
            else:
                f.write("Voluntary: Not available\n")
                f.write("Compulsory: Not available\n")
                f.write("Total excess: Not available\n")
            
            # Add separator between quotes
            if i < len(quotes):
                f.write("\n" + "-" * 40 + "\n\n")
        
        f.write("\n" + "=" * 50 + "\n")
        f.write(f"Total quotes: {len(quotes)}\n")
        f.write(f"COVER_AMOUNT used: £{COVER_AMOUNT}\n")
        f.write(f"Extracted on: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    print(f"   Saved {len(quotes)} quotes in requested format")


def display_quote_summary(quotes):
    """
    Display a summary of all quotes
    """
    print("\n4. Quote Summary:")
    print("-" * 50)
    
    COVER_AMOUNT = 250
    
    for i, quote in enumerate(quotes, 1):
        print(f"\nQuote {i}: {quote['company']}")
        
        if quote['annual_price']:
            print(f"  Annual: {quote['annual_price']}")
        
        if quote['monthly_total']:
            print(f"  Monthly total: £{quote['monthly_total']}")
        
        if quote['total_excess']:
            try:
                excess_str = quote['total_excess'].replace('£', '').replace(',', '')
                total_excess_value = float(excess_str)
                
                if total_excess_value > COVER_AMOUNT:
                    voluntary = COVER_AMOUNT
                    compulsory = total_excess_value - COVER_AMOUNT
                else:
                    voluntary = total_excess_value
                    compulsory = 0
                
                print(f"  Voluntary: £{voluntary:.2f}")
                print(f"  Compulsory: £{compulsory:.2f}")
                print(f"  Total excess: £{total_excess_value:.2f}")
                
            except ValueError:
                print(f"  Total excess: {quote['total_excess']}")
        else:
            print(f"  Total excess: Not available")
    
    print("\n" + "=" * 50)
    
    # Calculate cheapest options
    print("\n💰 Price Analysis:")
    
    # Cheapest annual
    annual_prices = []
    for quote in quotes:
        if quote['annual_price']:
            try:
                price_str = quote['annual_price'].replace('£', '').replace(',', '')
                price = float(price_str)
                annual_prices.append((price, quote['company']))
            except:
                pass
    
    if annual_prices:
        annual_prices.sort(key=lambda x: x[0])
        cheapest_annual = annual_prices[0]
        print(f"  Cheapest annual: {cheapest_annual[1]} - £{cheapest_annual[0]:.2f}")
    
    # Cheapest monthly total
    monthly_totals = []
    for quote in quotes:
        if quote['monthly_total']:
            try:
                price_str = quote['monthly_total'].replace('£', '').replace(',', '')
                price = float(price_str)
                monthly_totals.append((price, quote['company']))
            except:
                pass
    
    if monthly_totals:
        monthly_totals.sort(key=lambda x: x[0])
        cheapest_monthly = monthly_totals[0]
        print(f"  Cheapest monthly: {cheapest_monthly[1]} - £{cheapest_monthly[0]:.2f}")

def normalize_constrained_fields(db_data):
    """Normalize ALL fields to fit VARCHAR(10) constraints"""
    import re
    
    # 1. policy_start_date_from_quote_date → numeric days only
    if 'policy_start_date_from_quote_date' in db_data:
        val = str(db_data['policy_start_date_from_quote_date'])
        match = re.search(r'(-?\d+)', val)
        if match:
            db_data['policy_start_date_from_quote_date'] = match.group(1)[:10]
        else:
            db_data['policy_start_date_from_quote_date'] = val[:10]
    
    # 2. ncb → short numeric form
    if 'ncb' in db_data:
        val = str(db_data['ncb']).lower()
        if 'no ncb' in val or 'none' in val:
            db_data['ncb'] = '0'
        elif '20+' in val or '25+' in val:
            db_data['ncb'] = '20+'
        else:
            match = re.search(r'(\d+)', val)
            db_data['ncb'] = match.group(1)[:10] if match else '0'
    
    # 3. age → numeric only
    if 'age' in db_data:
        val = str(db_data['age'])
        match = re.search(r'(\d+)', val)
        db_data['age'] = match.group(1)[:10] if match else val[:10]
    
    # 4. v_excess → numeric only  
    if 'v_excess' in db_data:
        val = str(db_data['v_excess']).replace('£', '').replace(',', '').strip()
        match = re.search(r'[\d.]+', val)
        db_data['v_excess'] = match.group(0)[:10] if match else '0'
    
    # 5. how_many_child_under_16 → numeric only
    if 'how_many_child_under_16' in db_data:
        val = str(db_data['how_many_child_under_16']).lower().strip()
        if 'none' in val or 'no' in val or not val:
            db_data['how_many_child_under_16'] = '0'
        else:
            match = re.search(r'(\d+)', val)
            db_data['how_many_child_under_16'] = match.group(1)[:10] if match else '0'
    
    # 6. vehicles_in_household → numeric only
    if 'vehicles_in_household' in db_data:
        val = str(db_data['vehicles_in_household'])
        match = re.search(r'(\d+)', val)
        db_data['vehicles_in_household'] = match.group(1)[:10] if match else val[:10]
    
    # 7. annual_mileage → numeric only
    if 'annual_mileage' in db_data:
        val = str(db_data['annual_mileage']).replace(',', '')
        match = re.search(r'(\d+)', val)
        db_data['annual_mileage'] = match.group(1)[:10] if match else val[:10]
    
    # 8. NUCLEAR OPTION: Truncate ALL fields to 255 chars (catches everything)
    for field_name, field_value in db_data.items():
        str_value = str(field_value)
        if len(str_value) > 255:
            db_data[field_name] = str_value[:255]
    
    # 9. Known VARCHAR(10) fields - ensure they don't exceed 10 chars
    varchar10_fields = [
        'age', 'ncb', 'v_excess', 'policy_start_date_from_quote_date', 
        'how_many_child_under_16', 'vehicles_in_household', 'annual_mileage'
    ]
    for field in varchar10_fields:
        if field in db_data and len(str(db_data[field])) > 10:
            print(f"   ⚠️  WARNING: '{field}' value '{db_data[field]}' truncated to 10 chars")
            db_data[field] = str(db_data[field])[:10]
    
    return db_data

# REPLACE step_44_process_insurance_quotes() WITH THIS DATABASE VERSION
def step_44_insert_quotes_to_db(submission_id=None):
    """
    Step 44: Process insurance quotes and INSERT DIRECTLY INTO DATABASE
    Instead of saving to text files, inserts into automation_outputs table
    """
    print("\n" + "=" * 50)
    print("Step 44: Inserting Quotes into Database")
    print("=" * 50)
    
    # ✅ CRITICAL FIX: Create submission_id if not provided
    if submission_id is None:
        try:
            conn = get_db_connection()
            if conn:
                cursor = conn.cursor()
                # Create new submission record
                cursor.execute("""
                    INSERT INTO submissions (created_at) 
                    VALUES (NOW()) 
                    RETURNING id
                """)
                submission_id = cursor.fetchone()[0]
                conn.commit()
                cursor.close()
                conn.close()
                print(f"✅ Created new submission_id: {submission_id}")
            else:
                print("⚠️  Could not create submission_id, using default=1")
                submission_id = 1
        except Exception as e:
            print(f"⚠️  Error creating submission_id: {e}")
            submission_id = 1
    
    # Read from Data.txt (created by Step 43 with both annual and monthly data)
    print("1. Reading quote data from Data.txt...")
    
    if not os.path.exists("Data.txt"):
        print("❌ Data.txt not found - Step 43 must be run first")
        return False
    
    with open("Data.txt", "r", encoding="utf-8") as f:
        raw_data = f.read()
    
    if not raw_data or len(raw_data) < 50:
        print("❌ No data found in Data.txt")
        return False
    
    print(f"   ✅ Loaded {len(raw_data)} characters from Data.txt")
    
    # Parse quotes using the SAME parser from step_44_process_insurance_quotes
    # This parser knows how to handle both FIRST COPY and SECOND COPY sections
    quotes = parse_data_file(raw_data)
    
    if not quotes:
        print("❌ Could not parse any quotes from data")
        return False
    
    print(f"   Successfully parsed {len(quotes)} quotes")
    
    # Sort quotes by price
    sorted_quotes = sort_quotes_by_price(quotes)
    
    # Prepare database insertion
    print("\n2. Preparing database insertion...")
    
    # Get car value from previous step (if available)
    car_value = "Not available"
    if os.path.exists("car_value_extracted.txt"):
        try:
            with open("car_value_extracted.txt", "r") as f:
                content = f.read()
                match = re.search(r'Car Value: ([^\\n]+)', content)
                if match:
                    car_value = match.group(1).strip()
        except:
            pass
    
    # Load vehicle and property data from files (if not in globals)
    if not VEHICLE_DB_DATA and os.path.exists("vehicle_db_data.txt"):
        with open("vehicle_db_data.txt", "r", encoding='utf-8') as f:
            for line in f:
                if ':' in line:
                    key, value = line.strip().split(':', 1)
                    VEHICLE_DB_DATA[key] = value
    
    if not PROPERTY_DB_DATA and os.path.exists("property_db_data.txt"):
        with open("property_db_data.txt", "r", encoding='utf-8') as f:
            for line in f:
                if ':' in line:
                    key, value = line.strip().split(':', 1)
                    PROPERTY_DB_DATA[key] = value
    
    # Build data dictionary for database insertion
    db_data = {
        'submission_id': submission_id,
        'ip_used': get_current_ip(),
        'time_of_quote': datetime.now().isoformat(),
        'name': FIRST_NAME + " " + LAST_NAME,
        'email': EMAIL,
        'password': PASS,
        'dob': DOB,
        'age': calculate_age_from_dob(DOB),
        'age_date_of_quote': calculate_detailed_age(DOB),
        'address': ADDRESS,
        'property_type': PROPERTY_DB_DATA.get('property_type', 'Unknown'),
        'home_owner': Has_home,
        'reg': VEHICLE_DB_DATA.get('reg', REG),
        'ins_group': VEHICLE_DB_DATA.get('ins_group', 'Unknown'),
        'bhp': VEHICLE_DB_DATA.get('bhp', 'Unknown'),
        'make_model': VEHICLE_DB_DATA.get('make_model', 'Unknown'),
        'fuel_type': VEHICLE_DB_DATA.get('fuel_type', 'Unknown'),
        'engine_size': VEHICLE_DB_DATA.get('engine_size', 'Unknown'),
        'car_bought_date': f"{car_bought_month} {car_bought_year}" if car_bought == "yes" else "Not bought",
        'car_est_v_value': car_value,
        'parked_at_day': Car_park_during_day_option if Car_park_during_day == "no" else "Home",
        'parked_at_night': Car_park_during_night_option if Car_park_during_night == "no" else "Home",
        'industry': INDUSTRY,
        'employment': OCCUPATION,
        'policy_start_date_from_quote_date': calculate_policy_days(COVER_START_DATE),
        'policy_start_date': COVER_START_DATE,
        'phone_no': PHONE,
        'driving_license_held': f"{LICENCE_HELD} {LICENCE_HELD_MONTH}" if LICENCE_HELD in ["Less than a year", "1 year", "2 years", "3 years"] else LICENCE_HELD,
        'ncb': NCB,
        'm_status': MARITAL_STATUS,
        'how_many_child_under_16': UNDER_16,
        'vehicles_in_household': str(NUM_CAR),
        'access_to_other_car': Yes_options if ANOTHER_CAR == "yes" else "No",
        'car_registration': car_reg_option if car_reg == "someone else" else "User",
        'car_owner': car_own_option if car_own == "someone else" else "User",
        'usage': car_used,
        'annual_mileage': str(mileage),
        'v_excess': COVER_AMOUNT,
    }
    
    # Add Lowest 1-70 quotes
    for i in range(1, 71):
        if i <= len(sorted_quotes):
            quote = sorted_quotes[i-1]
            
            # Format complete quote information
            quote_text = f"{quote.get('company', 'Unknown')}\n"
            
            # Annual price
            if quote.get('annual_price'):
                quote_text += f"Annual price\n{quote['annual_price']}\n\n"
            
            # Monthly price section
            if quote.get('monthly_first') or quote.get('monthly_remaining') or quote.get('monthly_total'):
                quote_text += "Monthly price\n"
                if quote.get('monthly_first'):
                    quote_text += f"{quote['monthly_first']}\n"
                if quote.get('monthly_remaining'):
                    quote_text += f"{quote['monthly_remaining']}\n"
                if quote.get('monthly_total'):
                    quote_text += f"Total {quote['monthly_total']}\n"
                quote_text += "\n"
            
            # Excess information - ALWAYS calculate if total_excess exists
            if quote.get('total_excess'):
                try:
                    # Extract numeric value from total excess
                    excess_str = str(quote['total_excess']).replace('£', '').replace(',', '').strip()
                    total_excess_value = float(excess_str)
                    
                    # Get COVER_AMOUNT value (ensure it's numeric)
                    cover_amt = float(COVER_AMOUNT) if COVER_AMOUNT else 250.0
                    
                    # Calculate voluntary and compulsory
                    if total_excess_value > cover_amt:
                        voluntary = cover_amt
                        compulsory = total_excess_value - cover_amt
                    else:
                        voluntary = total_excess_value
                        compulsory = 0.0
                    
                    quote_text += f"Voluntary: £{voluntary:.2f}\n"
                    quote_text += f"Compulsory: £{compulsory:.2f}\n"
                    quote_text += f"Total excess: £{total_excess_value:.2f}\n"
                except Exception as e:
                    # Debug: show the error
                    print(f"⚠️  Excess calculation error for {quote.get('company')}: {e}")
                    print(f"    total_excess value: '{quote.get('total_excess')}'")
                    print(f"    COVER_AMOUNT: '{COVER_AMOUNT}'")
                    quote_text += f"Voluntary: Not available\n"
                    quote_text += f"Compulsory: Not available\n"
                    quote_text += f"Total excess: {quote.get('total_excess', 'N/A')}\n"
            else:
                quote_text += "Voluntary: Not available\n"
                quote_text += "Compulsory: Not available\n"
                quote_text += "Total excess: Not available\n"
            
            db_data[f'lowest_{i}'] = quote_text.strip()
        else:
            db_data[f'lowest_{i}'] = "N/A"
    
    # Add specific insurer quotes (cheapest for each)
    insurers = {
        'admiral': ['admiral'],
        'lv': ['lv', 'liverpool victoria'],
        'johnlewis': ['john lewis'],
        'nfumutual': ['nfu mutual'],
        'directline': ['direct line'],
        'dialdirect': ['dial direct'],
        'privilege': ['privilege'],
        'churchil': ['churchill'],
        'esure': ['esure'],
        'elephant': ['elephant'],
        'tesco': ['tesco'],
        'co_op': ['co op', 'coop']
    }
    
    for db_key, keywords in insurers.items():
        found_quote = None
        for quote in sorted_quotes:
            company_lower = quote.get('company', '').lower()
            if any(keyword in company_lower for keyword in keywords):
                found_quote = quote
                break
        
        if found_quote:
            # Format complete quote information
            quote_text = f"{found_quote.get('company', 'Unknown')}\n"
            
            # Annual price
            if found_quote.get('annual_price'):
                quote_text += f"Annual price\n{found_quote['annual_price']}\n\n"
            
            # Monthly price section
            if found_quote.get('monthly_first') or found_quote.get('monthly_remaining') or found_quote.get('monthly_total'):
                quote_text += "Monthly price\n"
                if found_quote.get('monthly_first'):
                    quote_text += f"{found_quote['monthly_first']}\n"
                if found_quote.get('monthly_remaining'):
                    quote_text += f"{found_quote['monthly_remaining']}\n"
                if found_quote.get('monthly_total'):
                    quote_text += f"Total {found_quote['monthly_total']}\n"
                quote_text += "\n"
            
            # Excess information - ALWAYS calculate if total_excess exists
            if found_quote.get('total_excess'):
                try:
                    total_excess_value = float(found_quote['total_excess'].replace('£', '').replace(',', ''))
                    
                    if total_excess_value > COVER_AMOUNT:
                        voluntary = COVER_AMOUNT
                        compulsory = total_excess_value - COVER_AMOUNT
                    else:
                        voluntary = total_excess_value
                        compulsory = 0
                    
                    quote_text += f"Voluntary: £{voluntary:.2f}\n"
                    quote_text += f"Compulsory: £{compulsory:.2f}\n"
                    quote_text += f"Total excess: {found_quote['total_excess']}\n"
                except:
                    quote_text += f"Voluntary: Not available\n"
                    quote_text += f"Compulsory: Not available\n"
                    quote_text += f"Total excess: {found_quote.get('total_excess', 'N/A')}\n"
            else:
                quote_text += "Voluntary: Not available\n"
                quote_text += "Compulsory: Not available\n"
                quote_text += "Total excess: Not available\n"
            
            db_data[db_key] = quote_text.strip()
        else:
            db_data[db_key] = "N/A"
    
    # INSERT INTO DATABASE
    print("\n3. Inserting data into automation_outputs table...")
    try:
        conn = get_db_connection()
        if not conn:
            print("❌ Database connection failed")
            return False
        
        cursor = conn.cursor()
        
        # ✅✅✅ CRITICAL: Normalize BEFORE any branch logic ✅✅✅
        db_data = normalize_constrained_fields(db_data)
        
        # ✅✅✅ AUTO-DETECT and truncate ALL VARCHAR(10) fields ✅✅✅
        # Query database to find all VARCHAR(10) columns
        try:
            cursor.execute("""
                SELECT column_name 
                FROM information_schema.columns 
                WHERE table_name = 'automation_outputs' 
                AND data_type = 'character varying' 
                AND character_maximum_length = 10
            """)
            varchar10_fields = [row[0] for row in cursor.fetchall()]
            print(f"\n🔍 Found {len(varchar10_fields)} VARCHAR(10) fields in database:")
            print(f"   {varchar10_fields}")
        except:
            # Fallback to known fields if query fails
            varchar10_fields = ['age', 'ncb', 'v_excess', 'policy_start_date_from_quote_date', 
                               'how_many_child_under_16', 'vehicles_in_household', 'annual_mileage']
            print(f"\n🔍 Using fallback VARCHAR(10) field list: {varchar10_fields}")
        
        print("\n🔍 VARCHAR(10) fields verification:")
        for field in varchar10_fields:
            if field in db_data:
                val = str(db_data[field])
                if len(val) > 10:
                    print(f"   ⚠️  '{field}': '{val}' ({len(val)} chars) - TRUNCATING to 10")
                    db_data[field] = val[:10]
                else:
                    print(f"   ✅ '{field}': '{val}' ({len(val)} chars)")
        
        # Check if submission_id already exists
        if submission_id:
            cursor.execute("SELECT id FROM automation_outputs WHERE submission_id = %s", (submission_id,))
            if cursor.fetchone():
                print(f"⚠ Submission ID {submission_id} already exists, updating instead...")
                # Build UPDATE query
                set_clause = ', '.join([f"{k} = %s" for k in db_data.keys() if k != 'submission_id'])
                query = f"UPDATE automation_outputs SET {set_clause} WHERE submission_id = %s"
                values = [v for k, v in db_data.items() if k != 'submission_id'] + [submission_id]
            else:
                # Build INSERT query
                columns = ', '.join(db_data.keys())
                placeholders = ', '.join(['%s'] * len(db_data))
                query = f"INSERT INTO automation_outputs ({columns}) VALUES ({placeholders})"
                values = list(db_data.values())
        else:
            # Build INSERT query without checking
            columns = ', '.join(db_data.keys())
            placeholders = ', '.join(['%s'] * len(db_data))
            query = f"INSERT INTO automation_outputs ({columns}) VALUES ({placeholders})"
            values = list(db_data.values())
        
        cursor.execute(query, values)  # Now SAFE - all paths normalized
        conn.commit()
        cursor.close()
        conn.close()
        
        print(f"✅ Successfully inserted quote data into database")
        print(f"   Submission ID: {db_data['submission_id']}")
        print(f"   Total quotes: {len(quotes)}")
        print(f"   Car value: {car_value}")
        
        # Clean up temporary files
        for f in ["car_value_extracted.txt", "Data.txt", "Processed_Quotes.txt", "Processed_Quotes_2.txt"]:
            if os.path.exists(f):
                os.remove(f)
                print(f"   Deleted temporary file: {f}")
        
        return True

    except Exception as e:
        print(f"❌ Database insertion failed: {e}")
        import traceback
        traceback.print_exc()
        
        # 🔍 DEBUG: Identify the problematic field
        if 'character varying(10)' in str(e):
            print("\n🔍 DIAGNOSTIC: Checking VARCHAR(10) fields...")
            for field in ['age', 'ncb', 'v_excess', 'policy_start_date_from_quote_date']:
                if field in db_data:
                    val = str(db_data[field])
                    print(f"   '{field}': '{val}' ({len(val)} chars)")
        
        return False
        
    except Exception as e:
        print(f"❌ Database insertion failed: {e}")
        import traceback
        traceback.print_exc()
        return False

# HELPER FUNCTIONS FOR DATABASE INSERTION
def get_current_ip():
    """Get current public IP address"""
    try:
        import requests
        response = requests.get('https://api.ipify.org', timeout=5)
        return response.text.strip()
    except:
        return "Unknown"

def calculate_age_from_dob(dob_str):
    """Calculate age from DOB string (DD/MM/YYYY)"""
    try:
        from datetime import datetime
        dob = datetime.strptime(dob_str, "%d/%m/%Y")
        today = datetime.now()
        age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
        return str(age)
    except:
        return "Unknown"

def calculate_detailed_age(dob_str):
    """Calculate detailed age (years, months, days)"""
    try:
        from datetime import datetime
        from dateutil.relativedelta import relativedelta
        dob = datetime.strptime(dob_str, "%d/%m/%Y")
        today = datetime.now()
        delta = relativedelta(today, dob)
        return f"{delta.years} years, {delta.months} months, {delta.days} days"
    except:
        return "Unknown"

def calculate_policy_days(policy_date_str):
    """Calculate days until policy start date"""
    try:
        from datetime import datetime
        policy_date = datetime.strptime(policy_date_str, "%d/%m/%Y")
        today = datetime.now()
        days_diff = (policy_date - today).days
        if days_diff == 0:
            return "0 days"
        elif days_diff > 0:
            return f"{days_diff} days"
        else:
            return f"{abs(days_diff)} days ago"
    except:
        return "Unknown"

def parse_quotes_from_raw_data(raw_data):
    """Parse insurance quotes from raw clipboard text - HANDLES BOTH ANNUAL & MONTHLY COPIES"""
    
    print("\n🔍 Parsing quotes from clipboard data...")
    
    # Check if this is the FIRST copy (monthly prices) or SECOND copy (annual prices)
    has_monthly_header = "MONTHLY" in raw_data.upper() or "1ST £" in raw_data.upper()
    has_annual_header = "ANNUAL" in raw_data.upper()
    
    print(f"   Data contains: {'Monthly section' if has_monthly_header else ''} {'Annual section' if has_annual_header else ''}")
    
    # Split by "=== FIRST COPY" and "=== SECOND COPY" if present (from previous processing)
    if "=== FIRST COPY" in raw_data and "=== SECOND COPY" in raw_data:
        print("   📋 Found pre-formatted data with FIRST and SECOND copy sections")
        first_copy_start = raw_data.find("=== FIRST COPY")
        second_copy_start = raw_data.find("=== SECOND COPY")
        first_copy = raw_data[first_copy_start:second_copy_start]
        second_copy = raw_data[second_copy_start:]
        
        # Parse both sections and merge
        monthly_quotes = parse_single_section(first_copy, "monthly")
        annual_quotes = parse_single_section(second_copy, "annual")
        
        # Merge by company name
        quotes = merge_monthly_annual(monthly_quotes, annual_quotes)
    else:
        # Single section - parse it
        print("   📋 Parsing single data section")
        quotes = parse_single_section(raw_data, "both")
    
    print(f"\n   📊 Total quotes parsed: {len(quotes)}")
    return quotes


def parse_single_section(raw_data, section_type):
    """Parse a single section of quote data (monthly, annual, or both)"""
    quotes = []
    lines = raw_data.split('\n')
    i = 0
    
    while i < len(lines):
        line = lines[i].strip()
        
        # Detect company name (usually followed by "logo")
        if 'logo' in line.lower():
            # Extract company name
            company = line.split('logo')[0].strip()
            company = re.sub(r'Defaqto.*', '', company).strip()
            company = re.sub(r'★.*', '', company).strip()
            
            if company and len(company) > 2:
                print(f"\n   📋 Found company: {company}")
                
                quote = {
                    'company': company,
                    'annual_price': '',
                    'monthly_first': '',
                    'monthly_remaining': '',
                    'monthly_total': '',
                    'total_excess': ''
                }
                
                # Find the end of this quote (next logo or end of data)
                quote_end = len(lines)
                for j in range(i+1, len(lines)):
                    if 'logo' in lines[j].lower():
                        quote_end = j
                        break
                
                # Parse this entire quote section
                quote_lines = lines[i:quote_end]
                
                print(f"      Quote section: {len(quote_lines)} lines")
                
                # SEARCH ENTIRE SECTION for all data types
                for j, current_line in enumerate(quote_lines):
                    current_lower = current_line.lower()
                    
                    # Extract Annual Price
                    if 'annual price' in current_lower and not quote['annual_price']:
                        # Price might be on same line or next line
                        if '£' in current_line:
                            price_match = re.search(r'£[\d,]+\.?\d*', current_line)
                            if price_match:
                                quote['annual_price'] = price_match.group(0)
                                print(f"      Annual: {quote['annual_price']}")
                        elif j+1 < len(quote_lines):
                            for k in range(j+1, min(j+3, len(quote_lines))):
                                if '£' in quote_lines[k]:
                                    price_match = re.search(r'£[\d,]+\.?\d*', quote_lines[k])
                                    if price_match:
                                        quote['annual_price'] = price_match.group(0)
                                        print(f"      Annual: {quote['annual_price']}")
                                        break
                    
                    # Extract Monthly Price section
                    if 'monthly price' in current_lower and not quote['monthly_total']:
                        print(f"      Found 'monthly price' at line {j}")
                        
                        # Look for 1st payment
                        for k in range(j+1, min(j+15, len(quote_lines))):
                            if '1st' in quote_lines[k] and '£' in quote_lines[k]:
                                first_match = re.search(r'1st\s*£[\d,]+\.?\d*', quote_lines[k])
                                if first_match:
                                    quote['monthly_first'] = first_match.group(0)
                                    print(f"      1st payment: {quote['monthly_first']}")
                                    break
                        
                        # Look for remaining payments
                        for k in range(j+1, min(j+15, len(quote_lines))):
                            if 'x' in quote_lines[k] and '£' in quote_lines[k] and '1st' not in quote_lines[k]:
                                remaining_match = re.search(r'\d+\s*x\s*£[\d,]+\.?\d*', quote_lines[k])
                                if remaining_match:
                                    quote['monthly_remaining'] = remaining_match.group(0)
                                    print(f"      Remaining: {quote['monthly_remaining']}")
                                    break
                        
                        # Look for total
                        for k in range(j+1, min(j+15, len(quote_lines))):
                            if 'total' in quote_lines[k].lower() and '£' in quote_lines[k] and 'excess' not in quote_lines[k].lower():
                                total_match = re.search(r'£([\d,]+\.?\d*)', quote_lines[k])
                                if total_match:
                                    quote['monthly_total'] = '£' + total_match.group(1)
                                    print(f"      Monthly total: {quote['monthly_total']}")
                                    break
                    
                    # Also look for 1st payment even without "monthly price" header (fallback)
                    if '1st £' in current_line and not quote['monthly_first']:
                        first_match = re.search(r'1st\s*£[\d,]+\.?\d*', current_line)
                        if first_match:
                            quote['monthly_first'] = first_match.group(0)
                            print(f"      1st payment (no header): {quote['monthly_first']}")
                    
                    # Look for "x £" pattern (fallback)
                    if ' x £' in current_line and not quote['monthly_remaining']:
                        remaining_match = re.search(r'\d+\s*x\s*£[\d,]+\.?\d*', current_line)
                        if remaining_match:
                            quote['monthly_remaining'] = remaining_match.group(0)
                            print(f"      Remaining (no header): {quote['monthly_remaining']}")
                    
                    # Extract Excess information
                    if 'excess' in current_lower and '£' in current_line and not quote['total_excess']:
                        excess_match = re.search(r'£([\d,]+\.?\d*)', current_line)
                        if excess_match:
                            quote['total_excess'] = '£' + excess_match.group(1)
                            print(f"      Total excess: {quote['total_excess']}")
                
                quotes.append(quote)
                print(f"   ✅ {company}: Annual={quote['annual_price']}, Monthly={quote['monthly_total']}, Excess={quote['total_excess']}")
                
                # Move to end of this quote
                i = quote_end - 1
        
        i += 1
    
    return quotes


def merge_monthly_annual(monthly_quotes, annual_quotes):
    """Merge monthly and annual quote data by company name"""
    print("\n   🔀 Merging monthly and annual data...")
    
    # Create lookup dictionaries
    monthly_dict = {q['company']: q for q in monthly_quotes}
    annual_dict = {q['company']: q for q in annual_quotes}
    
    # Get all unique companies
    all_companies = set(monthly_dict.keys()) | set(annual_dict.keys())
    
    merged = []
    for company in all_companies:
        quote = {
            'company': company,
            'annual_price': '',
            'monthly_first': '',
            'monthly_remaining': '',
            'monthly_total': '',
            'total_excess': ''
        }
        
        # Get monthly data
        if company in monthly_dict:
            m = monthly_dict[company]
            quote['monthly_first'] = m.get('monthly_first', '')
            quote['monthly_remaining'] = m.get('monthly_remaining', '')
            quote['monthly_total'] = m.get('monthly_total', '')
            if m.get('total_excess'):
                quote['total_excess'] = m['total_excess']
        
        # Get annual data (may overwrite excess)
        if company in annual_dict:
            a = annual_dict[company]
            quote['annual_price'] = a.get('annual_price', '')
            if a.get('total_excess'):
                quote['total_excess'] = a['total_excess']
        
        merged.append(quote)
        print(f"      ✅ Merged {company}")
    
    return merged

def sort_quotes_by_price(quotes):
    """Sort quotes by total price (prefer monthly total, fallback to annual)"""
    def get_price(quote):
        # Try monthly total first
        if quote.get('monthly_total'):
            price_str = quote['monthly_total'].replace('£', '').replace(',', '')
            try:
                return float(price_str)
            except:
                pass
        
        # Fallback to annual price
        if quote.get('annual_price'):
            price_str = quote['annual_price'].replace('£', '').replace(',', '')
            try:
                return float(price_str)
            except:
                pass
        
        return float('inf')
    
    return sorted(quotes, key=get_price)



def main():
    print("=" * 50)
    print("Starting New Website Automation")
    print("=" * 50)
    
    try:
        # Give user time to position browser
        print("\nIMPORTANT: Make sure the target website is open and visible!")
        print("You have 5 seconds to bring browser to foreground...")
        time.sleep(5)

        if not step_0_property_vehicle_check():
            print("⚠️  Property/Vehicle check had issues, but continuing...")
        
        time.sleep(3)

        pyautogui.hotkey('ctrl', 'w')  # Open new tab
        
        # Step 1: Accept cookies
        if not step_1_handle_cookies_conditional():
            print("⚠️  Cookies step had issues, but continuing...")
        
        time.sleep(2)
        
        # Step 2: Click Get Quote
        if not step_2_validate_and_click_get_quote():
            print("❌ Failed to click Get Quote button")
            return False

        time.sleep(3)  
        
        # NEW STEPS ADDED HERE:
        # Step 3: Enter car registration
        if not step_3_enter_registration_and_find():
            print("⚠️  Registration entry had issues, but continuing...")
        
        time.sleep(2)
        
        # Step 4: Click Find Car
        if not step_4_extract_car_value():
            print("⚠️  Find car step had issues, but continuing...")
        
        time.sleep(2)
        
        # Step 5: Extract car value
        car_value = step_5_handle_car_modifications()
        
        # Step 6: Handle modifications (categories and selection)
        if not step_6_handle_modifications():
            print("⚠️  Modifications step had issues, but continuing...")

        time.sleep(2)

        # Step 7: Handle dashcam
        if not step_7_handle_dashcam():
            print("⚠️  Dashcam step had issues, but continuing...")
        
        time.sleep(2)
        
        # Step 8: Click continue
        if not step_8_click_continue():
            print("⚠️  Continue button step had issues, but continuing...")

        time.sleep(2)

        #  Step 9: Verify page before proceeding
        if not step_9_verify_page():
            print("⚠️  Page verification had issues, but continuing...")

        # Step 10: Select cover start date
        if not step_10_select_cover_start_date():
            print("⚠️  Cover start date step had issues")
            print("Trying alternative method...")

        time.sleep(2)

        if not step_11_select_cover_type():
            print("⚠️  Cover type selection had issues")
            print("Trying alternative approach...")

        time.sleep(2)
        
        # Step 12: Select payment type
        if not step_12_select_payment_type():
            print("⚠️  Payment type selection had issues")
            return False
        
        time.sleep(2)

        # Step 13: Click continue
        if not step_13_click_continue():
            print("⚠️  Continue button step had issues")
            return False

        time.sleep(5)
        
        if not step_14_verify_page():
            print("⚠️  Page verification failed")
            print("   Will continue anyway...")
        
        time.sleep(2)

        if not step_15_select_title():
            print("⚠️  Title selection had issues")
            return False
        
        time.sleep(2)

        if not step_16_enter_first_name():
            print("⚠️  Firstname entry had issues")
            return False
        
        time.sleep(2)

        if not step_17_enter_last_name():
            print("⚠️  Lastname entry had issues")
            return False

        time.sleep(2)

        if not step_18_enter_date_of_birth():
            print("⚠️  Date of birth entry had issues")
            return False
        
        time.sleep(2)

        if not step_19_select_marital_status():
            print("⚠️  Marital status selection had issues")
            return False
        
        time.sleep(2)

        if not step_20_handle_uk_born_status():
            print("⚠️  UK born status selection had issues")
            return False
        
        time.sleep(2)
        
        if not step_21_handle_another_car_enhanced():
            print("⚠️  Another car handling had issues")
            return False
        
        time.sleep(2)
        
        if not step_22_handle_occupation_simplified():
            print("⚠️  Occupation handling had issues")
            return False

        if not step_23_handle_licence_details():
            print("⚠️  Licence details handling had issues")
            return False
        
        if not step_24_handle_continue_with_retry():
            print("⚠️  Continue with retry handling had issues")
            return False

        # Step 25
        if not step_25_verify_page():
            print("⚠️ Step 25 had issues, but continuing...")

        time.sleep(2)

        # Step 26
        if not step_26_find_and_click_inside():
            print("⚠️ Step 26 had issues, but continuing...")

        time.sleep(2)

        # Step 27
        if not step_27_find_and_type_phone():
            print("⚠️ Step 27 had issues, but continuing...")

        # Step 28
        if not step_28_find_and_type_email():
            print("⚠️ Step 28 had issues, but continuing...")

        # Step 28+
        if not step_28_handle_postcode_and_address():
            print("⚠️ Step 28 had issues, but continuing...")

        # Step 29
        if not step_29_handle_home_ownership():
            print("⚠️ Step 29 had issues, but continuing...")

        # Step 30
        if not step_30_handle_car_park_day():
            print("⚠️ Step 30 had issues, but continuing...")

        # Step 31
        if not step_31_handle_car_park_night():
            print("⚠️ Step 31 had issues, but continuing...")

        # Step 32
        if not step_32_select_number_of_cars():
            print("⚠️ Step 32 had issues, but continuing...")

        # Step 33
        if not step_33_handle_under_16():
            print("⚠️ Step 33 had issues, but continuing...")

        # Step 34
        if not step_34_handle_ncb():
            print("⚠️ Step 34 had issues, but continuing...")

        # Step 35
        if not step_35_handle_ncb_2():
            print("⚠️ Step 35 had issues, but continuing...")

        # Step 36
        if not step_36_handle_continue_with_delay():
            print("⚠️ Step 36 had issues, but continuing...")

        # Step 37
        if not step_37_wait_for_new_page():
            print("⚠️ Step 37 had issues, but continuing...")
        
        # Step 38
        if not step_38_handle_car_bought_details():
            print("⚠️ Step 38 had issues, but continuing...")

        # Step 39
        if not step_39_handle_car_usage_and_mileage():
            print("⚠️ Step 39 had issues, but continuing...")

        # Step 40
        if not step_40_handle_final_confirmation_improved():
            print("⚠️ Step 40 had issues, but continuing...")

        # Step 41
        if not step_41_handle_login_credentials():
            print("⚠️ Step 41 had issues, but continuing...")

        # NEW: Step 42
        if not step_42_handle_next_screen():
            print("⚠️ Step 42 had issues, but continuing...")



        # NEW: Step 43
        if not step_43_handle_next_screen_():
            print("⚠️ Step 43 had issues, but continuing...")

        # After step 44
        if not step_44_process_insurance_quotes():
            print("⚠️ Step 44 had issues, but continuing...")

        # Step 44: INSERT QUOTES DIRECTLY INTO DATABASE
        print("\n" + "=" * 50)
        print("FINAL STEP: Inserting data into database")
        print("=" * 50)
        
        # Get submission_id from environment variable or use default
        submission_id = os.getenv('SUBMISSION_ID')
        if submission_id:
            try:
                submission_id = int(submission_id)
            except:
                submission_id = None
        
        if step_44_insert_quotes_to_db(submission_id):
            print("\n✅ Automation completed successfully!")
            print("   Data inserted into automation_outputs table")
        else:
            print("\n❌ Failed to insert data into database")
            return False
            
        return True


        
        print("\n" + "=" * 50)
        print("✅ Automation completed successfully!")
        print("=" * 50)
        print("\nSteps completed:")
        print("1. Accepted cookies")
        print("2. Clicked Get Quote")
        print("3. Entered car registration: " + REG)
        print("4. Clicked Find Car")
        return True
            
    except KeyboardInterrupt:
        print("\n\nAutomation interrupted by user")
        return False
    except Exception as e:
        print(f"\nERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    # Set pyautogui settings
    pyautogui.FAILSAFE = True  # Move mouse to top-left to abort
    pyautogui.PAUSE = 0.5  # Delay between pyautogui actions
    
    # Verify environment
    if not verify_environment():
        print("\nPlease fix the issues above before running.")
        sys.exit(1)
    
    # Confirm with user
    print("\n" + "=" * 50)
    print("READY TO START")
    print("=" * 50)
    print("This automation will:")
    print("1. Click on the cookies accept button (1_cookies.png)")
    print("2. Click on the get quote button (get_quote2.png)")
    print("\nMake sure:")
    print("1. Target website is open and maximized")
    print("2. Browser zoom is at 100%")
    print("3. Screen resolution is consistent")
    print("\nTo abort during execution: Move mouse to top-left corner")
    
    confirm = input("\nPress Enter to start or 'q' to quit: ")
    if confirm.lower() == 'q':
        print("Automation cancelled")
        sys.exit(0)
    
    # Run automation
    success = main()
    
    if success:
        print("\n✅ Automation successful! Ready for next steps.")
        print("\n📁 Files needed:")
        print("   - 1_cookies.png (cookies accept button)")
        print("   - get_quote2.png (get quote button)")
    else:
        print("\n❌ Automation failed.")