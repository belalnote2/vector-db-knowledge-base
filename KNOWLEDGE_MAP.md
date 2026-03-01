# Datacore AI — Vector Database Knowledge Map
## Master Navigation File | Updated: 2026-02-28

> **PURPOSE:** This file is the single source of truth for the entire knowledge base.
> If a conversation runs out of tokens, start a new one, read THIS file first,
> and you will know exactly where we are and what to do next.

---

## CONTEXT: Who Is Datacore AI?

**Company:** Datacore AI — a consulting startup helping businesses:
1. Migrate their existing data into vector databases
2. Build custom vector search, RAG, and semantic search solutions
3. Provide tailored architectures that fit the client's specific tech stack, budget, and scale

**Target clients:** E-commerce, healthcare, legal, customer support, HR, finance, retail,
media/content companies, software companies building AI products.

**What the consultant needs to know:**
- Deep technical knowledge of vector databases (all flavors)
- Ability to assess client needs and recommend the right stack
- Ability to size infrastructure (storage, compute, cost)
- Ability to build and evaluate RAG/semantic search systems
- Ability to explain trade-offs clearly to both technical and non-technical stakeholders

---

## CURRENT STATUS DASHBOARD

| # | Notebook | Status | Quality | Remaining Work |
|---|----------|--------|---------|----------------|
| 01 | Vector DB Foundations & Embeddings | ✅ COMPLETE | A | — |
| 02 | Distance Metrics Deep Dive | ✅ COMPLETE | A- | Minor: BQ/int8 nuances |
| 03 | Indexing Algorithms (ANN) | ✅ COMPLETE | A | — |
| 04 | Vector DB Comparison & Use Cases | ✅ COMPLETE | A- | Update main comparison table |
| 05 | ML Concepts & Practical Patterns | ✅ COMPLETE | A | — |
| 06 | Advanced RAG Patterns | ✅ COMPLETE | A | — |
| 07 | Hybrid Search & Advanced Retrieval | ✅ COMPLETE | A | — |
| 08 | Production Engineering & MLOps | TODO — NEXT PRIORITY | — | Create new notebook |
| 09 | Datacore AI Consulting Playbook | ✅ COMPLETE | A | — |
| 10 | Evaluation & Quality Assurance | TODO — HIGH PRIORITY | — | Create new notebook |

**LEGEND:** DONE = content exists | TODO = needs to be created | ✅ = fully complete

---

## HIERARCHICAL KNOWLEDGE TREE

### LEVEL 0: The Big Picture

```
VECTOR DATABASE ECOSYSTEM
├── 1. FOUNDATIONS (what, why, how)
├── 2. DATA REPRESENTATION (embeddings)
├── 3. SIMILARITY SEARCH (metrics + indexes)
├── 4. RETRIEVAL PATTERNS (RAG, hybrid, recommendations)
├── 5. DATABASE SYSTEMS (which DB, when, how)
├── 6. PRODUCTION & MLOPS (deploy, monitor, scale)
└── 7. CONSULTING (client work, assessment, ROI)
```

---

### LEVEL 1 → LEVEL 2 → LEVEL 3 Full Tree

