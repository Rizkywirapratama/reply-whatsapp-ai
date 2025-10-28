class ChatBotAI:
    def get_response(self, message):
        message = message.lower()

        if "halo" in message:
            return "Halo! Ada yang bisa saya bantu?"
        elif "siapa kamu" in message:
            return "Aku adalah AI bot WhatsApp!"
        else:
            return "Aku belum mengerti, tapi aku akan belajar! "
