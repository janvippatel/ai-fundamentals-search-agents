import os
import email
import shutil

class SimpleReflexSpamAgent:
    def __init__(self, allow_list_path, restrict_list_path, bad_word_list_path):
        self.allow_list = self._load_list(allow_list_path)
        self.restrict_list = self._load_list(restrict_list_path)
        self.bad_word_list = self._load_list(bad_word_list_path)

    def _load_list(self, filepath):
        if not os.path.exists(filepath):
            return set()
        with open(filepath, 'r') as f:
            return {line.strip().lower() for line in f.readlines()}

    def sense_environment(self, eml_filepath):
        """Sensor: Reads the .eml file and extracts the percept (domain and body)."""
        with open(eml_filepath, 'r', encoding='utf-8') as f:
            msg = email.message_from_file(f)
        
        # Extract domain from 'From' header
        from_header = msg.get('From', '')
        domain = ""
        if '@' in from_header:
            domain = from_header.split('@')[-1].strip('<>').lower()

        # Extract body
        body = ""
        if msg.is_multipart():
            for part in msg.walk():
                if part.get_content_type() == "text/plain":
                    body += part.get_payload(decode=True).decode('utf-8', errors='ignore')
        else:
            body = msg.get_payload(decode=True).decode('utf-8', errors='ignore')

        return domain, body.lower()

    def decide_action(self, domain, body):
        """Condition-Action Rules for the Simple Reflex Agent"""
        if domain in self.restrict_list:
            return "spam"
        
        if domain in self.allow_list:
            return "inbox"

        # Count bad words
        bad_word_count = sum(body.count(word) for word in self.bad_word_list)
        if bad_word_count > 5:
            return "spam"

        return "inbox"

    def act(self, action, source_filepath, spam_dir, inbox_dir):
        """Actuator: Moves the file to the determined directory."""
        filename = os.path.basename(source_filepath)
        if action == "spam":
            shutil.move(source_filepath, os.path.join(spam_dir, filename))
        else:
            shutil.move(source_filepath, os.path.join(inbox_dir, filename))

    def process_email(self, eml_filepath, spam_dir, inbox_dir):
        # 1. Sense
        domain, body = self.sense_environment(eml_filepath)
        # 2. Think
        action = self.decide_action(domain, body)
        # 3. Act
        self.act(action, eml_filepath, spam_dir, inbox_dir)
        return action