#### PILLAR 1: FOUNDATIONS
```
1.1 Why Vector Databases Exist
    1.1.1 Limitations of exact-match databases (SQL)
    1.1.2 The semantic gap problem
    1.1.3 Market overview and growth (377% YoY adoption in 2025)

1.2 What Are Embeddings
    1.2.1 Vectors as meaning representation
    1.2.2 Vector space geometry (distance = similarity)
    1.2.3 Famous examples (Word2Vec king-queen arithmetic)

1.3 Embedding Models
    1.3.1 Evolution: Word2Vec → BERT → Modern (Gen 1/2/3)
    1.3.2 Dense embeddings (OpenAI, BGE, Cohere, Voyage, Jina)
    1.3.3 Sparse embeddings (BM25, SPLADE, BM42)  ← [NEEDS DEPTH]
    1.3.4 Multi-vector / late interaction (ColBERT, ColPali)  ← [NEEDS DEPTH]
    1.3.5 Multimodal (CLIP, ImageBind, SigLIP)
    1.3.6 Domain-specific (voyage-code, medical BERT, legal BERT)
    1.3.7 Model selection (MTEB leaderboard, task-based selection)
    1.3.8 Matryoshka embeddings (variable dimensions)
    1.3.9 Binary embeddings (1-bit, extreme compression)
    1.3.10 int8 quantized embeddings

1.4 Chunking Strategies
    1.4.1 Fixed-size chunking
    1.4.2 Recursive character splitting
    1.4.3 Semantic chunking
    1.4.4 Document-aware chunking (headings, sections)
    1.4.5 Late chunking (embed full doc, then split)  ← [NEEDS DEPTH]
    1.4.6 Contextual retrieval (Anthropic's method)  ← [NEEDS DEPTH]
    1.4.7 Parent-child chunking
    1.4.8 Sentence-window retrieval
    1.4.9 Chunk sizing guidelines and benchmarks
```

#### PILLAR 2: SIMILARITY SEARCH
```
2.1 Distance Metrics
    2.1.1 Cosine similarity (formula, use cases)
    2.1.2 Euclidean (L2) distance
    2.1.3 Dot product (inner product)
    2.1.4 Manhattan (L1) distance
    2.1.5 Hamming distance (binary vectors)
    2.1.6 Jaccard similarity (sets)
    2.1.7 Normalized vectors: metric equivalence
    2.1.8 Binary quantization distances
    2.1.9 int8 distance calculations

2.2 ANN Indexing Algorithms
    2.2.1 Brute-force / Flat (baseline, exact)
    2.2.2 HNSW (Hierarchical Navigable Small World)
        - Construction, layers, M, efConstruction, efSearch
        - Memory usage formulas
    2.2.3 IVF (Inverted File Index)
        - K-means partitioning, nlist, nprobe
        - IVF-Flat, IVF-SQ8, IVF-PQ variants
    2.2.4 Product Quantization (PQ)
        - Codebook learning, sub-vectors, compression ratios
        - OPQ (Optimized PQ)
    2.2.5 Scalar Quantization (SQ8/SQ4)
    2.2.6 Binary Quantization (BQ)
    2.2.7 LSH (Locality-Sensitive Hashing)
    2.2.8 ANNOY (random forest trees)
    2.2.9 ScaNN (Google, anisotropic quantization)
    2.2.10 DiskANN / Vamana (Microsoft, SSD-based)
    2.2.11 Combined indexes (HNSW+PQ, IVF+PQ, etc.)
    2.2.12 GPU indexes (FAISS, Milvus GPU)

2.3 Filtered Search (The Hard Problem)  ← [NEEDS DEPTH]
    2.3.1 Pre-filtering vs post-filtering vs in-graph filtering
    2.3.2 HNSW degradation with tight filters
    2.3.3 Qdrant's payload index approach
    2.3.4 ACORN algorithm
    2.3.5 Milvus partition-based filtering
    2.3.6 Practical filter design guidelines
```

