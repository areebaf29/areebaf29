<div align="center">

# Areeba Fatima

**MCA (Data Science) | Final Year**

Turning raw data into working ML applications, and learning to host them on AWS.

[![GitHub](https://img.shields.io/badge/GitHub-areebaf29-1E3A8A?style=flat-square&logo=github&logoColor=white)](https://github.com/areebaf29) [![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-1E3A8A?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/areebaf29) ![Profile Views](https://komarev.com/ghpvc/?username=areebaf29&style=flat-square&color=1E3A8A&label=Profile+Views)

[Projects](#featured-projects) | [Open source](#open-source) | [Toolbox](#toolbox)

</div>

## Featured projects

### [ReviewLens](https://github.com/areebaf29/reviewlens)
Ask questions about customer reviews and get answers that cite the reviews. It mixes vector and BM25 search, and says "not enough evidence" when the reviews don't cover the question.

`RAG` `Chroma` `BM25` | *Default mode returns verbatim review sentences; a language model is optional.*

### [Medallion Pipeline](https://github.com/areebaf29/ecommerce-medallion-pipeline)
Turns messy order files into clean Bronze, Silver and Gold tables, with six data-quality rules and rejected rows kept with their reasons.

`PySpark` `Delta Lake` `Data quality` | *Synthetic data, run locally, not on Databricks.*

### [Resume Ranker](https://github.com/areebaf29/resume-ranker)
Ranks resumes against a job description and shows which skills matched and which are missing.

`BM25` `NLP` `CLI` | *No OCR, so scanned PDFs are not supported.*

### [Shipfolio](https://github.com/areebaf29/shipfolio)
Summarizes a git repository using only what its history records, and names the source of every number.

`Git` `CLI` `Python` | *Commit metadata is not verified identity.*

### [Churn Prediction](https://github.com/areebaf29/customer-churn-prediction)
Compares logistic regression, random forest and gradient boosting on telco churn, with a Streamlit app.

`scikit-learn` `Streamlit` | *The dataset is added separately.*

### [gamerIQ](https://github.com/areebaf29/gamerIQ)
A Flask app that predicts addiction risk and player type from gaming habits.

`Flask` `scikit-learn` | *Synthetic data, so accuracy shows how well the models learn the generating rules. Engagement is a playtime threshold, not clustering.*

Also: [NexGuard](https://github.com/areebaf29/SIH-26145) (SIH 2026 monitoring design, docs only), [SNITCH](https://github.com/areebaf29/SNITCH) (sales cleaning and EDA, revenue figures unreliable), [Cassendra](https://github.com/areebaf29/Cassendra_forensicinvestigation) (forensic investigation database).

## Open source

<!-- OSS-LIST:START -->
- ![merged](https://img.shields.io/badge/-merged-6f42c1?style=flat-square) [neuml/txtai #1829](https://github.com/neuml/txtai/pull/1829): Record id offset in the Annoy backend so saved indexes pass exists()
- ![merged](https://img.shields.io/badge/-merged-6f42c1?style=flat-square) [quickwit-oss/tantivy-py #780](https://github.com/quickwit-oss/tantivy-py/pull/780): Raise ValueError instead of panicking when search limit is 0
- ![merged](https://img.shields.io/badge/-merged-6f42c1?style=flat-square) [akshaysharma1088/dataranger #109](https://github.com/akshaysharma1088/dataranger/pull/109): Add an Airflow DAG example for a daily patrol
- ![merged](https://img.shields.io/badge/-merged-6f42c1?style=flat-square) [akshaysharma1088/dataranger #108](https://github.com/akshaysharma1088/dataranger/pull/108): Support Discord webhooks in --notify-webhook
- ![open](https://img.shields.io/badge/-open-2da44e?style=flat-square) [stanfordnlp/dspy #11132](https://github.com/stanfordnlp/dspy/pull/11132): fix(utils): serialize non-finite floats as null in json_utils
- ![open](https://img.shields.io/badge/-open-2da44e?style=flat-square) [mem0ai/mem0 #8358](https://github.com/mem0ai/mem0/pull/8358): fix(server): skip expired memories in the entities listing
- ![open](https://img.shields.io/badge/-open-2da44e?style=flat-square) [mem0ai/mem0 #8350](https://github.com/mem0ai/mem0/pull/8350): fix(proxy): pass entity ids to search inside filters
- ![open](https://img.shields.io/badge/-open-2da44e?style=flat-square) [docling-project/docling-core #1161](https://github.com/docling-project/docling-core/pull/1161): fix: raise instead of looping when a character cannot fit the token budget
- ![open](https://img.shields.io/badge/-open-2da44e?style=flat-square) [qdrant/qdrant-client #1788](https://github.com/qdrant/qdrant-client/pull/1788): fix: keep prefetch limits when grouping local queries
- ![open](https://img.shields.io/badge/-open-2da44e?style=flat-square) [docling-project/docling #5900](https://github.com/docling-project/docling/pull/5900): fix: detect an email message from its header block
- ![open](https://img.shields.io/badge/-open-2da44e?style=flat-square) [run-llama/llama_index #24887](https://github.com/run-llama/llama_index/pull/24887): Send an explicit per-call think=False to Ollama
- ![open](https://img.shields.io/badge/-open-2da44e?style=flat-square) [run-llama/llama_index #24837](https://github.com/run-llama/llama_index/pull/24837): Keep the indentation of every line in a split code chunk
- ![open](https://img.shields.io/badge/-open-2da44e?style=flat-square) [567-labs/instructor #3213](https://github.com/567-labs/instructor/pull/3213): Accept tool call results whose message content is blank
- ![open](https://img.shields.io/badge/-open-2da44e?style=flat-square) [stanfordnlp/dspy #11065](https://github.com/stanfordnlp/dspy/pull/11065): Preserve row boundaries in Prediction.from_completions when records carry dif...
- ![open](https://img.shields.io/badge/-open-2da44e?style=flat-square) [microsoft/semantic-kernel #15022](https://github.com/microsoft/semantic-kernel/pull/15022): Python: Treat a developer message as a system message in the Anthropic, Bedro...
- ![open](https://img.shields.io/badge/-open-2da44e?style=flat-square) [milvus-io/pymilvus #3988](https://github.com/milvus-io/pymilvus/pull/3988): Retry the RPC when connection recovery fails
- ![open](https://img.shields.io/badge/-open-2da44e?style=flat-square) [stanfordnlp/dspy #11051](https://github.com/stanfordnlp/dspy/pull/11051): Count failed items as done in ParallelExecutor
- ![open](https://img.shields.io/badge/-open-2da44e?style=flat-square) [nmslib/hnswlib #714](https://github.com/nmslib/hnswlib/pull/714): Resume random generator state when unpickling an index
- ![open](https://img.shields.io/badge/-open-2da44e?style=flat-square) [spotify/voyager #165](https://github.com/spotify/voyager/pull/165): Reject non-positive num_dimensions and M below 2 in Index constructor
- ![open](https://img.shields.io/badge/-open-2da44e?style=flat-square) [milvus-io/pymilvus #3966](https://github.com/milvus-io/pymilvus/pull/3966): fix: reject empty search data in is_legal_search_data
- ![open](https://img.shields.io/badge/-open-2da44e?style=flat-square) [nmslib/hnswlib #710](https://github.com/nmslib/hnswlib/pull/710): Validate query dimensionality in knn_query
- ![open](https://img.shields.io/badge/-open-2da44e?style=flat-square) [isaacus-dev/semchunk #33](https://github.com/isaacus-dev/semchunk/pull/33): Raise a clear error for chunk sizes below one
<!-- OSS-LIST:END -->

## Toolbox

![Python](https://img.shields.io/badge/-Python-1E3A8A?style=flat-square&logo=python&logoColor=white) ![Java](https://img.shields.io/badge/-Java-1E3A8A?style=flat-square) ![C++](https://img.shields.io/badge/-C++-1E3A8A?style=flat-square&logo=cplusplus&logoColor=white) ![scikit-learn](https://img.shields.io/badge/-scikit--learn-1E3A8A?style=flat-square&logo=scikitlearn&logoColor=white) ![Pandas](https://img.shields.io/badge/-Pandas-1E3A8A?style=flat-square&logo=pandas&logoColor=white) ![PySpark](https://img.shields.io/badge/-PySpark-1E3A8A?style=flat-square&logo=apachespark&logoColor=white) ![AWS](https://img.shields.io/badge/-AWS-1E3A8A?style=flat-square) ![Git](https://img.shields.io/badge/-Git-1E3A8A?style=flat-square&logo=git&logoColor=white) ![MySQL](https://img.shields.io/badge/-MySQL-1E3A8A?style=flat-square&logo=mysql&logoColor=white) ![SQLite](https://img.shields.io/badge/-SQLite-1E3A8A?style=flat-square&logo=sqlite&logoColor=white)
