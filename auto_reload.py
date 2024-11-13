import os
import sys
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class ReloadHandler(FileSystemEventHandler):
    def on_modified(self, event):
        if event.src_path.endswith(".py"):
            print("Modification détectée, redémarrage de l'application...")
            os.execl(sys.executable, sys.executable, *sys.argv)

if __name__ == "__main__":
    path = "."
    event_handler = ReloadHandler()
    observer = Observer()
    observer.schedule(event_handler, path, recursive=True)
    observer.start()
    try:
        import main  # Remplacez par le nom de votre fichier
    except Exception as e:
        print(e)
    finally:
        observer.stop()
        observer.join()
