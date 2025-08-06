import requests
import json
import os
from datetime import datetime

# -----------------------
# CONFIG
# -----------------------

ACCESS_TOKEN = "YOUR_ACCESS_TOKEN"
IG_USER_ID = "YOUR_IG_BUSINESS_USER_ID"
REPLIED_FILE = "replied_comments.json"
LOG_FILE = "logs.json"

POST_LINKS = {
    "MEDIA_ID_1": "https://yourwebsite.com/info1",
    "MEDIA_ID_2": "https://yourwebsite.com/info2",
    "MEDIA_ID_3": "https://yourwebsite.com/info3",
}

KEYWORDS = ["info", "price", "link"]

# -----------------------
# Helper functions
# -----------------------

def get_paginated_data(url, params):
    data = []
    while url:
        res = requests.get(url, params=params).json()
        data.extend(res.get("data", []))
        url = res.get("paging", {}).get("next")
        params = None
    return data

def get_all_media_ids(user_id, access_token):
    url = f"https://graph.facebook.com/v19.0/{user_id}/media"
    params = {"access_token": access_token, "fields": "id,caption"}
    media_data = get_paginated_data(url, params)
    return [media["id"] for media in media_data]

def get_comments(media_id, access_token):
    url = f"https://graph.facebook.com/v19.0/{media_id}/comments"
    params = {"access_token": access_token, "fields": "id,text,username,from"}
    return get_paginated_data(url, params)

def reply_to_comment(comment_id, message, access_token):
    url = f"https://graph.facebook.com/v19.0/{comment_id}/replies"
    data = {"message": message, "access_token": access_token}
    res = requests.post(url, data=data).json()
    return res

def send_dm(user_id, message, access_token):
    url = f"https://graph.facebook.com/v19.0/me/messages"
    data = {
        "recipient": json.dumps({"id": user_id}),
        "message": json.dumps({"text": message}),
        "access_token": access_token,
        "messaging_type": "MESSAGE_TAG",
        "tag": "POST_PURCHASE_UPDATE",  # Adjust tag if required/approved
    }
    res = requests.post(url, data=data).json()
    return res

def load_replied_ids(filename):
    if os.path.exists(filename):
        with open(filename, "r") as f:
            return set(json.load(f))
    return set()

def save_replied_ids(filename, ids):
    with open(filename, "w") as f:
        json.dump(list(ids), f)

def load_logs(filename):
    if os.path.exists(filename):
        with open(filename, "r") as f:
            return json.load(f)
    return []

def save_logs(filename, logs):
    with open(filename, "w") as f:
        json.dump(logs, f, indent=2)

def comment_contains_keywords(comment_text, keywords):
    text_lower = comment_text.lower()
    return any(keyword in text_lower for keyword in keywords)

# -----------------------
# Main logic
# -----------------------

def main():
    replied_comment_ids = load_replied_ids(REPLIED_FILE)
    logs = load_logs(LOG_FILE)
    media_ids = get_all_media_ids(IG_USER_ID, ACCESS_TOKEN)

    for media_id in media_ids:
        reply_link = POST_LINKS.get(media_id)
        if not reply_link:
            print(f"No link defined for post {media_id}, skipping.")
            continue

        comments = get_comments(media_id, ACCESS_TOKEN)

        for comment in comments:
            comment_id = comment["id"]
            comment_text = comment.get("text", "")
            username = comment.get("username", "")
            user_id = comment["from"]["id"]

            log_entry = {
                "timestamp": datetime.now().isoformat(),
                "comment_id": comment_id,
                "username": username,
                "public_reply": None,
                "dm_status": None,
                "error": None,
            }

            if comment_id not in replied_comment_ids:
                if comment_contains_keywords(comment_text, KEYWORDS):
                    # 1️⃣ Public reply
                    try:
                        public_reply_res = reply_to_comment(comment_id, "Hey buddy check your DM", ACCESS_TOKEN)
                        if public_reply_res.get("error"):
                            log_entry["public_reply"] = "Failed"
                            log_entry["error"] = public_reply_res["error"].get("message")
                        else:
                            log_entry["public_reply"] = "Success"
                            print(f"Replied publicly to comment {comment_id}")
                    except Exception as e:
                        log_entry["public_reply"] = "Failed"
                        log_entry["error"] = str(e)

                    # 2️⃣ DM logic
                    try:
                        # For now, assume everyone follows (or you can add a check)
                        dm_res = send_dm(user_id, f"Here is your link: {reply_link}", ACCESS_TOKEN)
                        if dm_res.get("error"):
                            log_entry["dm_status"] = "Failed"
                            log_entry["error"] = dm_res["error"].get("message")
                        else:
                            log_entry["dm_status"] = "Success"
                            print(f"Sent DM to user {user_id}")
                    except Exception as e:
                        log_entry["dm_status"] = "Failed"
                        log_entry["error"] = str(e)

                    # Save log entry
                    logs.append(log_entry)

                    # Mark comment as replied
                    replied_comment_ids.add(comment_id)
                else:
                    print(f"Skipped comment {comment_id} (no keywords)")

    # Save replied IDs and logs
    save_replied_ids(REPLIED_FILE, replied_comment_ids)
    save_logs(LOG_FILE, logs)

if __name__ == "__main__":
    main()
