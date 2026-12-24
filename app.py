import streamlit as st
from pathlib import Path
import os
from src.database.operations import (
    get_session,
    get_all_images,
    create_tables,
    get_images_by_group,
    update_image_status,
    configure_directories,
)
from src.image_processing.pipeline import process_images_part1, process_images_part2
from src.image_processing.clustering import cluster_images
from src.utils.file_manager import finalize_decisions, scan_directory

st.set_page_config(layout="wide")

def gallery_view():
    st.header("Image Gallery")

    session = get_session()
    images = get_all_images(session)
    session.close()

    if not images:
        st.write("No images found in the database.")
        return

    # Sidebar filters
    st.sidebar.title("Filters")
    quality_threshold = st.sidebar.slider("Minimum Quality Score", 0.0, 1000.0, 500.0, 10.0)
    filtered_images = [img for img in images if (img.quality_score or 0) >= quality_threshold]

    # Display images in a grid
    cols = st.columns(4)
    for i, image in enumerate(filtered_images):
        with cols[i % 4]:
            if st.button(f"View Group {image.group_id}", key=f"group_{image.id}"):
                st.session_state.view = 'group'
                st.session_state.group_id = image.group_id
            st.image(image.file_path, use_column_width=True, caption=f"{image.file_name}\nQuality: {image.quality_score:.2f} | Group: {image.group_id}")

def group_view(group_id):
    st.header(f"Group {group_id}")

    if st.button("<- Back to Gallery"):
        st.session_state.view = 'gallery'
        st.rerun()

    session = get_session()
    images_in_group = get_images_by_group(session, group_id)
    session.close()

    # Find the best image in the group
    best_image = max(images_in_group, key=lambda img: img.quality_score or 0)

    cols = st.columns(len(images_in_group))
    for i, image in enumerate(images_in_group):
        with cols[i]:
            is_best = " (Best)" if image.id == best_image.id else ""
            st.image(image.file_path, use_column_width=True, caption=f"{image.file_name}{is_best}\nQuality: {image.quality_score:.2f}")
            
            col1, col2 = st.columns(2)
            with col1:
                if st.button("Keep", key=f"keep_{image.id}"):
                    update_image_status(get_session(), image.id, 'keep')
                    st.success(f"Image {image.file_name} marked as 'keep'")
            with col2:
                if st.button("Delete", key=f"delete_{image.id}"):
                    update_image_status(get_session(), image.id, 'delete')
                    st.error(f"Image {image.file_name} marked as 'delete'")

def create_directory_tree(path):
    """Create a tree structure for streamlit_tree_select."""
    tree = []
    path = Path(path)
    
    for item in path.iterdir():
        if item.is_dir():
            node = {
                "label": item.name,
                "value": str(item),
                "children": create_directory_tree(item)
            }
            tree.append(node)
    return tree

def main():
    st.set_page_config(layout="wide", page_title="Photo Processing Pipeline")
    st.title("Photo Processing Pipeline")

    # Initialize session state
    if 'view' not in st.session_state:
        st.session_state.view = 'configure'
    if 'group_id' not in st.session_state:
        st.session_state.group_id = None
    if 'source_dir' not in st.session_state:
        st.session_state.source_dir = None
    if 'output_dir' not in st.session_state:
        st.session_state.output_dir = None

    # Create database tables if they don't exist
    create_tables()

    # Sidebar Navigation
    st.sidebar.title("Navigation")
    view_options = {
        'configure': 'Configure Directories',
        'gallery': 'Image Gallery',
        'processing': 'Process Images'
    }
    selected_view = st.sidebar.radio("View", list(view_options.values()))
    st.session_state.view = list(view_options.keys())[list(view_options.values()).index(selected_view)]

    # Configuration View
    if st.session_state.view == 'configure':
        st.header("Directory Configuration")
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Source Directory (OneDrive)")
            source_dir = st.text_input("Enter OneDrive source path:", 
                                     value=st.session_state.source_dir or "")
            
            if source_dir and Path(source_dir).exists():
                tree_data = create_directory_tree(source_dir)
                selected_path = st.text_input("Select directory:", value=tree_data[0]["value"] if tree_data else "")
                if selected_path:
                    st.session_state.current_directory = selected_path
        
        with col2:
            st.subheader("Output Directory")
            output_dir = st.text_input("Enter output path:", 
                                     value=st.session_state.output_dir or "")
            
            if st.button("Save Configuration"):
                if source_dir and output_dir:
                    try:
                        session = get_session()
                        configure_directories(session, source_dir, output_dir)
                        session.close()
                        st.session_state.source_dir = source_dir
                        st.session_state.output_dir = output_dir
                        st.success("Configuration saved successfully!")
                    except Exception as e:
                        st.error(f"Error saving configuration: {str(e)}")
                else:
                    st.error("Please provide both source and output directories.")

    # Gallery View with Processing Options
    elif st.session_state.view == 'gallery':
        if not st.session_state.source_dir:
            st.warning("Please configure directories first.")
            return
        
        if st.session_state.group_id:
            group_view(st.session_state.group_id)
        else:
            gallery_view()

    # Processing View
    elif st.session_state.view == 'processing':
        st.header("Image Processing")
        
        if not st.session_state.source_dir:
            st.warning("Please configure directories first.")
            return
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("Scan for New Images"):
                with st.spinner("Scanning directory..."):
                    scan_directory(st.session_state.source_dir)
                    st.success("Directory scan complete!")
                    st.rerun()
        
        with col2:
            if st.button("Process Images"):
                with st.spinner("Processing images (Part 1)..."):
                    process_images_part1()
                    st.success("Quality assessment complete!")
                with st.spinner("Processing images (Part 2)..."):
                    process_images_part2()
                    st.success("Similarity analysis complete!")
                with st.spinner("Clustering images..."):
                    cluster_images()
                    st.success("Image clustering complete!")
                st.rerun()
        
        if st.button("Finalize Decisions"):
            with st.spinner("Moving files to final locations..."):
                finalize_decisions(st.session_state.output_dir)
                st.success("Files moved successfully!")
            st.rerun()

if __name__ == "__main__":
    main()
