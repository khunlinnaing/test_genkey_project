import os, time
import mimetypes
from django.core.management.base import BaseCommand
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from itsdangerous import URLSafeSerializer

KEYFILES_DIR = os.path.abspath('media/keyfiles/')

# ✅ Use a proper secret key (not Django hashed password)
SECRET = 'pbkdf2_sha256$1000000$TfVLRF8D1eR0xQaeQNEeSw$Lsauf+/FgjUsL3szxTvtqxErXL+aS6B/6ZBbrYF0AvQ='
serializer = URLSafeSerializer(SECRET)

def decrypt_customer_name(token):
    try:
        return serializer.loads(token)
    except Exception as e:
        return f"❌ Failed to decode token: {e}"

class KeyFileHandler(FileSystemEventHandler):
    def on_created(self, event):
        print(f"📁 Detected file: {event.src_path}")
        if event.is_directory:
            return

        filepath = event.src_path
        _, ext = os.path.splitext(filepath)

        if ext.lower() != '.txt':
            print(f"❗ File error: Only .txt files are supported: {filepath}")
            return

        print(f"📝 New .txt file detected: {filepath}")
        mime_type, _ = mimetypes.guess_type(filepath)
        print(f"📦 File type: {mime_type or 'Unknown'}")

        try:
            time.sleep(0.5)
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read().strip()

                print('==================== DECRYPTED DATA ====================')
                decrypted = decrypt_customer_name(content)
                print(decrypted)
                print('========================================================')
        except Exception as e:
            print(f"❌ Error reading file: {e}")

class Command(BaseCommand):
    help = "👀 Watch for new .txt files in media/keyfiles/"

    def handle(self, *args, **kwargs):
        if not os.path.exists(KEYFILES_DIR):
            os.makedirs(KEYFILES_DIR)

        print(f"👀 Watching directory: {KEYFILES_DIR}")
        event_handler = KeyFileHandler()
        observer = Observer()
        observer.schedule(event_handler, path=KEYFILES_DIR, recursive=False)
        observer.start()

        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            observer.stop()
            print("🛑 Stopped watching.")
        observer.join()
