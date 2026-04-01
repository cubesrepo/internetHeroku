**Hello**🖐 **Automated Testing for The Internet Heroku Website with Playwright, Pytest, POM, Allure Reports, and Jenkins Pipeline**

This project automates testing of The Internet Herokuapp application, covering a wide range of UI interactions and web features. It is built to validate both standard workflows and edge-case scenarios.

Instead of only validating the happy path, tests cover multiple edge cases to ensure the system behaves correctly under various situations
such as:
   - Logging in with valid and invalid credentials via Basic Auth and Form Authentication 
   - Verifying dynamic controls behavior including enable/disable and add/remove interactions 
   - Handling dynamic loading scenarios with hidden and rendered elements 
   - Performing drag and drop, hover, and context menu interactions 
   - Testing file upload and file download functionality 
   - Validating JavaScript alerts, confirmations, and prompts 
   - Navigating iFrames and multiple browser windows 
   - Interacting with a horizontal slider and jQuery UI elements 
   - Verifying floating menu visibility and entry ad modal behavior 
   - Handling key presses and capturing input responses 
   - Validating status codes for various HTTP responses 
   - Testing a challenging DOM with dynamic element attributes
___________________________________________

🎯 **Pre-requisites:**
- Python 3.11.9
- Any browsers(Chrome, Firefox, Edge)
- Browsers: Chrome, Firefox, Edge 
- Playwright installed (pip install playwright)
___________________________________________

▶ **Test Execution**

Run commands: 
1. Install Dependecies:

       pip install -r utilities/requirements.txt
2. Install Playwright browsers:

       playwright install
2. Run the test with Allure report:

       pytest -v --alluredir=reports/allure-result
   or specifying browser

       pytest -v --alluredir=reports/allure-result
    

**To run this on jenkins**
1. Add item name, click Pipeline and click OK
   <br>
   ![img.png](img.png) 
2. Scroll down and navigate to Pipeline then select "pipeline script from SCM" > Select Git > Paste the Repo URL and click Apply and Save
   <br>
   ![img_1.png](img_1.png)
3. Click build now
   <br>
   ![img_2.png](img_2.png)



    
   
   
    