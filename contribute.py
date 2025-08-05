#!/usr/bin/env python3
"""
GitHub Contribution Graph "HELLO" Generator

This script creates commits on specific dates to spell out "HELLO" 
on your GitHub contribution graph.

Each letter is 7 rows (days of week) by 5 columns (weeks) with 1 week spacing.
Total width: 5*5 + 4*1 = 29 weeks

Usage:
1. Make sure you have a repository set up: github.com/[account name]/[repository name]
2. Clone the repository locally
3. Run this script from within the repository directory
4. Push the changes to GitHub

Note: This will create commits with past dates. Make sure this aligns 
with your intended use and GitHub's terms of service.
"""

import os
import subprocess
from datetime import datetime, timedelta

# Configuration
REPO_PATH = "."  # Assuming script runs from within the repo
USERNAME = "your_github_username"  # Replace with your GitHub username
REPO_NAME = "your_repository_name"  # Replace with your repository name
COMMIT_FILE = "hello_progress.txt"

# Define the letter patterns (1 = commit, 0 = no commit)
# Each letter is 7 rows (Sun-Sat) by 5 columns (weeks)
LETTERS = {
    'H': [
        [1, 0, 0, 0, 1],  # Sunday
        [1, 0, 0, 0, 1],  # Monday  
        [1, 0, 0, 0, 1],  # Tuesday
        [1, 1, 1, 1, 1],  # Wednesday (horizontal bar)
        [1, 0, 0, 0, 1],  # Thursday
        [1, 0, 0, 0, 1],  # Friday
        [1, 0, 0, 0, 1],  # Saturday
    ],
    'E': [
        [1, 1, 1, 1, 1],  # Sunday
        [1, 0, 0, 0, 0],  # Monday
        [1, 0, 0, 0, 0],  # Tuesday
        [1, 1, 1, 1, 0],  # Wednesday (middle bar)
        [1, 0, 0, 0, 0],  # Thursday
        [1, 0, 0, 0, 0],  # Friday
        [1, 1, 1, 1, 1],  # Saturday
    ],
    'L': [
        [1, 0, 0, 0, 0],  # Sunday
        [1, 0, 0, 0, 0],  # Monday
        [1, 0, 0, 0, 0],  # Tuesday
        [1, 0, 0, 0, 0],  # Wednesday
        [1, 0, 0, 0, 0],  # Thursday
        [1, 0, 0, 0, 0],  # Friday
        [1, 1, 1, 1, 1],  # Saturday
    ],
    'O': [
        [0, 1, 1, 1, 0],  # Sunday
        [1, 0, 0, 0, 1],  # Monday
        [1, 0, 0, 0, 1],  # Tuesday
        [1, 0, 0, 0, 1],  # Wednesday
        [1, 0, 0, 0, 1],  # Thursday
        [1, 0, 0, 0, 1],  # Friday
        [0, 1, 1, 1, 0],  # Saturday
    ]
}

def get_start_date():
    """Calculate the start date to begin the pattern.
    We want to end roughly now, so we go back 29 weeks."""
    today = datetime.now()
    # Go back to the most recent Sunday
    days_since_sunday = today.weekday() + 1  # Monday = 0, so Sunday = 6
    if days_since_sunday == 7:
        days_since_sunday = 0
    last_sunday = today - timedelta(days=days_since_sunday)
    
    # Go back 29 weeks from that Sunday
    start_date = last_sunday - timedelta(weeks=29)
    return start_date

def make_commit(date, message):
    """Create a commit with a specific date."""
    # Create or update the progress file
    with open(COMMIT_FILE, 'a') as f:
        f.write(f"{date.strftime('%Y-%m-%d')}: {message}\n")
    
    # Set the commit date environment variables
    date_str = date.strftime('%Y-%m-%d %H:%M:%S')
    env = os.environ.copy()
    env['GIT_AUTHOR_DATE'] = date_str
    env['GIT_COMMITTER_DATE'] = date_str
    
    # Add and commit the file
    subprocess.run(['git', 'add', COMMIT_FILE], env=env, check=True)
    subprocess.run(['git', 'commit', '-m', message], env=env, check=True)
    
    print(f"✓ Committed on {date.strftime('%Y-%m-%d (%A)')}: {message}")

def generate_hello_commits():
    """Generate all commits needed to spell HELLO."""
    start_date = get_start_date()
    current_week = 0
    
    print(f"Starting HELLO pattern from {start_date.strftime('%Y-%m-%d (%A)')}")
    print("This will create commits over the next 29 weeks...\n")
    
    # Create the commit file if it doesn't exist
    if not os.path.exists(COMMIT_FILE):
        with open(COMMIT_FILE, 'w') as f:
            f.write("GitHub Contribution Graph HELLO Progress\n")
            f.write("=========================================\n\n")
    
    word = "HELLO"
    
    for letter_idx, letter in enumerate(word):
        pattern = LETTERS[letter]
        
        print(f"Creating letter '{letter}' (weeks {current_week}-{current_week+4})...")
        
        # For each week in this letter (5 weeks per letter)
        for week in range(5):
            # For each day in the week (0=Sunday, 6=Saturday)
            for day in range(7):
                if pattern[day][week] == 1:
                    commit_date = start_date + timedelta(weeks=current_week + week, days=day)
                    message = f"HELLO progress: {letter} (week {week+1}, {'SMTWTFS'[day]})"
                    make_commit(commit_date, message)
        
        current_week += 5  # Move to next letter
        
        # Add spacing between letters (1 week gap)
        if letter_idx < len(word) - 1:  # Don't add space after the last letter
            current_week += 1
            print(f"Adding 1-week spacing after '{letter}'")
        
        print(f"Completed letter '{letter}'\n")
    
    print("🎉 All commits created! HELLO pattern is complete.")
    print(f"📊 Total commits created over {current_week} weeks")
    print(f"🚀 Don't forget to push to GitHub: git push origin main")

def main():
    """Main function to run the HELLO commit generator."""
    print("GitHub Contribution Graph 'HELLO' Generator")
    print("=" * 50)
    
    # Verify we're in a git repository
    if not os.path.exists('.git'):
        print("❌ Error: Not in a git repository!")
        print("Please run this script from within your cloned repository.")
        return
    
    # Check if the repository is set up correctly
    try:
        result = subprocess.run(['git', 'remote', 'get-url', 'origin'], 
                              capture_output=True, text=True, check=True)
        remote_url = result.stdout.strip()
        if f"{USERNAME}/{REPO_NAME}" not in remote_url:
            print(f"⚠️  Warning: Repository doesn't match expected {USERNAME}/{REPO_NAME}")
            print(f"Current remote: {remote_url}")
            response = input("Continue anyway? (y/N): ")
            if response.lower() != 'y':
                return
    except subprocess.CalledProcessError:
        print("❌ Error: Could not get git remote URL")
        return
    
    print(f"📁 Repository: {USERNAME}/{REPO_NAME}")
    print(f"📝 Commit file: {COMMIT_FILE}")
    
    response = input("\n🤔 Ready to create HELLO commits? This will modify your git history. (y/N): ")
    if response.lower() != 'y':
        print("Operation cancelled.")
        return
    
    try:
        generate_hello_commits()
    except subprocess.CalledProcessError as e:
        print(f"❌ Git error: {e}")
        print("Make sure you have git configured and the repository is properly set up.")
    except KeyboardInterrupt:
        print("\n⏹️  Operation cancelled by user.")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

if __name__ == "__main__":
    main()