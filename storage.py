import json
from messages import create_conversation

HISTORY_FILE = "conversation.json"

def save_history(messages):
    with open(HISTORY_FILE, "w", encoding="utf-8") as fichier :
        json.dump(messages, fichier, indent=4, ensure_ascii=False)

def load_history():
    
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as fichier:
            historique = json.load(fichier)

        if isinstance(historique, list) and len(historique) > 0:
            return historique
        return create_conversation()

    except FileNotFoundError:
        return create_conversation()
    except json.JSONDecodeError:
        print("Warning: the history file is corrupted. Starting a new conversation.")
        return create_conversation()






