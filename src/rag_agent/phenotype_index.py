import logging
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer
from .config import cfg

class PhenotypeIndexer:
    def __init__(self, phenotype_list):
        model_path = cfg('model_path.embedding_model')  # Full path from config.yaml
        show_progress = cfg('show_progress_bar', False)
        self.model = SentenceTransformer(model_path)
        self.phenotype_list = sorted(list(set(phenotype_list)))
        self.embeddings = self.model.encode(self.phenotype_list, show_progress_bar=show_progress)
        self.index = faiss.IndexFlatL2(self.embeddings.shape[1])
        self.index.add(self.embeddings.astype('float32'))
        logging.info("Phenotype index built.")

    def search(self, symptom, top_k=None):
        if top_k is None:
            top_k = cfg('top_k_default', 1)
        vec = self.model.encode([symptom]).astype('float32')
        D, I = self.index.search(vec, top_k)
        return [self.phenotype_list[i] for i in I[0]]

_PHENO_INDEXER = None

def get_pheno_indexer(phenotype_list):
    global _PHENO_INDEXER
    if _PHENO_INDEXER is None:
        _PHENO_INDEXER = PhenotypeIndexer(phenotype_list)
    return _PHENO_INDEXER