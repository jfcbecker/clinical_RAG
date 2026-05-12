import os
import pytest

from ml_engineer_challenge.rag_agent import (
    symptom_extractor,
    phenotype_index,
    hpo_retriever,
    rag_assembler,
    config
)

DATA_DIR = config.cfg('data_dir', './data')

CLINICAL_NOTE_FILES = [
    os.path.join(DATA_DIR, f"description_{i}.txt") for i in range(1, 5)
]
PHENO_GENE_PATH = config.cfg('phenotype_to_genes', os.path.join(DATA_DIR, 'phenotype_to_genes.txt'))

@pytest.fixture(scope="session")
def clinical_notes():
    notes = []
    for file_path in CLINICAL_NOTE_FILES:
        if not os.path.exists(file_path):
            continue
        with open(file_path, "r", encoding="utf-8") as f:
            notes.append(f.read().strip())
    return notes

@pytest.fixture(scope="session")
def phenotype_inventory():
    _, inventory = hpo_retriever.load_phenotype_to_gene(PHENO_GENE_PATH)
    return inventory

def test_extract_symptoms(clinical_notes):
    for note in clinical_notes:
        phenos = symptom_extractor.extract_symptoms(note)
        assert isinstance(phenos, list)
        assert all(isinstance(p, str) for p in phenos)
        assert len(phenos) > 0

def test_phenotype_index_map(phenotype_inventory):
    index = phenotype_index.PhenotypeIndexer(phenotype_inventory)
    # Use some expected symptoms and verify mapping is non-empty and string
    symptoms = ["palpitations", "hearing impairment", "autonomic nervous system"]
    for sym in symptoms:
        matches = index.search(sym, top_k=1)
        assert isinstance(matches, list)
        assert isinstance(matches[0], str)
        assert matches[0] in phenotype_inventory

def test_hpo_retriever_load():
    phenotype_to_gene, pheno_list = hpo_retriever.load_phenotype_to_gene(PHENO_GENE_PATH)
    assert isinstance(phenotype_to_gene, dict)
    assert len(phenotype_to_gene) > 0
    for gene_set in phenotype_to_gene.values():
        assert isinstance(gene_set, (set, list))

@pytest.mark.integration
def test_full_pipeline(clinical_notes):
    for note in clinical_notes:
        result = rag_assembler.process_clinical_note(note)
        # Basic checks for key text chunks in output
        assert "Phenotypes detected" in result
        assert "Gene candidates per phenotype" in result
        assert "ranked by phenotype associations" in result
        # Pipeline should process at least one phenotype
        assert (
            "mapped" in result or
            "No recognizable standardized phenotypes found." in result or
            "Gene candidates per phenotype:" in result
        )