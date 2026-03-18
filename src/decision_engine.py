def recommend_action(emotion, intensity):

    try:
        intensity = float(intensity)
    except:
        intensity = 2.5

    emotion = emotion.lower()

    # 🔴 SAD / LOW
    if emotion in ["sad", "low", "depressed"]:
        if intensity > 3:
            return (
                "You're feeling deeply low. It might help to talk to someone you trust or express your thoughts.",
                "Immediately"
            )
        else:
            return (
                "You're feeling a bit low. Try listening to music, journaling, or doing something comforting.",
                "Within 1 hour"
            )

    # 🔵 ANXIOUS / STRESSED
    elif emotion in ["anxious", "stressed"]:
        if intensity > 3:
            return (
                "You're experiencing high stress. A breathing exercise or short break can help calm your mind.",
                "Now"
            )
        else:
            return (
                "You're slightly stressed. Taking a short walk or reducing workload can help.",
                "Soon"
            )

    # 🟠 OVERWHELMED / EXHAUSTED
    elif emotion in ["overwhelmed", "tired", "exhausted"]:
        if intensity > 3:
            return (
                "You're feeling overwhelmed and drained. It's important to rest, hydrate, and step away from tasks.",
                "Immediately"
            )
        else:
            return (
                "You're a bit tired. Try slowing down and focusing on one task at a time.",
                "Soon"
            )

    # 🟢 HAPPY / POSITIVE
    elif emotion in ["happy", "positive", "excited"]:
        return (
            "You're feeling positive and energized. This is a great time to be productive or share your happiness.",
            "Anytime"
        )

    # 🔴 ANGRY
    elif emotion in ["angry"]:
        return (
            "You're feeling frustrated. Try releasing energy through movement or taking a pause before reacting.",
            "Immediately"
        )

    # ⚪ DEFAULT
    return (
        "Your emotional state seems neutral. Take a mindful pause and maintain balance.",
        "Anytime"
    )