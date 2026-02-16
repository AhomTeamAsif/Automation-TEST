#!/usr/bin/env python3
"""
confused_webshare.py - Working version with Webshare proxy
"""
# Host
# 89.213.72.181
# port 
# 12323
# Username
# 14a821bda6ef9
# Password
# c9e0188aa1

import os
import time
import random

# ========== CONFIGURATION ==========
WEBSHARE_USERNAME = "14a821bda6ef9"
WEBSHARE_PASSWORD = "c9e0188aa1"
WEBSHARE_PROXY_HOST = "89.213.72.181"
WEBSHARE_PROXY_PORT = "12323"
# ===================================

def test_proxy_directly():
    """Test Webshare proxy directly to verify credentials"""
    import requests
    from requests.auth import HTTPProxyAuth
    
    proxy_url = f"http://{WEBSHARE_USERNAME}:{WEBSHARE_PASSWORD}@{WEBSHARE_PROXY_HOST}:{WEBSHARE_PROXY_PORT}"
    
    print(f"🧪 Testing proxy directly: {WEBSHARE_USERNAME}:*****@{WEBSHARE_PROXY_HOST}:{WEBSHARE_PROXY_PORT}")
    
    try:
        response = requests.get(
            'https://ipv4.webshare.io/',
            proxies={'http': proxy_url, 'https': proxy_url},
            auth=HTTPProxyAuth(WEBSHARE_USERNAME, WEBSHARE_PASSWORD),
            timeout=10
        )
        print(f"✅ Direct proxy test successful!")
        print(f"   Response: {response.text[:100]}")
        return True
    except Exception as e:
        print(f"❌ Direct proxy test failed: {e}")
        return False

def open_confused_with_seleniumwire():
    """Open confused.com using selenium-wire with Webshare proxy"""
    
    # Build Webshare proxy URL
    proxy_url = f"http://{WEBSHARE_USERNAME}:{WEBSHARE_PASSWORD}@{WEBSHARE_PROXY_HOST}:{WEBSHARE_PROXY_PORT}"
    
    print("\n" + "="*50)
    print(f"🌐 PROXY: {WEBSHARE_PROXY_HOST}:{WEBSHARE_PROXY_PORT}")
    print(f"📍 COUNTRY: GB (from username)")
    print(f"👤 AUTH: {WEBSHARE_USERNAME}")
    print("="*50)
    
    try:
        from seleniumwire import webdriver
        from selenium.webdriver.chrome.options import Options
        
        print("\n🚀 Launching browser with selenium-wire...")
        
        # Chrome options
        options = Options()
        options.add_argument('--start-maximized')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-blink-features=AutomationControlled')
        
        # Selenium-wire options for authenticated proxy
        seleniumwire_options = {
            'proxy': {
                'http': proxy_url,
                'https': proxy_url,
                'no_proxy': 'localhost,127.0.0.1'
            },
            'verify_ssl': False,
            'suppress_connection_errors': False
        }
        
        # Launch browser
        driver = webdriver.Chrome(
            options=options,
            seleniumwire_options=seleniumwire_options
        )
        
        # Remove automation detection
        driver.execute_script("""
            Object.defineProperty(navigator, 'webdriver', {
                get: () => undefined
            });
        """)
        
        print("✅ Browser launched")
        
        # Verify proxy is ACTUALLY working
        print("\n🔍 Verifying proxy connection...")
        
        # Method 1: Check with ipify
        driver.get("https://api.ipify.org?format=json")
        time.sleep(3)
        
        import re
        page_text = driver.page_source
        ip_match = re.search(r'"ip"\s*:\s*"([\d\.]+)"', page_text)
        
        if ip_match:
            current_ip = ip_match.group(1)
            print(f"📡 Detected IP: {current_ip}")
            
            if current_ip == "114.130.157.74":
                print("❌ PROXY FAILED: Still showing your local IP!")
                print("   The proxy authentication is not working.")
                
                # Debug: Check what requests are going through
                print("\n🔍 Debugging request flow...")
                for request in driver.requests:
                    if "ipify" in request.url:
                        print(f"   Request URL: {request.url}")
                        print(f"   Response status: {request.response.status_code if request.response else 'No response'}")
                        break
            else:
                print(f"✅ SUCCESS! Using proxy IP: {current_ip}")
        else:
            print(f"⚠ Could not parse IP from response")
        
        # Method 2: Check with Webshare location
        print("\n📍 Checking location with Webshare...")
        driver.get("https://ipv4.webshare.io/")
        time.sleep(3)
        location_text = driver.find_element("tag name", "body").text
        print(f"   Location response: {location_text[:100]}")
        
        # Open confused.com
        print("\n🌐 Opening confused.com...")
        driver.get("https://www.confused.com/")
        time.sleep(4)
        
        print(f"\n✅ Page loaded!")
        print(f"📝 Title: {driver.title}")
        
        print("\n" + "="*50)
        print("💡 Browser is now under your control.")
        print("="*50)
        
        # Keep script running
        try:
            input("\nPress Enter to close browser...")
        except KeyboardInterrupt:
            pass
        finally:
            driver.quit()
            print("\n👋 Browser closed")
            
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()

def main():
    """Main entry point"""
    print("\n" + "="*50)
    print("CONFUSED.COM WITH WEBSHARE PROXY")
    print("="*50)
    
    # Test proxy first
    print("\n1. Testing proxy credentials...")
    if not test_proxy_directly():
        print("\n❌ Proxy test failed. Possible issues:")
        print("   - Wrong username/password")
        print("   - Account expired")
        print("   - Proxy server unavailable")
        print("   - No access to GB location")
        return
    
    # Open browser
    print("\n2. Opening browser...")
    open_confused_with_seleniumwire()

if __name__ == "__main__":
    # Check and install requirements
    try:
        from seleniumwire import webdriver
    except ImportError:
        print("Installing selenium-wire...")
        import subprocess
        subprocess.run(["pip3", "install", "selenium-wire", "selenium"], 
                      capture_output=True, text=True)
    
    main()