import json

FILE = "scores.json"

def load_scores():
    try:
        with open(FILE,"r") as f:
            return json.load(f)
    except:
        return []

def save_score(name,time_taken):

    scores = load_scores()

    scores.append({
        "name":name,
        "time":time_taken
    })

    scores = sorted(scores,key=lambda x:x["time"])[:5]

    with open(FILE,"w") as f:
        json.dump(scores,f)