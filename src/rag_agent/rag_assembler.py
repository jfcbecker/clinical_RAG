import logging
from collections import Counter, defaultdict
from .symptom_extractor import extract_symptoms
from .hpo_retriever import load_phenotype_to_gene, get_genes_for_phenotype
from .phenotype_index import get_pheno_indexer
from .config import cfg

phenotype_to_gene, phenotype_inventory = load_phenotype_to_gene(cfg("phenotype_to_genes"))
pheno_index = get_pheno_indexer(phenotype_inventory)

def process_clinical_note(note, top_k_phenos=cfg("top_k_default"), return_top_n_genes=cfg("top_n_genes")):
    symptoms = extract_symptoms(note)
    mapped_phenos = []
    for sym in symptoms:
        matches = pheno_index.search(sym, top_k=top_k_phenos)
        if matches:
            mapped_phenos.append(matches[0])
    if not mapped_phenos:
        return "No recognizable standardized phenotypes found."

    gene_dict = defaultdict(list)
    gene_counts = Counter()
    for pheno in mapped_phenos:
        genes = get_genes_for_phenotype(pheno, phenotype_to_gene)
        genes = list(genes)
        gene_dict[pheno] = genes
        gene_counts.update(genes)

    ranked_genes = gene_counts.most_common(return_top_n_genes)
    phenos_str = ", ".join(mapped_phenos)
    gene_table = "\n".join([f"- {pheno}: {', '.join(genes) if genes else '(none)'}" for pheno, genes in gene_dict.items()])
    ranked_str = "\n".join([f"{gene}: {count}" for gene, count in ranked_genes]) if ranked_genes else "(none)"
    output = (
        f"Phenotypes detected and mapped: {phenos_str}\n\n"
        f"Gene candidates per phenotype:\n{gene_table}\n\n"
        f"Top genes ranked by phenotype associations:\n{ranked_str}\n"
    )
    if not ranked_genes:
        output += "No gene candidates were found for the extracted phenotypes.\n"
    return output