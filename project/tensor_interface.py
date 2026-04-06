import numpy as np
import plotly.graph_objects as go
import streamlit as st
from project.interface.streamlit_utils import render_function
from show_tensor import tensor_figure

from minitorch import SimpleBackend, Tensor, index_to_position, operators, to_index
from minitorch.tensor_data import TensorData


def st_select_index(tensor_shape, n_cols=3):
    pass


def st_visualize_storage(tensor: Tensor, selected_position: int, max_size=10):
    pass


def st_visualize_tensor(
    tensor: Tensor, highlighted_index, strides=None, show_value=True
):
    pass


def interface_visualize_tensor(tensor: Tensor, hide_function_defs: bool):
    pass


def interface_index_to_position(tensor: Tensor, hide_function_defs: bool):
    pass


def interface_to_index(tensor: Tensor, hide_function_defs: bool):
    pass


def interface_strides(tensor: Tensor, hide_function_defs: bool):
    pass


def interface_permute(tensor: Tensor, hide_function_defs: bool):
    pass


def st_eval_error_message(expression: str, error_msg: str):
    pass


def render_tensor_sandbox(hide_function_defs: bool):
    st.write("## Sandbox for Tensors")
    st.write("**Define your tensor**")
    # Consistent random number generator
    rng = np.random.RandomState(42)
    # col1, col2 = st.columns(2)
    tensor_shape = st_eval_error_message(
        st.text_input("Tensor shape", value="(2, 2, 2)"),
        "Tensor shape must be defined as an in-line tuple, i.e. (2, 2, 2)",
    )
    tensor_size = int(operators.prod(tensor_shape))
    random_tensor = st.checkbox("Fill tensor with random numbers", value=True)
    if random_tensor:
        tensor_data = np.round(rng.rand(tensor_size), 2)
        st.write("**Tensor data storage:**")
        # Visualize horizontally
        st.write(tensor_data.reshape(1, -1))
    else:
        tensor_data = st_eval_error_message(
            st.text_input("Tensor data storage", value=str(list(range(tensor_size)))),
            "Tensor data storage must be defined as an in-line list, i.e. [1, 2, 3, 4]",
        )

    try:
        test_tensor = Tensor.make(tensor_data, tensor_shape, backend=SimpleBackend)
    except AssertionError as e:
        storage_size = len(tensor_data)
        if tensor_size != storage_size:
            st.error(
                f"Tensor data storage must define all values in shape ({tensor_size} != {storage_size    })"
            )
        else:
            st.error(e)
        return

    select_fn = {
        "Visualize Tensor Definition": interface_visualize_tensor,
        "Visualize Tensor Strides": interface_strides,
        "function: index_to_position": interface_index_to_position,
        "function: to_index": interface_to_index,
        "function: TensorData.permute": interface_permute,
    }

    selected_fn = st.selectbox("Select an interface", options=list(select_fn.keys()))

    select_fn[selected_fn](test_tensor, hide_function_defs)
