import json
import os
import sys
import asyncio

# Color codes
CYAN = '\033[96m'
GREEN = '\033[92m'
YELLOW = '\033[93m'
RED = '\033[91m'
RESET = '\033[0m'

# Check for edge-tts
try:
    import edge_tts
except ImportError:
    print(f"{RED}Error: 'edge-tts' library is required for high-quality audio.{RESET}")
    print(f"{YELLOW}Please install it by running: pip install edge-tts{RESET}")
    sys.exit(1)

# Voice Selection
# 'en-US-ChristopherNeural' is a deep, professional male voice suitable for "The Architect"
TARGET_VOICE = "en-US-ChristopherNeural"

def load_sequence(file_path):
    if not os.path.exists(file_path):
        print(f"{RED}Error: JSON file not found at {file_path}{RESET}")
        sys.exit(1)
    with open(file_path, 'r') as f:
        return json.load(f)

async def generate_clip(text, filepath, voice):
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(filepath)

def main():
    print(f"\n{CYAN}=== GALACTIC COMMAND: NEURAL VOICE GENERATOR ==={RESET}")
    json_path = r"C:\Users\delva\.gemini\antigravity\brain\ce580ca4-cc37-4963-ba82-c49251293810\video_scene_sequence.json"
    
    data = load_sequence(json_path)
    sequence = data.get('sequence', [])
    output_dir = os.path.dirname(json_path)
    
    print(f"Target Voice: {GREEN}{TARGET_VOICE}{RESET}")
    print(f"Generating {len(sequence)} high-quality audio clips...\n")
    
    for i, scene in enumerate(sequence):
        scene_id = scene.get('id', f'scene_{i+1}')
        layers = scene.get('audio_layers', {})
        text = layers.get('voiceover', '')
        
        if not text:
            print(f"Scene {i+1} [{scene_id}]: {YELLOW}Skipping (No voiceover text found){RESET}")
            continue
            
        print(f"Scene {i+1} [{scene_id}]: {GREEN}Synthesizing...{RESET}")
        # print(f"   \"{text[:50]}...\"")
        
        filename = f"{scene_id}_VO_Neural.mp3"
        filepath = os.path.join(output_dir, filename)
        
        try:
            asyncio.run(generate_clip(text, filepath, TARGET_VOICE))
            print(f"   Saved: {filename}")
        except Exception as e:
             # asyncio logic needed inside loop if we want to run one by one synchronously for simplicity in this script
             # Re-wrapping for simplicity
             print(f"   {RED}Failed: {e}{RESET}")

    print(f"\n{CYAN}=== PROCESS COMPLETE ==={RESET}")
    print(f"Audio files saved to: {output_dir}")

if __name__ == "__main__":
    main()
