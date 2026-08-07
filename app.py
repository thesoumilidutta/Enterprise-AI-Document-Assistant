
import streamlit as st

from utils.pdf_loader import extract_text_from_pdf
from utils.text_splitter import split_text
from utils.embeddings import EmbeddingModel
from utils.vector_store import VectorStore
from utils.llm import generate_answer


# -----------------------------------------
# PAGE CONFIGURATION
# -----------------------------------------

st.set_page_config(
    page_title="Enterprise AI Document Assistant",
    page_icon="📄",
    layout="wide"
)


# -----------------------------------------
# TITLE
# -----------------------------------------

st.title("📄 Enterprise AI Document Assistant")

st.write(
    "Upload a PDF, process it, and ask questions "
    "using AI-powered document search."
)


# -----------------------------------------
# LOAD MODELS
# -----------------------------------------

@st.cache_resource
def load_embedding_model():
    return EmbeddingModel()


@st.cache_resource
def load_vector_store():
    return VectorStore()


embedding_model = load_embedding_model()
vector_store = load_vector_store()


# -----------------------------------------
# INITIALIZE CHAT HISTORY
# -----------------------------------------

if "chat_history" not in st.session_state:

    st.session_state["chat_history"] = []


# -----------------------------------------
# FILE UPLOAD
# -----------------------------------------

uploaded_file = st.file_uploader(
    "📤 Upload PDF",
    type=["pdf"]
)


# -----------------------------------------
# PROCESS PDF
# -----------------------------------------

if uploaded_file:

    st.success(
        f"📄 {uploaded_file.name} uploaded successfully!"
    )

    if st.button(
        "⚙️ Process Document",
        key="process_document"
    ):

        with st.spinner(
            "Reading and processing your document..."
        ):

            # -----------------------------------------
            # 1. Extract text
            # -----------------------------------------

            text = extract_text_from_pdf(
                uploaded_file
            )

            if not text.strip():

                st.error(
                    "No readable text was found in this PDF."
                )

                st.stop()


            # -----------------------------------------
            # 2. Split text
            # -----------------------------------------

            chunks = split_text(text)


            # -----------------------------------------
            # 3. Generate embeddings
            # -----------------------------------------

            embeddings = (
                embedding_model
                .generate_embeddings(chunks)
            )


            # -----------------------------------------
            # 4. Store in ChromaDB
            # -----------------------------------------

            vector_store.add_documents(
                chunks,
                embeddings,
                uploaded_file.name
            )


        # -----------------------------------------
        # Store document information
        # -----------------------------------------

        st.session_state["document_text"] = text

        st.session_state["document_name"] = (
            uploaded_file.name
        )


        # -----------------------------------------
        # Reset chat for new document
        # -----------------------------------------

        st.session_state["chat_history"] = []


        # -----------------------------------------
        # Success messages
        # -----------------------------------------

        st.success(
            "✅ Document processed successfully!"
        )

        st.info(
            f"Created {len(chunks)} text chunks "
            "and stored them in the vector database."
        )


# -----------------------------------------
# DOCUMENT PREVIEW
# -----------------------------------------

if "document_text" in st.session_state:

    st.subheader("📖 Document Preview")

    st.text_area(
        "Extracted Text",
        st.session_state["document_text"][:5000],
        height=300,
        key="document_preview"
    )


# -----------------------------------------
# QUESTION ANSWERING
# -----------------------------------------

st.divider()

st.subheader(
    "💬 Ask Questions About Your Document"
)


if "document_text" not in st.session_state:

    st.info(
        "Please upload and process a PDF before asking questions."
    )

