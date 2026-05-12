# Plan to Improve and Further Validate the Clinical RAG System

## 1. Evaluation

### 1.1. High Quality Test Sets

A crucial early step will consist in gathering a gold standard dataset made of actual clinical notes, each reviewed and annotated by experts. This will help uncover and optimize functionalities that under-perform, especially in terms of extracting symptoms, mapping to phenotypes, and gene prioritization.

### 1.2. Metrics

To get a sense of how often the extracted symptoms actually match true findings (gold standard) and whether gene rankings are surfacing what a practicing clinician would expect, standard statistic metrics need be implemented (precision, recall, F1 vs. expert/expert-annotated symptoms). Keeping these metrics at each step of the development will ensure that improvements are measurable.

## 2. Technical Upgrades

### 2.1. Embracing Clinical LLMs for Retrieval

A key improvement would be to replace generic semantic models with a language model trained on biomedical texts. Using domain-specialized LLMs (like Med-PaLM, BioGPT, ClinicalBERT, etc.) for embeddings and similarity-based searches means the application will “think” in medical terms, leading to more reliable mapping, especially around synonyms, institutional language, and unusual symptom mentions. As shown in recent studies, clinical LLMs aren’t just a minor tweak—they fundamentally lift applications to be more precise, less error-prone, and much more trusted by real end-users.

### 2.2. Hybrid Search and Reranking

Rather than relying entirely on one search method, semantic search from clinical LLMs could further be combined with classic keyword or fuzzy matching for extra robustness. On top of that, using advanced models to rerank or double-check the top results could help capture cases where subtle medical nuances decide which standardized phenotype truly fits.

## 2.3. Integrating Augmentation and Generation

To move toward a true RAG architecture, an additionnal step of augmentation should be included where the application not only fetches relevant data but also explicitly augments the LLM’s context with the retrieved evidence. After mapping symptoms and retrieving phenotype-gene associations, the retrieved knowledge should be composed into a new context prompt and fed back into a generative LLM. The LLM would then generate a synthesized textual answer, such as a diagnostic rationale or an explanatory summary of associated genes..

For example, after retrieving candidate phenotypes and genes, the application would automatically compose a detailed prompt and have the LLM explain, in natural clinical language, how it arrived at its conclusions, highlighting conflicting evidence, and noting uncertainty when needed. This step does not just make the pipeline more “AI-like”,it also aligns with best practices for transparency and explainability.

## 3. Keeping the Application Flexible and Transparent

The application should be built so that stages like symptom extraction, phenotype search, augmentation, generation, and gene ranking are treated as separate “agents.” Each agent should maintain a full trail of how it reached its decisions, logging not just the outcome but also enough detail for a human to audit or explain its process after the fact. The design should be done with future evolutions in mind: any critical component (e.g., embedding model or LLM) should be replaceable with minimal hassle, i.e., without having to rebuild the whole application.

## 4. Anticipating Challenges

Medical knowledge evolves rapidly and needs to be updated regularly. For this reason, the application should automatically update or trigger warnings when dependencies (like phenotype-to-gene databases) are upgraded. In addition, adding generative components will require careful monitoring for factual consistency, bias, and potential hallucinations, a well-designed feedback loop and regular expert review will be key to safe and effective use.
