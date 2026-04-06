import time

import embeddings
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from project.run_sentiment import CNNSentimentKim, encode_sentiment_data
from run_sentiment import SentenceSentimentTrain

from datasets import load_dataset

EMBEDDING_SIZE = 50


def predictions_dataframe(predictions, sentences):
    pass


@st.cache(allow_output_mutation=True)
def load_glue_dataset():
    pass


#  st.subheader("Encode training data as nxk Glove embeddings tensor representations")
@st.cache(allow_output_mutation=True)
def load_data(dataset, n_train, n_val):
    pass


def render_run_sentiment_interface():

    pass