#### PILLAR 3: RETRIEVAL PATTERNS
```
3.1 Basic Semantic Search
    3.1.1 Query → embed → search → return
    3.1.2 Top-k retrieval
    3.1.3 Threshold-based filtering

3.2 Keyword Search (BM25)
    3.2.1 TF-IDF foundation
    3.2.2 BM25 formula and parameters
    3.2.3 When keyword beats semantic

3.3 Hybrid Search  ← [NOTEBOOK 07]
    3.3.1 Dense + sparse combination
    3.3.2 Score fusion: RRF (Reciprocal Rank Fusion)
    3.3.3 Score fusion: linear combination
    3.3.4 SPLADE sparse embeddings
    3.3.5 BM42 (Qdrant's hybrid sparse)
    3.3.6 ColBERT late interaction
    3.3.7 Multi-stage pipelines
    3.3.8 Implementation by DB

3.4 RAG (Retrieval Augmented Generation)  ← [NOTEBOOK 06]
    3.4.1 Basic RAG architecture
    3.4.2 Indexing pipeline design
    3.4.3 Query pipeline design
    3.4.4 Prompt construction

3.5 Advanced RAG Patterns  ← [NOTEBOOK 06]
    3.5.1 HyDE (Hypothetical Document Embeddings)
    3.5.2 Multi-query expansion
    3.5.3 Parent document retrieval
    3.5.4 Contextual retrieval (Anthropic)
    3.5.5 Re-ranking (cross-encoders)
    3.5.6 FLARE (Forward-Looking Active Retrieval)
    3.5.7 Self-RAG
    3.5.8 Corrective RAG (CRAG)
    3.5.9 GraphRAG (Microsoft)
    3.5.10 Agentic RAG

3.6 Recommendations
    3.6.1 Content-based filtering
    3.6.2 Two-tower model architecture
    3.6.3 Real-time vs pre-computed embeddings
    3.6.4 Cold start handling

3.7 Anomaly Detection
    3.7.1 Distance-based anomaly scoring
    3.7.2 Applications: fraud, log analysis, QA

3.8 Deduplication & Near-Duplicate Detection
    3.8.1 MinHash + LSH
    3.8.2 Embedding-based deduplication
    3.8.3 Threshold tuning
```

#### PILLAR 4: DATABASE SYSTEMS
```
4.1 Database Types
    4.1.1 Dedicated vector DBs vs extensions vs libraries

4.2 Dedicated Vector Databases
    4.2.1 Pinecone (managed, serverless)
    4.2.2 Weaviate (open-source, modules)
    4.2.3 Milvus / Zilliz (scale, GPU)
    4.2.4 Qdrant (Rust, performance)
    4.2.5 ChromaDB (simple, embedded)
    4.2.6 LanceDB (serverless, S3-based)
    4.2.7 Vespa (enterprise search engine)
    4.2.8 Turbopuffer (serverless, new)  ← [NEEDS ADDITION]

4.3 Vector Extensions / Plugins
    4.3.1 pgvector (PostgreSQL)
    4.3.2 Elasticsearch / OpenSearch k-NN  ← [NEEDS DEPTH]
    4.3.3 MongoDB Atlas Vector Search  ← [NEEDS ADDITION]
    4.3.4 Redis Stack (RedisSearch)
    4.3.5 Azure AI Search  ← [NEEDS ADDITION]
    4.3.6 ClickHouse vector search  ← [NEEDS ADDITION]
    4.3.7 SQL Server 2025 vector search  ← [NEEDS ADDITION]

4.4 Libraries (not databases)
    4.4.1 FAISS (Meta, most algorithms)
    4.4.2 Annoy (Spotify)
    4.4.3 hnswlib (pure HNSW)
    4.4.4 ScaNN (Google)
    4.4.5 Usearch

4.5 Selection Framework  ← [CONSULTING CRITICAL]
    4.5.1 Decision matrix by use case
    4.5.2 Selection by scale (vectors count)
    4.5.3 Selection by latency requirements
    4.5.4 Selection by filter complexity
    4.5.5 Build vs buy decision
    4.5.6 Vendor lock-in considerations

4.6 Multi-Tenancy  ← [NEEDS DEPTH]
    4.6.1 Namespace/collection-per-tenant
    4.6.2 Filter-based tenancy (single collection + tenant_id filter)
    4.6.3 DB-per-tenant
    4.6.4 Weaviate multi-tenancy
    4.6.5 Security and data isolation

4.7 Schema Design Patterns
    4.7.1 Payload/metadata design
    4.7.2 Versioning embeddings
    4.7.3 Multiple vectors per point (Qdrant named vectors)
    4.7.4 Sparse + dense in same record
```

