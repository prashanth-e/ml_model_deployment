import os
import openai
from gtts import gTTS
from moviepy.editor import VideoFileClip, AudioFileClip

# === CONFIG ===
TOPIC = "Top 5 surprising facts about artificial intelligence"
IMAGE_PATH = "input.jpg"             # Avatar image
OUTPUT_DIR = "output"
AUDIO_PATH = f"{OUTPUT_DIR}/audio.wav"
SCRIPT_PATH = f"{OUTPUT_DIR}/script.txt"
FINAL_VIDEO = f"{OUTPUT_DIR}/final_video.mp4"
SADTALKER_DIR = "SadTalker"

# Set your OpenAI API key here or use .env
openai.api_key = os.getenv("OPENAI_API_KEY") or "sk-..."

os.makedirs(OUTPUT_DIR, exist_ok=True)


# === STEP 1: Generate YouTube Script ===
def generate_script(prompt):
    print("📜 Generating script from GPT...")
    full_prompt = f"""
You are a YouTube script writer. Write a short and engaging script (around 100-150 words) for the topic: {prompt}
Make it sound natural and conversational.
"""
    response = openai.ChatCompletion.create(
        model="gpt-4",  # or "gpt-3.5-turbo"
        messages=[{"role": "user", "content": full_prompt}],
        temperature=0.8
    )
    script = response['choices'][0]['message']['content']
    with open(SCRIPT_PATH, "w") as f:
        f.write(script)
    print(f"✅ Script saved to {SCRIPT_PATH}")
    return script


# === STEP 2: Convert Script to Audio ===
def text_to_speech(text, out_path):
    print("🔊 Converting script to audio (TTS)...")
    tts = gTTS(text)
    tts.save(out_path)
    print(f"✅ Audio saved to {out_path}")


# === STEP 3: Animate with SadTalker ===
def run_sadtalker(image_path, audio_path, output_dir):
    print("🎞️ Running SadTalker to create talking video...")

    command = f"""
cd {SADTALKER_DIR} && python inference.py \
--driven_audio ../{audio_path} \
--source_image ../{image_path} \
--result_dir ../{output_dir} \
--still \
--preprocess full
"""
    os.system(command)
    print("✅ SadTalker video generated.")


# === STEP 4: Merge Audio with Video (optional) ===
def merge_audio_video(video_dir, audio_path, out_path):
    print("🎬 Merging video and audio...")
    for file in os.listdir(video_dir):
        if file.endswith(".mp4"):
            video_path = os.path.join(video_dir, file)
            break
    else:
        raise Exception("❌ No video found in SadTalker output.")

    video_clip = VideoFileClip(video_path)
    audio_clip = AudioFileClip(audio_path)
    final_clip = video_clip.set_audio(audio_clip)
    final_clip.write_videofile(out_path, codec="libx264", audio_codec="aac")
    print(f"✅ Final video saved: {out_path}")


# === MAIN PIPELINE ===
if __name__ == "__main__":
    script = generate_script(TOPIC)
    text_to_speech(script, AUDIO_PATH)
    run_sadtalker(IMAGE_PATH, AUDIO_PATH, OUTPUT_DIR)
    merge_audio_video(OUTPUT_DIR, AUDIO_PATH, FINAL_VIDEO)
