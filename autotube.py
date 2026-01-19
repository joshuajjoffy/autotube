import os
import requests
from google import genai  # UPDATED for new SDK
from gtts import gTTS
from moviepy import * # UPDATED for MoviePy 2.0
from pytrends.request import TrendReq

# --- CONFIGURATION ---
PEXELS_API_KEY = "oMtQNW6WRd0oU1Ld3fjHbiJZt7I4Tm6AG9IjYgtJ2bCyaPXhNYuqxvka"
GEMINI_API_KEY = "AIzaSyAy0aJkjL7mTDyBwsTMTpfG1qx5rnRpQW8"
# Save to the 'output' folder so we can access it from outside Docker
OUTPUT_VIDEO_NAME = "output/autotube_video.mp4"

# --- 1. TREND SCRAPER ---
def get_trending_topic():
    print("[1/5] Scouting trending topics...")
    try:
        pytrends = TrendReq(hl='en-US', tz=360)
        trending = pytrends.trending_searches(pn='united_states')
        topic = trending.head(1)[0].values[0]
        print(f"   -> Trend found: {topic}")
        return topic
    except Exception as e:
        print(f"   -> Trend API failed. Using fallback.")
        return "Artificial Intelligence in 2026"

# --- 2. SCRIPT GENERATOR (UPDATED FOR NEW GEMINI SDK) ---
def generate_script(topic):
    print(f"[2/5] Generating script for: {topic}...")
    try:
        # New Google GenAI Client Setup
        client = genai.Client(api_key=GEMINI_API_KEY)
        
        prompt = (f"Write a 3-sentence exciting factoid about {topic} "
                  "suitable for a YouTube Short. No visual descriptions.")
        
        response = client.models.generate_content(
            model='gemini-2.0-flash', 
            contents=prompt
        )
        script = response.text.replace("*", "").strip()
        print(f"   -> Script: {script}")
        return script
    except Exception as e:
        print(f"   -> LLM failed ({e}). Using dummy script.")
        return f"Did you know {topic} is trending? It is changing the world."

# --- 3. VOICE SYNTHESIS ---
def generate_audio(text, filename="voiceover.mp3"):
    print("[3/5] Synthesizing voiceover...")
    tts = gTTS(text=text, lang='en', slow=False)
    tts.save(filename)
    return filename

# --- 4. ASSET ACQUISITION ---
def download_images(query, count=5):
    print(f"[4/5] Downloading visuals for '{query}'...")
    headers = {'Authorization': PEXELS_API_KEY}
    url = f"https://api.pexels.com/v1/search?query={query}&per_page={count}"
    response = requests.get(url, headers=headers)
    image_files = []
    
    if response.status_code == 200:
        data = response.json()
        os.makedirs("assets", exist_ok=True)
        for i, photo in enumerate(data['photos']):
            img_url = photo['src']['medium']
            filename = f"assets/img_{i}.jpg"
            with open(filename, 'wb') as f:
                f.write(requests.get(img_url).content)
            image_files.append(filename)
    return image_files

# --- 5. VIDEO SYNTHESIS (UPDATED FOR MOVIEPY 2.0) ---
def create_video(audio_path, image_paths, output_file):
    print("[5/5] Rendering final video...")
    
    # Load audio
    audio_clip = AudioFileClip(audio_path)
    video_duration = audio_clip.duration
    
    if not image_paths:
        return

    # Calculate duration per image
    duration_per_image = video_duration / len(image_paths)
    
    clips = []
    for img in image_paths:
        # MoviePy 2.0 syntax changes:
        # - .resize() needs explicit width/height arguments
        # - .set_duration() becomes .with_duration() in some versions, 
        #   but .set_duration still works in 2.0.0.dev usually.
        #   We use the standard method below:
        clip = (ImageClip(img)
                .with_duration(duration_per_image)  # 'with_' is the new v2 prefix
                .resized(height=720)                # 'resized' instead of 'resize'
                .with_position("center"))           # 'with_position'
        clips.append(clip)
    
    final_video = concatenate_videoclips(clips, method="compose")
    final_video = final_video.with_audio(audio_clip) # 'with_audio'
    
    final_video.write_videofile(output_file, fps=24, codec="libx264", audio_codec="aac")
    print(f"SUCCESS! Video saved as: {output_file}")

# --- MAIN EXECUTION ---
if __name__ == "__main__":
    if os.path.exists("assets"):
        for f in os.listdir("assets"):
            os.remove(os.path.join("assets", f))
            
    topic = get_trending_topic()
    script = generate_script(topic)
    audio = generate_audio(script)
    images = download_images(topic, count=4)
    if images:
        create_video(audio, images, OUTPUT_VIDEO_NAME)