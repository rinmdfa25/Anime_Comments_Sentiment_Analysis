# Anime Comments Sentiment Analysis

An NLP Solution to identify and predict sentiment from Anime reviews

## Sources

### Datasets

The datasets were made by NatLee · Leonardo Moraes with the source

```
https://www.kaggle.com/datasets/natlee/myanimelist-comment-dataset?select=animeReviewsOrderByTime.csv
```

And Licensed by Open Data Commons 1.0

```
https://opendatacommons.org/licenses/dbcl/1-0/
```

### Models

The model were used from cardiffnlp

```
https://huggingface.co/cardiffnlp/twitter-roberta-base-sentiment-latest
```

And Licensed by Creative Commons Attribution 4.0 International

```
https://huggingface.co/datasets/choosealicense/licenses/blob/main/markdown/cc-by-4.0.md
```

### Prerequisites

Make sure you have Python installed (v3.10+ recommended).

If you don't have uv please follow the instruction below

```
https://docs.astral.sh/uv/getting-started/installation/
```

## HOW TO RUN

### Using requirements.txt

- Clone The Repository

```bash
git clone https://github.com/rinmdfa25/nolimit-ds-test-Raihan-Muhammad-Daffa.git
```

- Create a Virtual Environment

```bash
uv venv
```

- Activate the Virtual Environment

```bash
.venv\Scripts\activate
```

- Install dependencies using requirements.txt

```bash
uv pip install -r requirements.txt
```

- Initialize Git LFS (for big files)

```bash
git lfs install
git lfs pull
```

- Run The Notebook using .venv kernels

### Using uv.sync

- Clone The Repository

```bash
git clone https://github.com/rinmdfa25/nolimit-ds-test-Raihan-Muhammad-Daffa.git
```

- Create a Virtual Environment

```bash
uv venv
```

- Activate the Virtual Environment

```bash
.venv\Scripts\activate
```

- Initialize synchronization using sync

```bash
uv sync
```

- Initialize Git LFS (for big files)

```bash
git lfs install
git lfs pull
```

- Run The Notebook using .venv kernels

## Models

Because the size of the chosen model components exceeds GitHub's file limitations, the weights must be added manually to your local repository workspace:

1. Download the datasets of animeReviewsOrderByTime.csv and model.safetensors from the drive (https://drive.google.com/drive/folders/1oEtlu3-AWPAZJk5nZ48mInctrJs8tbms?usp=drive_link) or use install it from git lfs
2. Extract the archive directly into the root directory of this project.
3. Ensure that the files are positioned exactly as shown below:

```text
nolimit-ds-test-Raihan-Muhammad-Daffa/
|
├── data/
|   └── animeReviewsOrderByTime.csv
└── models/
    ├── best_model.joblib         # The chosen classification model head
    └── roberta_encoder/          # The chosen text embedding model directory
        ├── config.json
        └── model.safetensors
```

## Pipelines

Heres the pipeline of all phases
![pipeline](doc/AnimeCommentSentimentAnalysis-FlowChart.png) <br/>

## Deployment

The deployment for the models in Hugging face

### HuggingFace Space

```
https://huggingface.co/spaces/rinmdfa/anime-comment-sentiment-api
```

### HuggingFace Model

```
https://huggingface.co/rinmdfa/anime-comments-sentiment-predictor
```
