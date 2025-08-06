# InstaAutomation

## Overview
Automate Instagram comment replies and direct messages for business accounts using the official Facebook Graph API. This tool streamlines customer engagement by responding to comments containing specific keywords and sending personalized DMs with relevant information.

## Purpose and Problem Solved
Manual handling of Instagram comments and DMs is time-consuming and error-prone. InstaAutomation solves this by:
- Automatically detecting comments with keywords (e.g., "info", "price", "link")
- Sending public replies and direct messages with links or information
- Logging all interactions for transparency and tracking

## Key Features
- **Keyword Detection:** Replies only to comments containing specified keywords.
- **Automated Public Replies:** Notifies users to check their DMs.
- **Automated DMs:** Sends personalized messages with relevant links.
- **Logging:** Tracks all replies and DMs for audit and troubleshooting.
- **Configurable:** Easily update keywords, links, and credentials.

## Requirements
- Python 3.7+
- Facebook Graph API access token for Instagram Business Account
- Required Python packages: `requests`

## File Structure
```
instaautomation/
│
├── dm_automation.py      # Main automation script
├── replied_comments.json # Tracks replied comment IDs
├── logs.json             # Stores logs of all actions
└── README.md             # Project documentation
```

## Getting Started

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd instaautomation
   ```

2. **Install dependencies**
   ```bash
   pip install requests
   ```

3. **Configure your credentials**
   - Open `dm_automation.py`
   - Set your `ACCESS_TOKEN` and `IG_USER_ID`
   - Update `POST_LINKS` with your media IDs and corresponding links

4. **Run the automation**
   ```bash
   python dm_automation.py
   ```

## Contributing
Contributions are welcome! Please fork the repo and submit a pull request. For major changes, open an issue first to discuss what you would like to change.

## License
This project is licensed under the MIT License.

## Contact

- 🌐 Connect with me on LinkedIn [*LinkedIn*](http://www.linkedin.com/in/syed-abdullah-shah-4018a5176)
- 📩 Email: [sa.abdullahshah.2001@gmail.com](mailto:sa.abdullahshah.2001@gmail.com)

---
*Empowering your Instagram business with automation!*
