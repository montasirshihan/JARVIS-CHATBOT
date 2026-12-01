# import streamlit as st
# import speech_recognition as sr
# from OpenApi import airesponse  # Apnar Gemini function
# from streamlit_mic_recorder import mic_recorder
# from gtts import gTTS
# import os
# import io

# st.set_page_config(page_title="Jarvis AI Assistant", page_icon="🤖")

# st.title("🤖 JARVIS - Your Personal AI Assistant")

# # Initialize chat history
# if "messages" not in st.session_state:
#     st.session_state.messages = []

# # Display previous chat messages
# for message in st.session_state.messages:
#     with st.chat_message(message["role"]):
#         st.markdown(message["content"])

# user_prompt = None

# # 1. Voice Input (Mic button)
# st.write("🎙️ **Speak to Jarvis:**")
# audio_data = mic_recorder(
#     start_prompt="Start Recording 🎤",
#     stop_prompt="Stop Recording 🛑",
#     key="mic_recorder"
# )

# # Convert Audio to Text using SpeechRecognition
# if audio_data and "bytes" in audio_data:
#     audio_bytes = audio_data["bytes"]
#     recognizer = sr.Recognizer()
#     try:
#         audio_file = io.BytesIO(audio_bytes)
#         with sr.AudioFile(audio_file) as source:
#             audio = recognizer.record(source)
#             transcribed_text = recognizer.recognize_google(audio)
#             if transcribed_text:
#                 user_prompt = transcribed_text
#                 st.success(f"You said: {user_prompt}")
#     except Exception as e:
#         st.error("Could not understand audio. Please try again.")

# # 2. Text Input (Fallback if user wants to type)
# text_input = st.chat_input("Or type your command here...")
# if text_input:
#     user_prompt = text_input

# # Process Command & Generate Response
# if user_prompt:
#     # Save & show user message
#     st.session_state.messages.append({"role": "user", "content": user_prompt})
#     with st.chat_message("user"):
#         st.markdown(user_prompt)

#     # Generate response via Gemini AI
#     with st.chat_message("assistant"):
#         with st.spinner("Jarvis is thinking..."):
#             response = airesponse(user_prompt)
#             st.markdown(response)
            
#             # Voice Output (TTS)
#             try:
#                 tts = gTTS(text=response.replace("\n", " "), lang='en', slow=False)
#                 tts_file = "temp_jarvis_voice.mp3"
#                 tts.save(tts_file)
#                 st.audio(tts_file, format="audio/mp3", autoplay=True)
#             except Exception as e:
#                 print(f"TTS Error: {e}")

#         st.session_state.messages.append({"role": "assistant", "content": response})