#### PILLAR 5: PRODUCTION & MLOPS  ← [NOTEBOOK 08]
```
5.1 Data Ingestion Pipelines
    5.1.1 Batch ingestion (ETL)
    5.1.2 Streaming ingestion (Kafka, Flink)
    5.1.3 Incremental updates
    5.1.4 Handling deletes and updates
    5.1.5 Document parsing (PDF, HTML, Word, code)
    5.1.6 Deduplication during ingestion

5.2 Infrastructure & Deployment
    5.2.1 Sizing guide (vectors × dims × bytes × overhead)
    5.2.2 RAM vs SSD vs disk planning
    5.2.3 CPU vs GPU tradeoffs
    5.2.4 Kubernetes deployment patterns
    5.2.5 Docker compose for dev
    5.2.6 Cloud-managed options comparison

5.3 High Availability & Durability
    5.3.1 Replication strategies per DB
    5.3.2 Backup and restore procedures
    5.3.3 Disaster recovery

5.4 Performance & Optimization
    5.4.1 Benchmarking methodology
    5.4.2 Latency optimization (index tuning)
    5.4.3 Throughput optimization (batching)
    5.4.4 Cost optimization strategies
    5.4.5 Quantization decision tree

5.5 Monitoring & Observability
    5.5.1 Key metrics: QPS, p50/p95/p99 latency
    5.5.2 Index health monitoring
    5.5.3 Embedding drift detection
    5.5.4 Data quality monitoring
    5.5.5 Alerting setup

5.6 Security
    5.6.1 Authentication (API keys, tokens)
    5.6.2 Authorization (RBAC)
    5.6.3 Encryption at rest and in transit
    5.6.4 Data privacy (PII in embeddings)
    5.6.5 Tenant isolation

5.7 MLOps for Embeddings
    5.7.1 Model versioning
    5.7.2 Re-embedding strategy (model upgrade)
    5.7.3 A/B testing retrieval
    5.7.4 Online vs offline evaluation
    5.7.5 Continuous improvement loop
```

#### PILLAR 6: EVALUATION & QA  ← [NOTEBOOK 10]
```
6.1 Retrieval Evaluation
    6.1.1 Precision@k, Recall@k, NDCG
    6.1.2 MRR (Mean Reciprocal Rank)
    6.1.3 Hit rate
    6.1.4 BEIR benchmark suite
    6.1.5 MTEB leaderboard

6.2 RAG Evaluation (RAGAS Framework)
    6.2.1 Context Precision
    6.2.2 Context Recall
    6.2.3 Faithfulness
    6.2.4 Answer Relevancy
    6.2.5 Factual Correctness
    6.2.6 LLM-as-judge methodology

6.3 Building Evaluation Datasets
    6.3.1 Golden dataset creation (manual)
    6.3.2 LLM-generated Q&A pairs
    6.3.3 User click logs as implicit signal

6.4 Continuous Evaluation
    6.4.1 CI/CD integration (DeepEval)
    6.4.2 Production monitoring (Arize, Braintrust, Maxim)
    6.4.3 Regression testing after model changes

6.5 A/B Testing
    6.5.1 Offline vs online evaluation
    6.5.2 Statistical significance for retrieval metrics
```

#### PILLAR 7: CONSULTING PLAYBOOK  ← [NOTEBOOK 09]
```
7.1 Client Assessment Framework
    7.1.1 Data inventory audit (types, volumes, formats)
    7.1.2 Use case identification
    7.1.3 Current stack analysis
    7.1.4 Technical maturity assessment
    7.1.5 Budget and timeline scoping

7.2 Solution Architecture by Industry
    7.2.1 E-commerce (product search, recommendations, visual search)
    7.2.2 Customer support (ticket routing, FAQ bots, agent assist)
    7.2.3 Healthcare (clinical RAG, medical literature, EHR search)
    7.2.4 Legal (contract search, case law, due diligence)
    7.2.5 Finance (fraud detection, document analysis, risk)
    7.2.6 HR & recruitment (resume matching, skill search)
    7.2.7 Software companies (code search, documentation RAG)
    7.2.8 Media & content (content recommendations, tagging)

7.3 Data Migration Strategy
    7.3.1 Legacy data audit and cleaning
    7.3.2 Choosing embedding model for existing data
    7.3.3 Migration pipeline design
    7.3.4 Zero-downtime migration
    7.3.5 Validation and rollback plan

7.4 Capacity Planning & Sizing
    7.4.1 Vector count estimation (documents × chunks/doc)
    7.4.2 Dimension selection impact on storage
    7.4.3 RAM sizing formulas (HNSW, IVF, PQ)
    7.4.4 Query throughput requirements
    7.4.5 Cost estimation template

7.5 Build vs Buy vs Extend
    7.5.1 Dedicated DB vs pgvector decision tree
    7.5.2 Cloud managed vs self-hosted
    7.5.3 Total cost of ownership (TCO) analysis

7.6 Deliverables Framework
    7.6.1 Phase 1 (Proof of Concept): 2-4 weeks
    7.6.2 Phase 2 (Pilot/MVP): 4-8 weeks
    7.6.3 Phase 3 (Production): 8-16 weeks
    7.6.4 Phase 4 (Optimization): ongoing

7.7 ROI & Business Case
    7.7.1 Cost of current solution (manual search, poor match rates)
    7.7.2 Value metrics (CTR improvement, time saved, error reduction)
    7.7.3 Case studies: healthcare 65% doc time reduction, retail +30% CTR
```

