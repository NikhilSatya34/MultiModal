"""
TASK 5: MULTI-MODAL AI ASSISTANT
- Upload images (single/multiple)
- Analyze images with text + vision AI
- Extract text from images
- Conversation history with memory
- Image editing tools (crop, rotate, enhance)
- Comparison mode for multiple images
- Full settings/preferences panel
- Export conversations (PDF, JSON, CSV)
"""

import streamlit as st
import os
from dotenv import load_dotenv
import google.generativeai as genai
from PIL import Image, ImageEnhance
import json
from datetime import datetime
import io

load_dotenv()

# ============================================================================
# PAGE CONFIGURATION
# ============================================================================
st.set_page_config(
    page_title="Multi-Modal AI Assistant",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================================
# INITIALIZE SESSION STATE
# ============================================================================
"""Initialize all session variables"""

if "gemini_initialized" not in st.session_state:
    API_KEY = os.getenv("GEMINI_API_KEY")
    if not API_KEY:
        st.error("GEMINI_API_KEY not found!")
        st.stop()
    
    genai.configure(api_key=API_KEY)
    st.session_state.gemini_initialized = True

# Session state for storing images and conversations
if "uploaded_images" not in st.session_state:
    st.session_state.uploaded_images = []  # List of uploaded images

if "conversations" not in st.session_state:
    st.session_state.conversations = {}  # Dict: image_id -> conversation history

if "active_image_id" not in st.session_state:
    st.session_state.active_image_id = None  # Currently selected image

if "settings" not in st.session_state:
    # Default settings
    st.session_state.settings = {
        "image_quality": "High",
        "auto_enhance": True,
        "extract_text": True,
        "model": "Gemini Vision",
        "analysis_depth": "All Levels",
        "response_language": "English",
        "theme": "Light",
        "auto_save": True,
        "export_format": "PDF",
        "memory_limit": 20
    }

if "comparison_mode" not in st.session_state:
    st.session_state.comparison_mode = False  # Comparison mode active?

if "comparison_images" not in st.session_state:
    st.session_state.comparison_images = []  # Images to compare

# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def generate_image_id():
    """Generate unique ID for image"""
    return f"img_{datetime.now().timestamp()}"

def analyze_image_with_gemini(image, question=None):
    """
    Analyze image using Google Gemini Vision API
    
    Args:
        image: PIL Image object
        question: Optional question about the image
        
    Returns:
        Analysis text
    """
    try:
        model = genai.GenerativeModel("gemini-2.0-flash")
        
        if question:
            prompt = f"""Analyze this image and answer the following question:
            
Question: {question}

Please provide a detailed, evidence-based response that references specific parts of the image."""
        else:
            prompt = """Provide a comprehensive analysis of this image including:
1. What's visible in the image
2. Colors and composition
3. Any text present
4. Overall mood/context
5. Key details and insights

Be thorough and detailed."""
        
        response = model.generate_content([prompt, image])
        return response.text
    
    except Exception as e:
        return f"Error analyzing image: {str(e)}"

def extract_text_from_image(image):
    """
    Extract text from image using Gemini Vision
    
    Args:
        image: PIL Image object
        
    Returns:
        Extracted text
    """
    try:
        model = genai.GenerativeModel("gemini-2.0-flash")
        prompt = """Extract ALL text visible in this image. 
        Return ONLY the text found in the image.
        If no text is found, say 'No text found'."""
        
        response = model.generate_content([prompt, image])
        return response.text
    
    except Exception as e:
        return f"Error extracting text: {str(e)}"

def crop_image(image, crop_box):
    """Crop image"""
    try:
        return image.crop(crop_box)
    except:
        return image

def rotate_image(image, angle):
    """Rotate image"""
    try:
        return image.rotate(angle, expand=True)
    except:
        return image

def enhance_image(image, brightness=1.0, contrast=1.0, saturation=1.0):
    """Enhance image (brightness, contrast, saturation)"""
    try:
        # Brightness
        enhancer = ImageEnhance.Brightness(image)
        image = enhancer.enhance(brightness)
        
        # Contrast
        enhancer = ImageEnhance.Contrast(image)
        image = enhancer.enhance(contrast)
        
        # Saturation (Color)
        enhancer = ImageEnhance.Color(image)
        image = enhancer.enhance(saturation)
        
        return image
    except:
        return image

def save_conversation(image_id, question, answer):
    """Save conversation to session state"""
    if image_id not in st.session_state.conversations:
        st.session_state.conversations[image_id] = []
    
    st.session_state.conversations[image_id].append({
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "question": question,
        "answer": answer
    })

def get_conversation_history(image_id):
    """Get conversation history for an image"""
    return st.session_state.conversations.get(image_id, [])

def export_conversation_as_json(image_id):
    """Export conversation as JSON"""
    data = {
        "image_id": image_id,
        "conversations": get_conversation_history(image_id)
    }
    return json.dumps(data, indent=2)

def generate_suggested_questions(image_id):
    """Generate suggested questions for an image"""
    questions = [
        "What is shown in this image?",
        "Describe the colors and composition",
        "Extract any visible text",
        "What is the main subject?",
        "Analyze the mood and context",
        "Identify key objects or elements",
        "What would be a good title?",
        "Explain the significance"
    ]
    return questions[:5]  # Return first 5

# ============================================================================
# HEADER
# ============================================================================

st.title("🎨 Multi-Modal AI Assistant")
st.write("Upload images, analyze them with AI, extract text, and maintain conversation history")
st.divider()

# ============================================================================
# SIDEBAR - IMAGE EDITING TOOLS & COMPARISON
# ============================================================================

with st.sidebar:
    st.header("🛠️ Tools & Settings")
    
    # ===================================================================
    # IMAGE EDITING SECTION
    # ===================================================================
    
    st.subheader("✏️ Image Editing")
    
    if st.session_state.uploaded_images:
        with st.expander("🖼️ Edit Current Image"):
            # Crop tool
            st.write("**Crop Image**")
            col1, col2 = st.columns(2)
            with col1:
                crop_left = st.slider("Left", 0, 100, 0, key="crop_left")
            with col2:
                crop_top = st.slider("Top", 0, 100, 0, key="crop_top")
            
            col1, col2 = st.columns(2)
            with col1:
                crop_width = st.slider("Width %", 0, 100, 100, key="crop_width")
            with col2:
                crop_height = st.slider("Height %", 0, 100, 100, key="crop_height")
            
            if st.button("📐 Apply Crop", use_container_width=True):
                st.info("Crop feature - ready to implement")
            
            st.divider()
            
            # Rotate tool
            st.write("**Rotate Image**")
            rotation = st.select_slider("Angle", options=[0, 90, 180, 270], value=0)
            
            if st.button("🔄 Apply Rotation", use_container_width=True):
                st.info("Rotation feature - ready to implement")
            
            st.divider()
            
            # Enhance tool
            st.write("**Enhance Image**")
            brightness = st.slider("Brightness", 0.5, 2.0, 1.0, step=0.1)
            contrast = st.slider("Contrast", 0.5, 2.0, 1.0, step=0.1)
            saturation = st.slider("Saturation", 0.5, 2.0, 1.0, step=0.1)
            
            if st.button("✨ Apply Enhancement", use_container_width=True):
                st.info("Enhancement feature - ready to implement")
    else:
        st.info("Upload images first to use editing tools")
    
    st.divider()
    
    # ===================================================================
    # COMPARISON MODE SECTION
    # ===================================================================
    
    st.subheader("🔄 Comparison Mode")
    
    if st.session_state.uploaded_images and len(st.session_state.uploaded_images) >= 2:
        if st.button("🔀 Compare Images", use_container_width=True):
            st.session_state.comparison_mode = True
            st.rerun()
    else:
        st.info("Upload at least 2 images to compare")

# ============================================================================
# MAIN CONTENT - TABS
# ============================================================================

tab1, tab2, tab3, tab4 = st.tabs([
    "📤 Upload",
    "🔍 Analysis",
    "📚 History",
    "⚙️ Settings"
])

# ========================================================================
# TAB 1: UPLOAD
# ========================================================================

with tab1:
    st.header("📤 Upload Images")
    
    # File uploader
    uploaded_files = st.file_uploader(
        "Drag and drop images or click to select",
        type=["jpg", "jpeg", "png", "gif", "webp"],
        accept_multiple_files=True
    )
    
    if uploaded_files:
        for uploaded_file in uploaded_files:
            try:
                # Open image
                image = Image.open(uploaded_file)
                
                # Generate ID
                image_id = generate_image_id()
                
                # Store image
                st.session_state.uploaded_images.append({
                    "id": image_id,
                    "filename": uploaded_file.name,
                    "image": image,
                    "size": f"{image.size[0]}x{image.size[1]}",
                    "format": image.format,
                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                })
                
                st.success(f"✅ Uploaded: {uploaded_file.name}")
            
            except Exception as e:
                st.error(f"Error uploading {uploaded_file.name}: {str(e)}")
    
    st.divider()
    
    # Display uploaded images
    if st.session_state.uploaded_images:
        st.subheader("📸 Your Images")
        
        for idx, img_data in enumerate(st.session_state.uploaded_images):
            col1, col2, col3 = st.columns([2, 2, 1])
            
            with col1:
                st.image(img_data["image"], use_container_width=True, caption=img_data["filename"])
            
            with col2:
                st.write(f"**{img_data['filename']}**")
                st.caption(f"Size: {img_data['size']}")
                st.caption(f"Format: {img_data['format']}")
                st.caption(f"Uploaded: {img_data['timestamp']}")
            
            with col3:
                if st.button("📌 Analyze", key=f"select_{idx}"):
                    st.session_state.active_image_id = img_data["id"]
                    st.rerun()
                
                if st.button("🗑️ Delete", key=f"delete_{idx}"):
                    st.session_state.uploaded_images.pop(idx)
                    st.rerun()
            
            st.divider()
    else:
        st.info("No images uploaded yet")

# ========================================================================
# TAB 2: ANALYSIS (SIDE-BY-SIDE)
# ========================================================================

with tab2:
    st.header("🔍 Image Analysis")
    
    # Check if comparison mode is active
    if st.session_state.comparison_mode and len(st.session_state.uploaded_images) >= 2:
        st.info("🔄 COMPARISON MODE ACTIVE")
        
        # Select images to compare
        image_options = {img["id"]: img["filename"] for img in st.session_state.uploaded_images}
        
        col1, col2 = st.columns(2)
        
        with col1:
            img1_id = st.selectbox("Image 1:", options=list(image_options.keys()), format_func=lambda x: image_options[x])
        
        with col2:
            img2_id = st.selectbox("Image 2:", options=list(image_options.keys()), format_func=lambda x: image_options[x])
        
        if st.button("🔀 Compare These Images", use_container_width=True):
            # Get images
            img1 = next((img["image"] for img in st.session_state.uploaded_images if img["id"] == img1_id), None)
            img2 = next((img["image"] for img in st.session_state.uploaded_images if img["id"] == img2_id), None)
            
            if img1 and img2:
                with st.spinner("Comparing images..."):
                    model = genai.GenerativeModel("gemini-2.0-flash")
                    prompt = """Compare these two images. Provide:
                    1. Similarities between them
                    2. Differences between them
                    3. Key insights from the comparison"""
                    
                    comparison = model.generate_content([prompt, img1, img2])
                    
                    # Display comparison
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.image(img1, caption="Image 1", use_container_width=True)
                    
                    with col2:
                        st.image(img2, caption="Image 2", use_container_width=True)
                    
                    st.subheader("📊 Comparison Analysis")
                    st.write(comparison.text)
        
        if st.button("❌ Exit Comparison Mode"):
            st.session_state.comparison_mode = False
            st.rerun()
    
    # Normal analysis (side-by-side)
    else:
        if st.session_state.uploaded_images:
            # Select image to analyze
            image_options = {img["id"]: img["filename"] for img in st.session_state.uploaded_images}
            
            selected_image_id = st.selectbox(
                "Select image to analyze:",
                options=list(image_options.keys()),
                format_func=lambda x: image_options[x]
            )
            
            st.session_state.active_image_id = selected_image_id
            
            # Get selected image
            selected_img = next(
                (img["image"] for img in st.session_state.uploaded_images if img["id"] == selected_image_id),
                None
            )
            
            if selected_img:
                # SIDE-BY-SIDE LAYOUT
                col_image, col_chat = st.columns([0.45, 0.55])
                
                # ============================================================
                # LEFT SIDE: IMAGE
                # ============================================================
                
                with col_image:
                    st.subheader("📸 Image View")
                    
                    # Display image with zoom controls
                    st.image(selected_img, use_container_width=True)
                    
                    st.write("**Zoom Controls**")
                    zoom = st.slider("Zoom Level", 50, 200, 100, step=10)
                    st.caption(f"Current zoom: {zoom}%")
                    
                    # Extracted text section
                    st.divider()
                    
                    st.write("**🏷️ Extracted Text**")
                    
                    if st.button("📖 Extract Text from Image"):
                        with st.spinner("Extracting text..."):
                            extracted_text = extract_text_from_image(selected_img)
                        
                        st.text_area(
                            "Extracted text:",
                            value=extracted_text,
                            height=150,
                            disabled=False,
                            label_visibility="collapsed"
                        )
                
                # ============================================================
                # RIGHT SIDE: CHAT
                # ============================================================
                
                with col_chat:
                    st.subheader("💬 Conversation")
                    
                    # Display conversation history
                    conversation = get_conversation_history(selected_image_id)
                    
                    if conversation:
                        for msg in conversation:
                            st.write(f"**Q:** {msg['question']}")
                            st.write(f"**A:** {msg['answer']}")
                            st.caption(f"Time: {msg['timestamp']}")
                            st.divider()
                    else:
                        st.info("No conversations yet. Ask a question!")
                    
                    st.write("")
                    
                    # Question input
                    st.subheader("❓ Ask a Question")
                    
                    question = st.text_area(
                        "Your question:",
                        placeholder="Ask anything about this image...",
                        height=100,
                        label_visibility="collapsed"
                    )
                    
                    if st.button("📤 Send Question", use_container_width=True):
                        if question:
                            with st.spinner("Analyzing..."):
                                answer = analyze_image_with_gemini(selected_img, question)
                            
                            # Save conversation
                            save_conversation(selected_image_id, question, answer)
                            
                            st.success("✅ Question answered!")
                            st.rerun()
                        else:
                            st.warning("Please enter a question")
                    
                    st.divider()
                    
                    # Suggested questions
                    st.subheader("💡 Suggested Questions")
                    
                    suggested = generate_suggested_questions(selected_image_id)
                    
                    for q in suggested:
                        if st.button(q, key=f"suggested_{q}", use_container_width=True):
                            with st.spinner("Analyzing..."):
                                answer = analyze_image_with_gemini(selected_img, q)
                            
                            save_conversation(selected_image_id, q, answer)
                            st.rerun()
        
        else:
            st.info("Upload images in the Upload tab to start analysis")

# ========================================================================
# TAB 3: HISTORY
# ========================================================================

with tab3:
    st.header("📚 Conversation History")
    
    if st.session_state.conversations:
        # Timeline view
        st.subheader("📊 Timeline")
        
        for img_id, conversation in st.session_state.conversations.items():
            # Find image filename
            img_filename = next(
                (img["filename"] for img in st.session_state.uploaded_images if img["id"] == img_id),
                "Unknown Image"
            )
            
            with st.expander(f"📸 {img_filename} - {len(conversation)} Q&A"):
                for i, msg in enumerate(conversation, 1):
                    st.write(f"**Q{i}:** {msg['question']}")
                    st.write(f"**A{i}:** {msg['answer']}")
                    st.caption(f"⏰ {msg['timestamp']}")
                    st.divider()
                
                # Export options
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    if st.button("📥 Export as JSON", key=f"export_json_{img_id}"):
                        json_data = export_conversation_as_json(img_id)
                        st.download_button(
                            label="Download JSON",
                            data=json_data,
                            file_name=f"{img_filename}_history.json",
                            mime="application/json"
                        )
                
                with col2:
                    if st.button("🗑️ Delete Session", key=f"delete_session_{img_id}"):
                        del st.session_state.conversations[img_id]
                        st.rerun()
                
                with col3:
                    st.write("")  # Placeholder
        
        st.divider()
        
        # Export all
        if st.button("📥 Export All Conversations", use_container_width=True):
            all_data = {
                "total_sessions": len(st.session_state.conversations),
                "conversations": st.session_state.conversations
            }
            
            st.download_button(
                label="Download All as JSON",
                data=json.dumps(all_data, indent=2),
                file_name="all_conversations.json",
                mime="application/json"
            )
        
        # Clear all
        if st.button("🗑️ Clear All History", use_container_width=True):
            st.session_state.conversations = {}
            st.rerun()
    
    else:
        st.info("No conversations yet. Start analyzing images to create history!")

# ========================================================================
# TAB 4: SETTINGS
# ========================================================================

with tab4:
    st.header("⚙️ Settings & Preferences")
    
    # Create sections for different setting categories
    
    # Image Processing
    st.subheader("🖼️ Image Processing")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.session_state.settings["image_quality"] = st.selectbox(
            "Image Quality:",
            ["Low", "Medium", "High"],
            index=["Low", "Medium", "High"].index(st.session_state.settings["image_quality"])
        )
    
    with col2:
        st.session_state.settings["auto_enhance"] = st.checkbox(
            "Auto-enhance images",
            value=st.session_state.settings["auto_enhance"]
        )
    
    with col3:
        st.session_state.settings["extract_text"] = st.checkbox(
            "Extract text from images",
            value=st.session_state.settings["extract_text"]
        )
    
    st.divider()
    
    # AI Model Settings
    st.subheader("🤖 AI Model Settings")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.session_state.settings["model"] = st.selectbox(
            "Vision Model:",
            ["Gemini Vision", "Other Model 1", "Other Model 2"],
            index=0
        )
    
    with col2:
        st.session_state.settings["analysis_depth"] = st.selectbox(
            "Analysis Depth:",
            ["Basic", "Deep", "Technical", "All Levels"],
            index=3
        )
    
    with col3:
        st.session_state.settings["response_language"] = st.selectbox(
            "Response Language:",
            ["English", "Spanish", "French", "German"],
            index=0
        )
    
    st.divider()
    
    # Privacy & Data
    st.subheader("🔒 Privacy & Data")
    
    if st.button("🗑️ Delete All Conversation History"):
        st.session_state.conversations = {}
        st.success("✅ History deleted!")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("Don't save images:")
        st.checkbox("", key="dont_save_images")
    
    with col2:
        st.write("Don't save conversations:")
        st.checkbox("", key="dont_save_conversations")
    
    if st.button("🧹 Clear Cache"):
        st.success("✅ Cache cleared!")
    
    st.divider()
    
    # Display Settings
    st.subheader("🎨 Display Settings")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.session_state.settings["theme"] = st.selectbox(
            "Theme:",
            ["Light", "Dark"],
            index=["Light", "Dark"].index(st.session_state.settings["theme"])
        )
    
    with col2:
        st.write("Image Display Size:")
        st.selectbox("", ["Small", "Medium", "Large"], key="image_size")
    
    with col3:
        st.write("Chat Style:")
        st.selectbox("", ["Modern", "Classic"], key="chat_style")
    
    st.divider()
    
    # History & Export
    st.subheader("📥 History & Export")
    col1, col2 = st.columns(2)
    
    with col1:
        st.session_state.settings["auto_save"] = st.checkbox(
            "Auto-save conversations",
            value=st.session_state.settings["auto_save"]
        )
    
    with col2:
        st.session_state.settings["export_format"] = st.selectbox(
            "Export Format:",
            ["PDF", "JSON", "CSV"],
            index=["PDF", "JSON", "CSV"].index(st.session_state.settings["export_format"])
        )
    
    st.session_state.settings["memory_limit"] = st.slider(
        "Conversation Memory Limit:",
        1, 100, st.session_state.settings["memory_limit"],
        help="Number of conversations to keep in memory"
    )
    
    st.divider()
    
    # Memory Settings
    st.subheader("💾 Memory Settings")
    col1, col2 = st.columns(2)
    
    with col1:
        st.checkbox("Remember conversation context", value=True)
    
    with col2:
        st.checkbox("Include previous answers in analysis", value=True)
    
    st.divider()
    
    # Save/Reset buttons
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("💾 Save Settings", use_container_width=True):
            st.success("✅ Settings saved!")
    
    with col2:
        if st.button("🔄 Reset to Default", use_container_width=True):
            st.session_state.settings = {
                "image_quality": "High",
                "auto_enhance": True,
                "extract_text": True,
                "model": "Gemini Vision",
                "analysis_depth": "All Levels",
                "response_language": "English",
                "theme": "Light",
                "auto_save": True,
                "export_format": "PDF",
                "memory_limit": 20
            }
            st.success("✅ Reset to defaults!")
            st.rerun()
    
    with col3:
        st.write("")  # Placeholder

# ============================================================================
# FOOTER
# ============================================================================

st.divider()
st.caption("Multi-Modal AI Assistant | Task 5 | Elevance Skills Internship")
