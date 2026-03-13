import time
import logging
import shutil
import os
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("FileSystemWatcher")

class DropFolderHandler(FileSystemEventHandler):
    def __init__(self, vault_path: str):
        self.vault_path = Path(vault_path)
        self.inbox = self.vault_path / 'Inbox'
        self.needs_action = self.vault_path / 'Needs_Action'
        
        # Ensure folders exist
        self.inbox.mkdir(parents=True, exist_ok=True)
        self.needs_action.mkdir(parents=True, exist_ok=True)

    def on_created(self, event):
        if event.is_directory:
            return
        
        source = Path(event.src_path)
        # Skip temporary files (like .tmp or ~)
        if source.name.startswith('.') or source.suffix == '.tmp':
            return
            
        logger.info(f"New file detected: {source.name}")
        
        # Give it a moment to finish writing
        time.sleep(1)
        
        # Define destination paths
        dest_file = self.needs_action / f"FILE_{source.name}"
        meta_file = self.needs_action / f"FILE_{source.stem}.md"
        
        try:
            # Capture file size before moving/deleting
            file_size = source.stat().st_size
            
            # Move the file
            shutil.copy2(source, dest_file)
            os.remove(source)
            
            # Create metadata file for Claude to process
            meta_content = f"""---
type: file_drop
original_name: {source.name}
size: {file_size}
detected: {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}
status: pending
---

# New File Dropped for Processing
File `{source.name}` has been moved to `Needs_Action` for processing.

## Suggested Actions
- [ ] Read and summarize file content
- [ ] Determine if further action is needed
- [ ] Move to /Done after processing
"""
            meta_file.write_text(meta_content)
            logger.info(f"Successfully processed {source.name}. Metadata created: {meta_file.name}")
            
        except Exception as e:
            logger.error(f"Error processing {source.name}: {e}")

if __name__ == "__main__":
    VAULT_PATH = "."  # Current directory is the vault
    event_handler = DropFolderHandler(VAULT_PATH)
    observer = Observer()
    observer.schedule(event_handler, path=str(Path(VAULT_PATH) / 'Inbox'), recursive=False)
    
    logger.info(f"Starting FileSystemWatcher on {VAULT_PATH}/Inbox...")
    observer.start()
    
    try:
        while True:
            time.sleep(10)
    except KeyboardInterrupt:
        observer.stop()
        logger.info("Watcher stopped.")
    observer.join()
