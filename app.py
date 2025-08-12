import streamlit as st
import time
from PIL import Image
import io
from utils import generate_prompt, generate_image

# Page config
st.set_page_config(
    page_title="AI Image Evolution",
    page_icon="🔄",
    layout="wide"
)

st.title("🔄 AI Image Evolution")
st.markdown("Watch how your image transforms through AI model iterations!")

# Sidebar for controls
with st.sidebar:
    st.header("Settings")
    
    # File uploader
    uploaded_file = st.file_uploader(
        "Choose your starting image",
        type=['png', 'jpg', 'jpeg'],
        help="Upload an image to begin the evolution process"
    )
    
    # Prompt engineering style
    prompt_style = st.selectbox(
        "Description Style",
        [
            "Detailed description",
            "Artistic style focus", 
            "Mood and atmosphere",
            "Technical composition",
            "Creative interpretation",
            "Color and lighting focus"
        ],
        help="How should the AI describe your image?"
    )
    
    # Number of steps
    num_steps = st.slider(
        "Evolution Steps",
        min_value=3,
        max_value=10,
        value=5,
        help="More steps = more dramatic transformation"
    )
    
    # Start button
    start_evolution = st.button(
        "🚀 Start Evolution",
        type="primary",
        disabled=uploaded_file is None
    )

# Main content area
if uploaded_file is not None:
    # Show original image
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("Original Image")
        original_image = Image.open(uploaded_file)
        st.image(original_image, use_container_width=True)
        
        # Image info
        st.caption(f"Size: {original_image.size[0]}x{original_image.size[1]}")
        st.caption(f"Format: {original_image.format}")
    
    with col2:
        if start_evolution:
            st.subheader("Evolution Progress")
            
            # Progress tracking
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            # Container for evolving images
            evolution_container = st.container()
            current_image = original_image
            current_prompt = ""
            # Simulate the evolution process
            for step in range(num_steps):
                # Update progress
                progress = (step + 1) / num_steps
                progress_bar.progress(progress)
                status_text.text(f"Processing step {step + 1} of {num_steps}...")
                
                # model calls
                
                # current_prompt = generate_prompt(current_image, prompt_style)
                # current_image = generate_image(current_prompt)
                
                # Show current step results
                with evolution_container:
                    step_col1, step_col2 = st.columns(2)
                    
                    with step_col1:
                        st.write(f"**Step {step + 1} Description:**")
                        # Placeholder for generated prompt
                        current_prompt = generate_prompt(current_image, prompt_style)
                        st.text_area(
                            f"Generated prompt {step + 1}:",
                            current_prompt,
                            height=200,
                            key=f"prompt_{step}"
                        )

                    with step_col2:
                        st.write(f"**Step {step + 1} Image:**")
                        # Placeholder for generated image
                        current_image = generate_image(current_prompt)
                        st.image(current_image, caption=f"Generated image {step + 1}")
                    
                    st.divider()
            
            # Final results
            status_text.text("Evolution complete! 🎉")
            progress_bar.progress(1.0)
            
        else:
            st.info("👆 Configure your settings and click 'Start Evolution' to begin!")

else:
    # Landing state
    st.info("👈 Upload an image in the sidebar to get started!")
    
    # Show example or instructions
    st.subheader("How it works:")
    st.markdown("""
    1. **Upload** your starting image
    2. **Choose** a description style that will guide the AI's interpretation
    3. **Set** the number of evolution steps
    4. **Watch** as your image transforms through each iteration:
       - Image → Text description → New image → Text description → ...
    5. **Compare** the original with the final result!
    
    Each step introduces small changes based on how the AI models interpret and recreate the image.
    """)

# Footer
st.markdown("---")
st.markdown("*Built with Streamlit • Powered by Hugging Face models*")

# Optional: Add download functionality in expander
if uploaded_file is not None and start_evolution:
    with st.expander("📥 Download Results"):
        st.markdown("Download options will appear here after evolution completes:")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.button("Download Final Image", disabled=True)
        with col2:
            st.button("Download All Steps", disabled=True)  
        with col3:
            st.button("Download Prompts", disabled=True)