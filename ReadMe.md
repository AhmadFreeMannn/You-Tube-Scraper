# 🕸️ YouTube Scraper (Phase 1)

This Python script uses **Selenium** and **Undetected ChromeDriver** to:

- Open YouTube safely (bypass detection)
- Search for the channel **Coin Bureau Trading**
- Enter the channel page
- Navigate to the “Videos” tab
- Automatically click on the latest uploaded video

---

## ⚙️ Technologies Used

| Library                   | Purpose                                                      |
| ------------------------- | ------------------------------------------------------------ |
| `selenium`                | Automates browser actions                                    |
| `undetected-chromedriver` | Prevents detection by YouTube as a bot                       |
| `requests`                | (Planned for future phases) For sending direct HTTP requests |
| `beautifulsoup4`          | (Planned for future phases) For parsing HTML source          |

---

## 🚀 How to Run

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
2. **Run the script:**:
   ```bash
   python main.py
   ```
3. **The script will**:

   -Launch Chrome

   -Open YouTube

   -Search for “Coin Bureau Trading”

   -Open the latest uploaded video automatically

📂 youtube-scraper-phase1/
 ├── main.py                # Main Python script
 ├── requirements.txt       # Dependencies
 ├── .gitignore             # Ignored files/folders
 └── README.md              # Project description