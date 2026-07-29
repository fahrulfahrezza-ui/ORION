def ask_orion(message: str):

    message = message.lower()

    if "halo" in message:
        return "Halo! Saya ORION. Senang bertemu denganmu."

    elif "nama" in message:
        return "Nama saya ORION."

    elif "jadwal" in message:
        return "Baik, nanti saya akan membantu mengatur jadwalmu."

    elif "uang" in message:
        return "Saya siap mencatat keuanganmu."

    return f"Kamu berkata: {message}"