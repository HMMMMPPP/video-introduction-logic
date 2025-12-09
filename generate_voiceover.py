import json
import os
import sys

# Color codes
CYAN = '\033[96m'
GREEN = '\033[92m'
YELLOW = '\033[93m'
RED = '\033[91m'
RESET = '\033[0m'

try:
    from gtts import gTTS
except ImportError:
    print(f"{RED}Error: 'gTTS' library is required to generate audio.{RESET}")
    print(f"{YELLOW}Please install it by running: pip install gTTS{RESET}")
    sys.exit(1)

def load_sequence(file_path):
    if not os.path.exists(file_path):
        print(f"{RED}Error: JSON file not found at {file_path}{RESET}")
        sys.exit(1)
    with open(file_path, 'r') as f:
        return json.load(f)

def generate_voiceovers(json_path):
    print(f"\n{CYAN}=== GALACTIC COMMAND: VOICEOVER GENERATOR ==={RESET}")
    data = load_sequence(json_path)
    sequence = data.get('sequence', [])
    
    output_dir = os.path.dirname(json_path)
    
    print(f"Target Project: {data.get('meta_data', {}).get('project_name', 'Unknown')}")
    print(f"Generating {len(sequence)} audio clips...\n")
    
    for i, scene in enumerate(sequence):
        scene_id = scene.get('id', f'scene_{i+1}')
        layers = scene.get('audio_layers', {})
        text = layers.get('voiceover', '')
        
        if not text:
            print(f"Scene {i+1} [{scene_id}]: {YELLOW}Skipping (No voiceover text found){RESET}")
            continue
            
        print(f"Scene {i+1} [{scene_id}]: {GREEN}Generating...{RESET}")
        print(f"   Text: \"{text}\"")
        
        # Generate Audio
        try:
            tts = gTTS(text=text, lang='en', tld='co.uk') # using .co.uk for a slightly more formal accent, though not strictly "Callum"
            filename = f"{scene_id}_VO.mp3"
            filepath = os.path.join(output_dir, filename)
            
            tts.save(filepath)
            print(f"   Saved: {filename}")
        except Exception as e:
            print(f"   {RED}Failed: {e}{RESET}")
            
    print(f"\n{CYAN}=== PROCESS COMPLETE ==={RESET}")
    print(f"Audio files saved to: {output_dir}")

if __name__ == "__main__":
    # JSON Path
    json_file = r"C:\Users\delva\.gemini\antigravity\brain\ce580ca4-cc37-4963-ba82-c49251293810\video_scene_sequence.json"
    generate_voiceovers(json_file)
