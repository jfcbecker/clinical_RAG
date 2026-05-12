import logging
from .llm_model import get_llm_pipeline
from .config import cfg

def extract_symptoms(clinical_note):
    prompt_template = cfg('symptom_extraction_prompt')
    prompt = prompt_template.format(clinical_note=clinical_note)
    llm = get_llm_pipeline()
    response = llm(prompt)[0]["generated_text"]
    symptoms = [x.strip().lower().strip("'") for x in response.split(",") if x.strip()]
    logging.info(f"Extracted symptoms: {symptoms}")
    return symptoms