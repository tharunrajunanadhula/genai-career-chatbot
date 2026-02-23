class SessionMemory:

    def __init__(self):
        self.messages = []
        self.max_messages = 6   # Keep last 6 exchanges

    def add_message(self, role, content):
        self.messages.append({"role": role, "content": content})

        # Trim memory
        if len(self.messages) > self.max_messages:
            self.messages = self.messages[-self.max_messages:]

    def get_history_as_text(self):
        history = ""
        for msg in self.messages:
            history += f"{msg['role'].upper()}: {msg['content']}\n"
        return history
