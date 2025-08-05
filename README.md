# GitHub Contribution Graph "HELLO" Generator

A Python script that creates commit art by spelling out "HELLO" on your GitHub contribution graph using strategically timed commits.

![GitHub Contribution Graph Example](https://via.placeholder.com/800x200/0d1117/39d353?text=HELLO+spelled+out+in+contribution+squares)

## 🎨 What is this?

This project transforms your GitHub contribution graph into a canvas for pixel art. By creating commits on specific dates, the script generates a clear "HELLO" message that appears on your GitHub profile's contribution heatmap.

Each letter is rendered as a 7×5 bitmap pattern (7 days of the week × 5 weeks), creating recognizable characters in the familiar green squares of GitHub's activity tracker.

## ✨ Features

- **Automated Pattern Generation**: Calculates optimal timing to spell "HELLO" ending near the current date
- **Proper Letter Spacing**: Adds visual separation between letters for readability
- **Smart Date Calculation**: Automatically determines the start date based on current time
- **Progress Tracking**: Creates a log file documenting each commit
- **Safety Checks**: Validates repository setup before making changes
- **Interactive Mode**: Prompts for confirmation before modifying git history

## 🚀 Quick Start

### Prerequisites

- Python 3.6 or higher
- Git installed and configured
- A GitHub repository to commit to

### Installation

1. **Clone or create your target repository:**
   ```bash
   git clone https://github.com/yourusername/yourrepo.git
   cd yourrepo
   ```

2. **Download the script:**
   ```bash
   wget https://raw.githubusercontent.com/yourusername/yourrepo/main/hello_commits.py
   # OR copy the script directly into your repository
   ```

3. **Make it executable:**
   ```bash
   chmod +x hello_commits.py
   ```

### Usage

1. **Run the script from your repository directory:**
   ```bash
   python hello_commits.py
   ```

2. **Follow the prompts:**
   - Confirm your repository details
   - Approve the commit generation process

3. **Push the changes to GitHub:**
   ```bash
   git push origin main
   ```

4. **View your GitHub profile** to see the "HELLO" pattern appear!

## 📋 How It Works

### Letter Patterns

Each letter uses a 7×5 grid pattern:

```
H     E     L     L     O
█ █   █████ █     █      ███ 
█ █   █     █     █     █   █
█ █   █     █     █     █   █
███   ███   █     █     █   █
█ █   █     █     █     █   █
█ █   █     █     █     █   █
█ █   █████ █████ █████  ███ 
```

### Timeline Structure

- **Total Duration**: 29 weeks
- **Per Letter**: 5 weeks
- **Letter Spacing**: 1 week between letters
- **Commits**: Strategic placement on specific days of the week

### Technical Details

The script uses Git's ability to create commits with custom timestamps:
- Sets `GIT_AUTHOR_DATE` and `GIT_COMMITTER_DATE` environment variables
- Creates meaningful commit messages for each contribution
- Maintains a progress log in `hello_progress.txt`

## ⚙️ Configuration

### Customizing the Repository

Edit the configuration section in the script:

```python
# Configuration
USERNAME = "yourusername"     # Your GitHub username
REPO_NAME = "yourrepo"        # Your repository name
COMMIT_FILE = "hello_progress.txt"  # Progress tracking file
```

### Customizing Letters

You can modify the `LETTERS` dictionary to create different patterns or add new characters:

```python
LETTERS = {
    'A': [
        [0, 1, 1, 1, 0],
        [1, 0, 0, 0, 1],
        # ... continue pattern
    ]
}
```

## 🛡️ Safety and Ethics

### Important Considerations

- **Backdating Commits**: This script creates commits with past dates, which is technically allowed by Git
- **Profile Impact**: Consider how this affects your apparent contribution history
- **Repository Choice**: Use a dedicated repository to avoid mixing with production code
- **GitHub ToS**: Ensure this aligns with GitHub's Terms of Service for your use case

### Best Practices

- Use a separate "playground" repository
- Don't use this on professional/work repositories
- Be transparent about commit art if asked
- Consider the impact on contribution statistics

## 🔧 Troubleshooting

### Common Issues

**"Not in a git repository" error:**
```bash
git init
git remote add origin https://github.com/yourusername/yourrepo.git
```

**Permission denied when pushing:**
```bash
# Make sure you're authenticated with GitHub
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

**Commits not showing on GitHub:**
- Ensure you've pushed: `git push origin main`
- Check that commit dates are within GitHub's display range (last year)
- Verify the repository is public or you're logged into GitHub

### Debug Mode

Add verbose output by modifying the script:
```python
print(f"Creating commit for {commit_date} with message: {message}")
```

## 🤝 Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

### Ideas for Enhancement

- Support for custom messages beyond "HELLO"
- Different font styles and sizes
- Color intensity variation using multiple commits per day
- Integration with GitHub Actions for automated deployment
- GUI interface for pattern design

## 📜 License

This project is open source and available under the [MIT License](LICENSE).

## 🎯 Inspiration

This project was inspired by the creative developer community's use of GitHub contribution graphs as an artistic medium. Similar to:

- LED matrix displays
- Dot matrix printers
- ASCII art
- Pixel art and bitmap graphics

## ⚠️ Disclaimer

This tool is for educational and artistic purposes. Use responsibly and in accordance with GitHub's Terms of Service. The authors are not responsible for any account issues that may arise from using this script.

---

**Made with ❤️ for the creative developer community**

*Turn your GitHub profile into a canvas!*
