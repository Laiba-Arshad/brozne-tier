import time
import subprocess
import logging
from pathlib import Path

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("Orchestrator")

class Orchestrator:
    def __init__(self, check_interval: int = 60):
        self.check_interval = check_interval
        self.needs_action_dir = Path("Needs_Action")

    def run_agent_loop(self):
        logger.info("Starting Orchestrator loop...")
        while True:
            try:
                # Check if there are files in Needs_Action
                files = list(self.needs_action_dir.glob("*"))
                if files:
                    logger.info(f"Found {len(files)} items in Needs_Action. Triggering agent skill...")
                    
                    # Command to trigger the agent skill
                    result = subprocess.run(
                        ["gemini", "-p", "Scan Needs_Action and process any pending files using the process-needs-action skill."], 
                        capture_output=True, 
                        text=True,
                        shell=True
                    )
                    
                    if result.returncode == 0:
                        logger.info("Agent successfully processed tasks.")
                    else:
                        logger.error(f"Agent failed to process tasks: {result.stderr}")
                else:
                    logger.debug("No items in Needs_Action. Sleeping...")
                
            except Exception as e:
                logger.error(f"Error in Orchestrator loop: {e}")
                
            time.sleep(self.check_interval)

if __name__ == "__main__":
    orchestrator = Orchestrator(check_interval=30)
    orchestrator.run_agent_loop()
