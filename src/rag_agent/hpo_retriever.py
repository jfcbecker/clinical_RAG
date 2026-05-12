import csv
import logging
from collections import defaultdict
from .config import cfg

def load_phenotype_to_gene(mapping_path=None):
    if mapping_path is None:
        mapping_path = cfg("phenotype_to_genes")
    phenotype_to_gene = defaultdict(set)
    phenotype_list = set()
    with open(mapping_path, encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter="\t")
        for row in reader:
            pheno = row["hpo_name"].strip().lower()
            gene = row["gene_symbol"].strip()
            phenotype_to_gene[pheno].add(gene)
            phenotype_list.add(pheno)
    logging.info(f"Loaded {len(phenotype_to_gene)} phenotypes from {mapping_path}")
    return dict(phenotype_to_gene), phenotype_list

def get_genes_for_phenotype(phenotype, phenotype_to_gene):
    return phenotype_to_gene.get(phenotype, set())