else:

    # -----------------------------------------
    # CHAT HISTORY DISPLAY
    # -----------------------------------------

    for message in st.session_state["chat_history"]:

        with st.chat_message(
            message["role"]
        ):

            st.write(
                message["content"]
            )


    # -----------------------------------------
    # CLEAR CHAT BUTTON
    # -----------------------------------------

    if st.session_state["chat_history"]:

        if st.button(
            "🗑️ Clear Chat",
            key="clear_chat"
        ):

            st.session_state["chat_history"] = []

            st.rerun()


    # -----------------------------------------
    # QUESTION INPUT
    # -----------------------------------------

    question = st.chat_input(
        "Ask something about your document..."
    )


    # -----------------------------------------
    # ASK AI
    # -----------------------------------------

    if question:

        # -----------------------------------------
        # Display user question immediately
        # -----------------------------------------

        with st.chat_message("user"):

            st.write(question)


        # -----------------------------------------
        # Store user question
        # -----------------------------------------

        st.session_state["chat_history"].append(
            {
                "role": "user",
                "content": question
            }
        )


        with st.chat_message("assistant"):

            with st.spinner(
                "Searching the document and generating an answer..."
            ):

                # -----------------------------------------
                # 1. Get current document name
                # -----------------------------------------

                document_name = st.session_state[
                    "document_name"
                ]


                # -----------------------------------------
                # 2. Convert question into embedding
                # -----------------------------------------

                query_embedding = (
                    embedding_model
                    .generate_embeddings(
                        [question]
                    )[0]
                )


                # -----------------------------------------
                # 3. Search ONLY current document
                # -----------------------------------------

                results = vector_store.search(
                    query_embedding,
                    document_name,
                    top_k=5
                )


                # -----------------------------------------
                # 4. Extract retrieved information
                # -----------------------------------------

                documents = results.get(
                    "documents",
                    [[]]
                )[0]

                metadatas = results.get(
                    "metadatas",
                    [[]]
                )[0]

                distances = results.get(
                    "distances",
                    [[]]
                )[0]


                # -----------------------------------------
                # 5. Check search results
                # -----------------------------------------

                if not documents:

                    answer = (
                        "I could not find relevant information "
                        "in the current document."
                    )

                    st.warning(answer)

                else:

                    # -----------------------------------------
                    # 6. Build document context
                    # -----------------------------------------

                    context = "\n\n".join(
                        documents
                    )


                    # -----------------------------------------
                    # 7. Build conversation history
                    # -----------------------------------------

                    conversation_context = ""

                    previous_messages = (
                        st.session_state[
                            "chat_history"
                        ][:-1]
                    )


                    if previous_messages:

                        conversation_context = (
                            "\n\nPrevious conversation:\n"
                        )

                        for message in previous_messages:

                            role = message["role"]

                            content = message["content"]

                            conversation_context += (
                                f"{role.upper()}: "
                                f"{content}\n"
                            )


                    # -----------------------------------------
                    # 8. Combine conversation + question
                    # -----------------------------------------

                    enhanced_question = (
                        conversation_context
                        + "\n\nCurrent question:\n"
                        + question
                    )


                    # -----------------------------------------
                    # 9. Generate AI answer
                    # -----------------------------------------

                    answer = generate_answer(
                        enhanced_question,
                        context
                    )


                    # -----------------------------------------
                    # 10. Display AI answer
                    # -----------------------------------------

                    st.write(
                        answer
                    )


                    # -----------------------------------------
                    # 11. Display sources
                    # -----------------------------------------

                    with st.expander(
                        "📚 Sources"
                    ):

                        for i, document in enumerate(
                            documents
                        ):

                            source_name = document_name

                            chunk_number = i


                            # Get metadata
                            if i < len(metadatas):

                                metadata = metadatas[i]

                                source_name = metadata.get(
                                    "source",
                                    document_name
                                )

                                chunk_number = metadata.get(
                                    "chunk",
                                    i
                                )


                            # Get vector distance
                            distance = None

                            if i < len(distances):

                                distance = distances[i]


                            # -----------------------------------------
                            # Source display
                            # -----------------------------------------

                            st.markdown(
                                f"**📄 {source_name} — "
                                f"Chunk {chunk_number + 1}**"
                            )


                            if distance is not None:

                                st.caption(
                                    f"Vector distance: "
                                    f"{distance:.4f}"
                                )


                            st.write(
                                document
                            )

                            if i < len(documents) - 1:

                                st.divider()


        # -----------------------------------------
        # Store AI answer
        # -----------------------------------------

        st.session_state["chat_history"].append(
            {
                "role": "assistant",
                "content": answer
            }
        )
