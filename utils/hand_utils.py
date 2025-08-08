def detect_gesture(hand_landmarks):
    """
    Basic gesture recognition: Thumbs Up / Neutral
    """
    thumb_tip = hand_landmarks.landmark[4]
    index_tip = hand_landmarks.landmark[8]

    # Simple logic: thumb above index
    if thumb_tip.y < index_tip.y:
        return "Thumbs Up"
    else:
        return "Neutral"
