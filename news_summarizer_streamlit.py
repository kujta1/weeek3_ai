import streamlit as st
from news_summarizer import NewsArticleSummarizer

with st.sidebar:
    st.title("GenAI Bootcamp")
    st.header("Week 3 Project")
    st.subheader("News Article Summarization App")
    st.markdown(
        """
        This is a simple news article summarization application using a Large Language Model (LLM).
        You can enter the URL of a news article and receive a summary from the LLM.
        """
    )

    def on_model_change():
        st.session_state.messages = []

    model = st.selectbox(
        "Select Model",
        options=[
            "gpt-5",
            "gpt-5-mini",
            "gpt-5-nano",
            "gpt-4o-mini",
            "llama3.2"
        ],
        index=4,
        on_change=on_model_change,
    )
    if model.startswith("gpt"):
        st.session_state.llm_app = NewsArticleSummarizer(
            model_type='openai', model_name=model)
    else:
        st.session_state.llm_app = NewsArticleSummarizer(
            model_type='ollama', model_name=model)
    if model not in ["gpt-5", "gpt-5-mini", "gpt-5-nano", "gpt-4o-mini"]:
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
st.markdown("## Summarize the article")
st.markdown("\n\n")
with st.form("summarize_form"):
    url = st.text_input("Enter the URL of the news article to summarize:")
    summary_type = st.selectbox(
        "Select Summary Type",
        options=["concise", "detailed"],
        index=0,
        help="Choose between a concise or detailed summary."
    )
    submitted = st.form_submit_button("Summarize Article")
    if submitted:
        if not url:
            st.error("Please enter a valid URL.")
        else:
            with st.spinner("Summarizing the article, please wait, it is not an easy process..."):
                result = st.session_state.llm_app.summarize(
                    url=url,
                    summary_type=summary_type
                )
            if "error" in result:
                st.error(result["error"])
            else:
                st.markdown(f"### {result['title']}")
                st.markdown(
                    f"**Authors:** {', '.join(result['authors']) if result['authors'] else 'N/A'}")
                st.markdown(
                    f"**Publish Date:** {result['publish_date'] if result['publish_date'] else 'N/A'}")
                st.markdown(f"**URL:** {result['url']}")

                st.markdown("## Original content:")
                st.markdown(result['summary']
                            ["input_documents"][0].page_content)
                st.markdown("## Summary Details:")
                st.markdown(result['summary'].keys())
                st.markdown("#### Summary:")
                st.markdown(result['summary']
                            ["input_documents"][1].page_content)
                st.markdown(
                    f"**Model Info:** Type - {result['model_info']['type']}, Name - {result['model_info']['name']}")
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
