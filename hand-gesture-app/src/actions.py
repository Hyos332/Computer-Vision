# actions.py

gesture_actions = {
    "closed_fist": lambda: print("Hola"),
    "open_hand": lambda: print("Adiós"),
    "thumbs_up": lambda: print("Like"),
    "thumbs_down": lambda: print("Dislike"),
    "two_fingers": lambda: print("Peace"),
    "three_fingers": lambda: print("Three!"),
    "ok": lambda: print("OK!"),
    "rock": lambda: print("Rock on!"),
}

def trigger_action(gesture):
    action = gesture_actions.get(gesture)
    if action:
        action()
    else:
        print("Gesture not recognized.")