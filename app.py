import pathlib
from typing import Optional

import streamlit as st
from streamlit.components.v1 import html as st_html


def read_text_file(file_path: pathlib.Path) -> Optional[str]:
    try:
        return file_path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return None
    except UnicodeDecodeError:
        return file_path.read_text(encoding="latin-1", errors="ignore")


def render_html_content(content: str) -> None:
    st_html(content, height=800, scrolling=True)


def main() -> None:
    st.set_page_config(page_title="HTML Viewer", layout="wide")

    st.title("Streamlit HTML Viewer")
    st.caption(
        "Preview a local HTML file or upload one to view it directly in the app."
    )

    with st.sidebar:
        st.header("Options")
        mode = st.radio(
            "Choose mode",
            options=["View local HTML", "Upload HTML"],
            index=0,
        )
        show_source = st.toggle("Show raw HTML source", value=False)

    if mode == "View local HTML":
        default_path = pathlib.Path(__file__).parent / "jastine and alonica.html"
        path_str = st.text_input(
            "Path to local HTML file",
            value=str(default_path),
            help="Update if your file is in a different location.",
        )
        file_path = pathlib.Path(path_str)

        if not file_path.suffix.lower() in {".html", ".htm"}:
            st.warning("Please provide a file with .html or .htm extension.")
            return

        html_text = read_text_file(file_path)
        if html_text is None:
            st.error(f"File not found: {file_path}")
            return

        st.subheader(f"Preview: {file_path.name}")
        render_html_content(html_text)

        if show_source:
            st.divider()
            st.subheader("Raw HTML source")
            st.code(html_text, language="html")

    else:
        uploaded = st.file_uploader(
            "Upload an HTML file",
            type=["html", "htm"],
            accept_multiple_files=False,
        )
        if uploaded is not None:
            try:
                html_text = uploaded.read().decode("utf-8")
            except UnicodeDecodeError:
                html_text = uploaded.getvalue().decode("latin-1", errors="ignore")

            st.subheader(f"Preview: {uploaded.name}")
            render_html_content(html_text)

            if show_source:
                st.divider()
                st.subheader("Raw HTML source")
                st.code(html_text, language="html")
        else:
            st.info("Upload an .html file to preview it here.")


if __name__ == "__main__":
    main()


