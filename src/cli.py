import click
import logging
from ml_engineer_challenge.rag_agent.rag_assembler import process_clinical_note

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

@click.command()
@click.option('--description', type=str, required=True)
def ask(description):
    """Asks a question to the phenotype→gene Agent."""
    logging.info("Received clinical description.")
    result = process_clinical_note(description)
    print(result)

if __name__ == "__main__":
    ask()