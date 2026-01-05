#!/usr/bin/env python3
"""
Quick Setup Script for EmailAgentCore
======================================
Automates the initial setup process.

Usage: python setup.py
"""

import os
import sys
import subprocess
from pathlib import Path


def print_header(text):
    """Print a formatted header"""
    print("\n" + "=" * 70)
    print(f"  {text}")
    print("=" * 70 + "\n")


def print_success(text):
    """Print success message"""
    print(f"✅ {text}")


def print_error(text):
    """Print error message"""
    print(f"❌ {text}")


def print_info(text):
    """Print info message"""
    print(f"ℹ️  {text}")


def check_python_version():
    """Check if Python version is 3.8 or higher"""
    print_header("Checking Python Version")
    
    version = sys.version_info
    print(f"Python version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print_error("Python 3.8 or higher is required!")
        print_info("Please upgrade Python and try again.")
        return False
    
    print_success("Python version is compatible")
    return True


def check_venv():
    """Check if virtual environment exists"""
    print_header("Checking Virtual Environment")
    
    venv_path = Path("venv")
    if venv_path.exists():
        print_success("Virtual environment found")
        return True
    
    print_info("Virtual environment not found. Creating...")
    try:
        subprocess.run([sys.executable, "-m", "venv", "venv"], check=True)
        print_success("Virtual environment created successfully")
        return True
    except subprocess.CalledProcessError as e:
        print_error(f"Failed to create virtual environment: {e}")
        return False


def get_venv_python():
    """Get the path to the Python executable in the virtual environment"""
    if sys.platform == "win32":
        return Path("venv/Scripts/python.exe")
    return Path("venv/bin/python")


def install_dependencies():
    """Install required Python packages"""
    print_header("Installing Dependencies")
    
    venv_python = get_venv_python()
    
    if not venv_python.exists():
        print_error("Virtual environment Python not found!")
        return False
    
    try:
        print_info("Installing packages from requirements.txt...")
        subprocess.run([
            str(venv_python), "-m", "pip", "install", "--upgrade", "pip"
        ], check=True)
        
        subprocess.run([
            str(venv_python), "-m", "pip", "install", "-r", "requirements.txt"
        ], check=True)
        
        print_success("All dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print_error(f"Failed to install dependencies: {e}")
        return False


def setup_env_file():
    """Set up the .env file with API key"""
    print_header("Setting Up Environment Variables")
    
    env_path = Path(".env")
    
    if env_path.exists():
        print_info(".env file already exists")
        response = input("Do you want to update your OpenAI API key? (y/n): ").strip().lower()
        if response not in ['y', 'yes']:
            print_info("Keeping existing .env file")
            return True
    
    print("\nYou need an OpenAI API key to use this application.")
    print("Get one at: https://platform.openai.com/api-keys\n")
    
    api_key = input("Enter your OpenAI API key (or press Enter to skip): ").strip()
    
    if not api_key:
        print_info("Skipping API key setup. You'll need to add it manually to .env file")
        if not env_path.exists():
            with open(env_path, 'w') as f:
                f.write('# OpenAI API Configuration\n')
                f.write('OPENAI_API_KEY="your-api-key-here"\n')
        return True
    
    with open(env_path, 'w') as f:
        f.write('# OpenAI API Configuration\n')
        f.write(f'OPENAI_API_KEY="{api_key}"\n')
    
    print_success("API key saved to .env file")
    return True


def create_data_directory():
    """Create the data directory for profiles and history"""
    print_header("Setting Up Data Directory")
    
    data_path = Path("data")
    
    if data_path.exists():
        print_success("Data directory already exists")
        return True
    
    try:
        data_path.mkdir(exist_ok=True)
        print_success("Data directory created")
        
        # Create empty JSON files
        profiles_path = data_path / "recipient_profiles.json"
        history_path = data_path / "email_history.json"
        
        if not profiles_path.exists():
            with open(profiles_path, 'w') as f:
                f.write('{}')
        
        if not history_path.exists():
            with open(history_path, 'w') as f:
                f.write('{"emails": []}')
        
        print_success("Data files initialized")
        return True
    except Exception as e:
        print_error(f"Failed to create data directory: {e}")
        return False


def verify_installation():
    """Verify that everything is set up correctly"""
    print_header("Verifying Installation")
    
    venv_python = get_venv_python()
    
    try:
        # Test imports
        result = subprocess.run([
            str(venv_python), "-c",
            "import agent.email_agent; import agent.email_classifier; import openai; print('OK')"
        ], capture_output=True, text=True, check=True)
        
        if "OK" in result.stdout:
            print_success("All modules can be imported successfully")
            return True
        else:
            print_error("Import verification failed")
            return False
    except subprocess.CalledProcessError as e:
        print_error(f"Verification failed: {e}")
        print_info("Check that all dependencies are installed correctly")
        return False


def print_next_steps():
    """Print next steps for the user"""
    print_header("Setup Complete! 🎉")
    
    print("Next steps:\n")
    print("1. Activate the virtual environment:")
    if sys.platform == "win32":
        print("   venv\\Scripts\\activate")
    else:
        print("   source venv/bin/activate")
    
    print("\n2. Customize your persona:")
    print("   Edit config/persona_config.yaml with your information")
    
    print("\n3. Run the application:")
    print("   python main_enhanced.py")
    
    print("\n4. Check the documentation:")
    print("   - QUICKSTART.md for user guide")
    print("   - ENHANCEMENTS.md for technical details")
    print("   - README.md for overview")
    
    print("\n" + "=" * 70)
    print("Happy Emailing! 📧")
    print("=" * 70 + "\n")


def main():
    """Main setup function"""
    print("\n" + "=" * 70)
    print("  EmailAgentCore v2.0 - Setup Script")
    print("=" * 70 + "\n")
    
    # Run setup steps
    steps = [
        ("Checking Python version", check_python_version),
        ("Setting up virtual environment", check_venv),
        ("Installing dependencies", install_dependencies),
        ("Configuring environment variables", setup_env_file),
        ("Creating data directory", create_data_directory),
        ("Verifying installation", verify_installation),
    ]
    
    for step_name, step_func in steps:
        if not step_func():
            print_error(f"Setup failed at: {step_name}")
            print_info("Please fix the error and run setup.py again")
            sys.exit(1)
    
    # Print next steps
    print_next_steps()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nSetup cancelled by user")
        sys.exit(1)
    except Exception as e:
        print_error(f"Unexpected error: {e}")
        sys.exit(1)
