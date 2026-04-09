import requests

def get_comments(video_id, api_key):
    url = "https://www.googleapis.com/youtube/v3/commentThreads"

    params = {
        "part": "snippet",
        "videoId": video_id,
        "key": api_key,
        "maxResults": 100
    }

    response = requests.get(url, params=params)
    data = response.json()

    if "error" in data:
        return {"error": data["error"]["message"]}

    comments = []

    for item in data.get("items", []):
        comment = item["snippet"]["topLevelComment"]["snippet"]["textDisplay"]
        comments.append(comment)

    return comments