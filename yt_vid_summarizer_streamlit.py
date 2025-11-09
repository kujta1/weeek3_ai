from unittest import result
import streamlit as st
from yt_vid_summarizer import YoutubeVideoSummarizer
if "messages" not in st.session_state:
    st.session_state.messages = []
if "result" not in st.session_state:
    st.session_state.result = None
with st.sidebar:
    st.title("GenAI Bootcamp")
    st.header("Week 3 Project")
    st.subheader("YouTube Video Summarization App")
    st.markdown(
        """
        This is a simple YouTube video summarization application using a Large Language Model (LLM).
        You can enter the URL of a YouTube video and receive a summary from the LLM.
        """
    )

    def on_model_change():
        st.session_state.messages = []
        st.rerun()

    def on_embedding_model_change():
        st.session_state.messages = []
        st.rerun()

    model = st.selectbox(
        "Select Model",
        options=[
            "gpt-4o-mini",
            "llama3.2"
        ],
        index=0,
        on_change=on_model_change,
    )
    embd_model = st.selectbox(
        "Select Embedding model",
        options=[
            "openai",
            "chroma",
            "nomic",
        ],
        index=0,
        on_change=on_embedding_model_change,
    )
    if model.startswith("gpt"):
        st.session_state.llm_app = YoutubeVideoSummarizer(
            llm_type='openai', llm_model_name="gpt-4", embedding_type=embd_model)
    else:
        st.session_state.llm_app = YoutubeVideoSummarizer(
            llm_type='ollama', llm_model_name=model, embedding_type=embd_model)
    if model not in ["gpt-4"]:
        temperature = st.slider(
            " Select Temperature",
            min_value=0.0,
            max_value=1.0,
            value=0.7,
            step=0.05,
            help="Higher values makes the answer more diverse, and less similar with previous answers."
        )
    else:
        temperature = 1.0
    max_tokens = st.slider(
        "Select Max Tokens",
        min_value=1024,
        max_value=4096,
        value=1024,
        step=128,
        help="Set the maximum number of tokens in the response."
    )
st.markdown("## Summarize the youtube video")
st.markdown("\n\n")
chat_enabled = False

with st.form("summarize_form"):
    url = st.text_input("Enter the URL of the youtube video to summarize:")
    submitted = st.form_submit_button("Summarize Video")
    if submitted:
        if not url:
            st.error("Please enter a valid URL.")
        else:
            with st.spinner("Summarizing the video, please wait, it is not an easy process..."):
                st.session_state.result = st.session_state.llm_app.process_video(
                    url=url,
                )
            st.markdown("### Summary:")
            st.markdown("Video Title: " + st.session_state.result['title'])

            st.markdown(st.session_state.result['summary'])
            chat_enabled = True
            st.session_state.messages.append({
                "role": "assistant",
                "content": f"Loaded video: {st.session_state.result.get('title', 'unknown')}"
            })
            st.session_state.messages.append({
                "role": "assistant",
                "content": f"Summarized video: {st.session_state.result.get('summary', 'unknown')}"
            })

st.markdown("## Ask questions about the video")
st.markdown("\n\n")

if st.session_state.result is not None and (prompt := st.chat_input("Type your message here...")):
    st.session_state.messages.append(
        {
            "role": "user",
            "content": f"{prompt}"
        }
    )
    for message in st.session_state.messages[:-1]:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = st.session_state.llm_app.process_query(
                st.session_state.result,
                prompt
            )
            st.markdown(response)
            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": f"{response}"
                }
            )


# if prompt := st.chat_input("Type your message here..."):
#     st.session_state.messages.append(
#         {
#             "role": "user",
#             "content": f"{prompt}"
#         }
#     )
#     for message in st.session_state.messages[:-1]:
#         with st.chat_message(message["role"]):
#             st.markdown(message["content"])
#     with st.chat_message("user"):
#         st.markdown(prompt)

#     # get assistant's response
#     with st.chat_message("assistant"):
#         with st.spinner("Thinking..."):
#             response = st.session_state.llm_app.chat(
#                 user_message=prompt,
#                 system_prompt=system_prompt if system_prompt else None,
#                 temperature=temperature,
#                 max_tokens=max_tokens
#             )
#             st.markdown(response)
#             st.session_state.messages.append(
#                 {
#                     "role": "assistant",
#                     "content": f"{response}"
#                 }
#             )
