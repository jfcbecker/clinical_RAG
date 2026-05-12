import logging
from transformers import pipeline, AutoTokenizer, AutoModelForCausalLM
from .config import cfg


def get_llm_pipeline():
    tokenizer = AutoTokenizer.from_pretrained(cfg('model_path.llm_model'))
    model = AutoModelForCausalLM.from_pretrained(cfg('model_path.llm_model'))
    return pipeline(
        "text-generation",
        model=model,
        tokenizer=tokenizer,
        max_new_tokens=cfg('llm_max_new_tokens', 512),
        do_sample=cfg('llm_do_sample', False),
        temperature=cfg('llm_temperature', 0.0),
    )