---

## NOTEBOOK MASTER PLAN (What Each File Should Contain)

### FILE: 01_Vector_DB_Foundations_and_Embeddings.ipynb
**Status: DONE — Enhancement Needed**

Currently covers:
- ✅ Why vector DBs exist
- ✅ What embeddings are (intuitive, arithmetic examples)
- ✅ Evolution Gen 1-3 (Word2Vec, BERT, Modern)
- ✅ Dense embedding models table
- ✅ Embedding different data types (CLIP, ImageBind, audio, tabular)
- ✅ Chunking strategies (fixed, recursive, semantic, document)
- ✅ Embedding model selection flowchart
- ✅ Matryoshka embeddings
- ✅ MTEB benchmark mention

Missing (TO ADD):
- ❌ Sparse embeddings (BM25, SPLADE, BM42) — what they are, why needed
- ❌ Late chunking (Jina AI's method) — embed full doc first, then pool
- ❌ Contextual retrieval (Anthropic) — prepend chunk context with Claude
- ❌ ColPali — embed PDF pages as images (no parsing needed)
- ❌ Binary embeddings (1-bit) and int8 embeddings as model outputs
- ❌ Practical sizing: how many vectors will my data produce?

---

### FILE: 02_Distance_Metrics_Deep_Dive.ipynb
**Status: DONE — Minor Enhancement Needed**

Currently covers:
- ✅ All 6 metrics with formulas
- ✅ Normalized vectors equivalence (critical insight)
- ✅ Performance comparison table
- ✅ DB support table

Missing (TO ADD):
- ❌ Distance for binary quantized vectors (Hamming more detail)
- ❌ Why negative dot product notation in some DBs (pgvector `<#>` returns negative)
- ❌ Angular distance vs cosine distance (subtle difference in some DBs)

---

### FILE: 03_Indexing_Algorithms_ANN.ipynb
**Status: DONE — Enhancement Needed**

Currently covers:
- ✅ Flat, HNSW, IVF, PQ, SQ, BQ, LSH, ANNOY, ScaNN, DiskANN
- ✅ Combinations (HNSW+PQ, IVF+PQ)
- ✅ Memory budget examples
- ✅ Decision flowchart

Missing (TO ADD):
- ❌ Filtered search problem — why HNSW + metadata filter degrades
- ❌ Pre-filter vs post-filter vs in-graph filtering (with performance comparison)
- ❌ Qdrant's approach to filtered HNSW (separate payload index)
- ❌ Partition-based strategies (Milvus partitions for filter isolation)
- ❌ ACORN algorithm (academic, next gen filtered HNSW)
- ❌ Real-world benchmark numbers from ann-benchmarks.com (2024-2025)

---

### FILE: 04_Vector_DB_Comparison_and_Use_Cases.ipynb
**Status: DONE — Enhancement Needed**

Currently covers:
- ✅ Dedicated DBs: Pinecone, Weaviate, Milvus, Qdrant, Chroma, LanceDB, Vespa
- ✅ Extensions: pgvector, Elasticsearch
- ✅ Library: FAISS
- ✅ Production considerations (HA, backup, security)
- ✅ Architecture examples
- ✅ Cost comparison

Missing (TO ADD):
- ❌ MongoDB Atlas Vector Search — huge enterprise footprint
- ❌ Azure AI Search — Microsoft managed, RBAC, enterprise features
- ❌ OpenSearch k-NN — AWS managed, open-source Elasticsearch fork
- ❌ ClickHouse vector search — analytics + vector hybrid
- ❌ SQL Server 2025 vector support — important for enterprise Windows shops
- ❌ Turbopuffer — new serverless, object-storage native
- ❌ Multi-tenancy deep dive (separate section)
- ❌ Updated cost comparison (2025 pricing)
- ❌ Database migration guide (how to move from one to another)

---

### FILE: 05_ML_Concepts_and_Practical_Patterns.ipynb
**Status: DONE — Enhancement Needed**

Currently covers:
- ✅ Representation learning, transfer learning, contrastive learning
- ✅ RAG architecture (basic + advanced patterns overview)
- ✅ Semantic vs keyword vs hybrid search
- ✅ Two-tower recommendations
- ✅ Anomaly detection
- ✅ Curse of dimensionality
- ✅ Quantization overview (SQ8, PQ, BQ)
- ✅ Dimensionality reduction (PCA, t-SNE, UMAP)
- ✅ Fine-tuning embeddings

Missing (TO ADD):
- ❌ Sparse embeddings deep dive (SPLADE, how it works, code example)
- ❌ ColBERT late interaction (token-level matching, MaxSim operator)
- ❌ Cross-encoder re-ranking (how it differs from bi-encoder)
- ❌ RAGAS evaluation framework (the standard for RAG quality)
- ❌ Production monitoring patterns (embedding drift, QPS tracking)
- ❌ Advanced fine-tuning with LLM-generated synthetic data

---

### FILE: 06_Advanced_RAG_Patterns.ipynb
**Status: TODO — HIGH PRIORITY — CREATE THIS**

Must cover:
- Basic RAG recap (reference to NB05)
- Naive RAG failure modes
- HyDE (Hypothetical Document Embeddings) with code
- Multi-query RAG with code
- Parent-document retrieval with code
- Contextual retrieval (Anthropic's method) with code
- Step-back prompting
- Re-ranking with cross-encoders (Cohere Rerank, BGE-Reranker) with code
- FLARE (Forward-Looking Active Retrieval)
- Self-RAG architecture
- Corrective RAG (CRAG)
- GraphRAG (Microsoft, combines graph + vectors)
- Agentic RAG
- RAGAS evaluation framework with code
- Choosing which advanced pattern for which problem

---

### FILE: 07_Hybrid_Search_and_Advanced_Retrieval.ipynb
**Status: TODO — HIGH PRIORITY — CREATE THIS**

Must cover:
- Why pure dense search is not enough
- BM25 in depth (TF-IDF → BM25, formula, parameters)
- Sparse embeddings: SPLADE architecture and training
- BM42 (Qdrant's improved BM25)
- Dense + sparse hybrid: how to combine
- Reciprocal Rank Fusion (RRF) with worked example and code
- Linear score combination with normalization
- ColBERT architecture (bi-encoder + late interaction MaxSim)
- Multi-stage pipelines (sparse → dense → rerank)
- Implementation: Qdrant hybrid search with code
- Implementation: Elasticsearch hybrid search with code
- Implementation: Weaviate hybrid search with code
- When to use which combination

---

### FILE: 08_Production_Engineering_and_MLOps.ipynb
**Status: TODO — HIGH PRIORITY — CREATE THIS**

Must cover:
- Data ingestion pipeline patterns (ETL, streaming)
- Document parsing (PDF, HTML, DOCX, code) with tools
- Incremental indexing (add/update/delete)
- Schema design for real-world data
- Infrastructure sizing calculator (formula-based)
- Deployment patterns (Docker, K8s)
- Monitoring setup (what to track, how)
- Embedding drift detection
- Cost optimization techniques
- Security hardening checklist
- A/B testing retrieval improvements
- The continuous improvement loop

---

### FILE: 09_Datacore_AI_Consulting_Playbook.ipynb
**Status: TODO — CRITICAL — CREATE THIS**

Must cover:
- How to run a client discovery session
- Client data audit template
- Industry playbooks (e-commerce, healthcare, legal, finance, HR, customer support)
- Architecture decision templates per vertical
- Capacity planning worksheet (with formulas)
- ROI calculation templates
- Phase-based project plan (PoC → Pilot → Production)
- Common objections and how to answer them
- Migration strategy patterns
- Pricing/scoping reference

---

### FILE: 10_Evaluation_and_Quality_Assurance.ipynb
**Status: TODO — HIGH PRIORITY — CREATE THIS**

Must cover:
- Why evaluation matters (hallucinations in 40% of RAG without proper eval)
- Retrieval metrics: Precision@k, Recall@k, NDCG, MRR, Hit Rate
- BEIR benchmark overview
- MTEB leaderboard interpretation
- RAGAS deep dive (all metrics with code)
- Building a golden evaluation dataset
- LLM-generated evaluation data
- CI/CD integration for evaluation
- Production monitoring tools (Arize, Braintrust, Maxim)
- Evaluation-driven development workflow

---

## SESSION LOG

> Use this section to track progress across sessions.
> Each time you resume work, note what was done and what's next.

### Session 1 — 2026-02-28
**What was done:**
- Read all 5 existing notebooks (01-05) — full content reviewed
- Researched latest web knowledge (RAG patterns, ColBERT, SPLADE, RAGAS, enterprise use cases)
- Created this KNOWLEDGE_MAP.md file
- Assessment completed: 5 notebooks need enhancement, 5 new notebooks needed

**Enhancements to existing notebooks (COMPLETED):**
- ✅ NB01: Added sparse embeddings (BM25, SPLADE, BM42), late chunking, contextual retrieval, practical sizing calculator
- ✅ NB02: No changes needed (already A- quality)
- ✅ NB03: Added Section 10 "Filtered Search Problem" with pre/post/in-graph filtering strategies, Qdrant approach, ACORN
- ✅ NB04: Added Section 3.5 with MongoDB Atlas, Azure AI Search, OpenSearch k-NN, ClickHouse, SQL Server 2025, Turbopuffer
- ✅ NB05: Added ColBERT / late interaction section (Section 3.5) and RAGAS framework section (Section 11)

**New notebooks created (COMPLETED):**
- ✅ NB06: 06_Advanced_RAG_Patterns.ipynb — HyDE, Multi-Query, Re-Ranking, Self-RAG, CRAG, GraphRAG, Agentic RAG, Step-Back
- ✅ NB07: 07_Hybrid_Search_and_Advanced_Retrieval.ipynb — BM25 deep dive, RRF, dense+sparse, implementation in Qdrant/ES/pgvector
- ✅ NB09: 09_Datacore_AI_Consulting_Playbook.ipynb — Client assessment, 7 industry playbooks, ROI calculator, migration, objections

**Still TODO (for next session):**
- ❌ NB08: Production Engineering & MLOps — data pipelines, monitoring, deployment
- ❌ NB10: Evaluation & Quality Assurance — BEIR, MTEB, RAGAS deep dive, CI/CD

### Next Session — START HERE
**Read this file first, then continue with:**
1. Create NB08: 08_Production_Engineering_and_MLOps.ipynb
   - Data ingestion pipelines (batch ETL, streaming Kafka)
   - Document parsing tools (PDFMiner, Azure Doc Intelligence, Unstructured.io)
   - Incremental indexing (add/update/delete)
   - Infrastructure sizing (formulas + worked examples)
   - Monitoring setup (QPS, latency p99, drift detection)
   - Cost optimization techniques
   - Security checklist
   - A/B testing retrieval

2. Create NB10: 10_Evaluation_and_Quality_Assurance.ipynb
   - Retrieval metrics: Precision@k, Recall@k, NDCG, MRR, Hit Rate
   - BEIR benchmark overview (how to use it to pick embedding models)
   - MTEB leaderboard interpretation (what to look for)
   - RAGAS deep dive (all metrics + code)
   - Building golden evaluation datasets
   - LLM-generated eval data (synthetic)
   - CI/CD integration (DeepEval)
   - Production monitoring tools (Arize, Braintrust, Maxim)

3. Enhancement: Update NB02 with binary/int8 distance nuances
4. Enhancement: Update NB04 summary to include new databases in comparison table

---

## QUICK REFERENCE: KEY CONCEPTS CHEAT SHEET

### The Vector Search Stack
```
RAW DATA  →  EMBEDDING MODEL  →  VECTOR DB  →  APPLICATION
   │               │                 │               │
Text/Image      OpenAI/BGE/        Qdrant/         RAG/Search/
Audio/Video     CLIP/SPLADE        Pinecone/       Recommend/
Tabular         ColBERT            pgvector        Anomaly
```

### When to Use Which Embedding
| Need | Model Type | Example |
|------|-----------|---------|
| Semantic text search | Dense | OpenAI 3-small, BGE-M3 |
| Keyword + semantic hybrid | Sparse + Dense | SPLADE + BGE |
| PDF/Document search (no parsing) | Vision (ColPali) | ColPali |
| Image search | Vision | CLIP ViT-L/14 |
| Code search | Code-specific | voyage-code-3 |
| Cross-modal (text ↔ image) | Multimodal | CLIP, ImageBind |
| Max quality text retrieval | Late interaction | ColBERT |
| Ultra-cheap, embedded | Dense small | all-MiniLM-L6-v2 |

### When to Use Which Vector DB
| Scenario | Recommended DB |
|----------|---------------|
| Prototype in minutes | ChromaDB or LanceDB |
| Already on PostgreSQL | pgvector |
| Already on Elasticsearch | ES vector search |
| Already on MongoDB | MongoDB Atlas |
| Already on AWS | OpenSearch or Pinecone |
| Production, no ops team | Pinecone Serverless |
| Max performance, filtering | Qdrant |
| Billion-scale, GPU | Milvus / Zilliz |
| Cost-sensitive, large data | LanceDB on S3 |
| Enterprise Windows stack | SQL Server 2025 |
| Multi-tenant SaaS | Weaviate |

### Capacity Planning Quick Formula
```
Storage (GB) = (num_vectors × dims × bytes_per_dim) / 1e9 × overhead_factor
  - float32:   4 bytes/dim, overhead 1.5-2x (HNSW), 1.1x (IVF)
  - int8/SQ8:  1 byte/dim
  - Binary/BQ: 0.125 bytes/dim

Example: 10M docs × 5 chunks/doc = 50M vectors
         50M × 1024 dims × 4 bytes × 1.7 = ~340 GB (HNSW float32)
         50M × 1024 dims × 1 byte  × 1.2 = ~62 GB  (HNSW SQ8)
```

### RAG Quality Metrics (RAGAS)
| Metric | Measures | Target |
|--------|----------|--------|
| Context Precision | % of retrieved chunks actually used | > 0.7 |
| Context Recall | % of needed info was retrieved | > 0.8 |
| Faithfulness | % of answer claims supported by context | > 0.9 |
| Answer Relevancy | How directly answer addresses question | > 0.8 |

---

## IMPORTANT EXTERNAL RESOURCES

- MTEB Leaderboard: https://huggingface.co/spaces/mteb/leaderboard
- ANN Benchmarks: https://ann-benchmarks.com/
- BEIR Benchmark: https://github.com/beir-cellar/beir
- RAGAS Framework: https://docs.ragas.io/
- Qdrant Documentation: https://qdrant.tech/documentation/
- Milvus Documentation: https://milvus.io/docs
- pgvector GitHub: https://github.com/pgvector/pgvector
- LangChain Docs: https://python.langchain.com/docs
- LlamaIndex Docs: https://docs.llamaindex.ai/

---
*This file was last updated by Claude Code on 2026-02-28.*
*Next update: After each notebook enhancement session.*
