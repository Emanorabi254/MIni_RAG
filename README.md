# Mini-RAG-APP

This is a minimal implementation of the RAG model for Question and Answering.

## Requirements

- Python 3.8 or later

### Install Python using MiniConda

1) Download and install MiniConda from [here](https://docs.anaconda.com/free/miniconda/#quick-command-line-install)
2) Create a new environment using the following command:
```bash
$ conda create -n mini-RaG-APP python=3.8
```
3) Activate the environment:
```bash
$ conda activate mini-RaG-APP 
```

### (Optional) Setup your command Line interface for better readability

```bash
export PSI="\[\033[01;32m\]u@\h:\w\n\[\033[00m\]\$ "
```

## Installation

### Install the required packages

```bash
$ pip install -r requirements.txt
```

### setup the environment variables

```bash
$ cp .env.example .env
```

set your environment variables in the `env` file. Like `OPENAI_API_KEY` value.

## Run the FastAPI Server

```bash
$ uvicorn main:app --reload --host 0.0.0.0 --port 5000
```

## POSTMAN Collection

Download the POSTMAN collection from [/assets/Mini_RAG_APP.postman_collection.json](/assets/Mini_RAG_APP.postman_collection.json)