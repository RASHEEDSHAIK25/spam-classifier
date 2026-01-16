@echo off
REM SMS Spam Classifier - Command Menu
REM Run this file to see all available commands

echo.
echo ========================================
echo SMS SPAM CLASSIFIER - COMMANDS
echo ========================================
echo.
echo Choose an option:
echo.
echo 1. Train Model            python train_model.py
echo 2. Test Model             python test_model.py
echo 3. Run Web App             streamlit run spam_classifer.py
echo 4. Verify Setup            python verify_setup.py
echo 5. Open Jupyter Notebook   jupyter notebook "text classification.ipynb"
echo 6. View README             start README.md
echo 7. View Setup Guide        start SETUP_GUIDE.md
echo 8. View Project Status     start PROJECT_STATUS.md
echo.
echo Or run the full app (quickest):
echo    - Double-click run.bat
echo    - Or run: streamlit run spam_classifer.py
echo.
echo ========================================
echo QUICK COMMANDS
echo ========================================
echo.
echo To get started, run any of these commands in PowerShell:
echo.
echo # Full setup and run:
echo streamlit run spam_classifer.py
echo.
echo # Or for complete setup with training:
echo python train_model.py
echo streamlit run spam_classifer.py
echo.
echo ========================================
echo.
pause
