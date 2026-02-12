#!/usr/bin/env python3
"""
Google Cloud Storage Validation Tool
Validates GCS credentials and environment setup.
"""

import subprocess
import sys
import os
import time
from pathlib import Path

def check_command_exists(command):
    """Check if a command exists in PATH"""
    try:
        subprocess.run([command, '--version'],
                      capture_output=True,
                      check=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False

def run_command(command, capture=True):
    """Run a command and return output"""
    try:
        if capture:
            result = subprocess.run(command,
                                  shell=True,
                                  capture_output=True,
                                  text=True,
                                  timeout=30)
            return result.returncode == 0, result.stdout.strip(), result.stderr.strip()
        else:
            result = subprocess.run(command, shell=True, timeout=30)
            return result.returncode == 0, "", ""
    except subprocess.TimeoutExpired:
        return False, "", "Command timed out"
    except Exception as e:
        return False, "", str(e)

def check_python_packages():
    """Check required Python packages"""
    print("🐍 Checking Python packages...")

    required_packages = [
        'google-cloud-storage',
        'requests',
        'pathlib'
    ]

    missing_packages = []

    for package in required_packages:
        try:
            if package == 'google-cloud-storage':
                import google.cloud.storage
                print(f"  ✅ {package} - installed")
            elif package == 'requests':
                import requests
                print(f"  ✅ {package} - installed")
            elif package == 'pathlib':
                import pathlib
                print(f"  ✅ {package} - installed")
        except ImportError:
            print(f"  ❌ {package} - missing")
            missing_packages.append(package)

    if missing_packages:
        print(f"\n📦 Install missing packages:")
        print(f"pip install {' '.join(missing_packages)}")
        return False

    return True

def check_gcloud_cli():
    """Check Google Cloud CLI installation and authentication"""
    print("\n🔧 Checking Google Cloud CLI...")

    # Check if gcloud is installed
    if not check_command_exists('gcloud'):
        print("  ❌ Google Cloud CLI not installed")
        print("  📥 Install from: https://cloud.google.com/sdk/docs/install")
        return False

    print("  ✅ Google Cloud CLI installed")

    # Check gcloud version
    success, version, error = run_command('gcloud version')
    if success:
        first_line = version.split('\n')[0] if version else "Unknown version"
        print(f"  📋 Version: {first_line}")

    # Check authentication status
    print("\n🔑 Checking authentication...")
    success, accounts, error = run_command('gcloud auth list --filter=status:ACTIVE --format="value(account)"')

    if success and accounts:
        print(f"  ✅ Authenticated as: {accounts}")
    else:
        print("  ❌ Not authenticated")
        print("  🔑 Run: gcloud auth login")
        print("  🔑 Then: gcloud auth application-default login")
        return False

    # Check default project
    success, project, error = run_command('gcloud config get-value project')
    if success and project and project != "(unset)":
        print(f"  ✅ Default project: {project}")
    else:
        print("  ⚠️ No default project set")
        print("  🏗️ Set with: gcloud config set project YOUR_PROJECT_ID")

    return True

def check_application_default_credentials():
    """Check Application Default Credentials"""
    print("\n🔐 Checking Application Default Credentials...")

    # Check if ADC file exists
    adc_path = Path.home() / '.config/gcloud/application_default_credentials.json'

    if adc_path.exists():
        print("  ✅ Application Default Credentials file found")
    else:
        print("  ❌ Application Default Credentials not found")
        print("  🔑 Run: gcloud auth application-default login")
        return False

    # Test ADC with Python
    try:
        from google.auth import default
        credentials, project_id = default()
        print("  ✅ Application Default Credentials working")
        if project_id:
            print(f"  🏗️ Associated project: {project_id}")
        return True
    except Exception as e:
        print(f"  ❌ ADC test failed: {e}")
        return False

def test_gcs_access():
    """Test Google Cloud Storage access"""
    print("\n🪣 Testing Google Cloud Storage access...")

    try:
        from google.cloud import storage
        from google.auth import default

        # Get credentials and project
        credentials, project_id = default()

        # Determine project ID
        proj = project_id or os.getenv('GOOGLE_CLOUD_PROJECT')

        # Create client
        if proj:
            client = storage.Client(project=proj)
        else:
            client = storage.Client()

        # Test by listing buckets (this requires minimal permissions)
        buckets = list(client.list_buckets(max_results=1))
        print("  ✅ Google Cloud Storage access confirmed")

        return True

    except Exception as e:
        print(f"  ❌ GCS access failed: {e}")
        print("  💡 Check IAM permissions: Storage Admin or Storage Object Admin")
        return False

def check_environment_variables():
    """Check relevant environment variables"""
    print("\n🌍 Checking environment variables...")

    env_vars = [
        'GOOGLE_APPLICATION_CREDENTIALS',
        'GOOGLE_CLOUD_PROJECT',
        'GCS_BUCKET'
    ]

    for var in env_vars:
        value = os.getenv(var)
        if value:
            if 'CREDENTIALS' in var:
                print(f"  ✅ {var} = [REDACTED]")
            else:
                print(f"  ✅ {var} = {value}")
        else:
            print(f"  ℹ️ {var} = (not set)")

def main():
    """Main validation function"""
    print("🔍 Google Cloud Storage Validator")
    print("=" * 60)
    print("This script validates your GCS setup for the document fetcher.")
    print()

    all_checks_passed = True

    # Run all checks
    checks = [
        ("Python packages", check_python_packages),
        ("Google Cloud CLI", check_gcloud_cli),
        ("Application Default Credentials", check_application_default_credentials),
        ("GCS Access", test_gcs_access),
    ]

    for check_name, check_func in checks:
        try:
            if not check_func():
                all_checks_passed = False
        except Exception as e:
            print(f"  ❌ {check_name} check failed: {e}")
            all_checks_passed = False

    # Environment variables (informational only)
    check_environment_variables()

    # Final summary
    print("\n" + "=" * 60)
    print("📋 VALIDATION SUMMARY")
    print("=" * 60)

    if all_checks_passed:
        print("✅ All checks passed! You're ready to use GCS features.")
    else:
        print("❌ Some checks failed. Please address the issues above.")

    return all_checks_passed

if __name__ == "__main__":
    main()
