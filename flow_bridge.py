import json
import sys
import os

# Try to import pyperclip (for clipboard support)
try:
    import pyperclip
except ImportError:
    print("Error: 'pyperclip' module is required.")
    print("Install it via: pip install pyperclip")
    sys.exit(1)

# Color codes (Galactic Theme)
CYAN = '\033[96m'
GREEN = '\033[92m'
MAGENTA = '\033[95m'
YELLOW = '\033[93m'
RESET = '\033[0m'

def load_sequence(file_path):
    with open(file_path, 'r') as f:
        return json.load(f)

def run_bridge(json_path):
    data = load_sequence(json_path)
    sequence = data.get('sequence', [])
    
    print(f"\n{CYAN}=== GALACTIC COMMAND: FLOW BRIDGE v4.0 ==={RESET}")
    print("Select output mode:")
    print("1. Image Generation Prompts")
    print(f"{MAGENTA}2. Video Production Prompts (Motion + Transition + Audio){RESET}")
    
    mode = input(f"\n{GREEN}Enter 1 or 2: {RESET}")
    
    if mode == '1':
        label = "IMAGE PROMPT"
    elif mode == '2':
        label = "VIDEO PROD PROMPT"
    else:
        print("Invalid selection.")
        return

    print(f"\n{CYAN}>>> ENGAGING LINK. Press ENTER to copy next prompt.{RESET}\n")

    for i, scene in enumerate(sequence):
        prompt = ""
        
        if mode == '1':
            prompts = scene.get('prompts', {})
            prompt = prompts.get('text_to_image', "No prompt found.")
        elif mode == '2':
            # Gather all video production elements
            prompts = scene.get('prompts', {})
            layers = scene.get('audio_layers', {})
            
            motion = prompts.get('image_to_video', "N/A")
            transition = prompts.get('frames_to_video_transition', "N/A")
            
            sfx = layers.get('sfx', '')
            amb = layers.get('ambience', '')
            audio = f"{sfx} {amb}".strip()
            if not audio:
                audio = "N/A"

            # SKIP Transition logic if it's the start
            if transition == "START_OF_VIDEO":
                transition = "STARTS FROM BLACK / N/A"

            prompt = (
                f"[MOTION]\n{motion}\n\n"
                f"[TRANSITION]\n{transition}\n\n"
                f"[AUDIO]\n{audio}"
            )

        # Copy to clipboard
        pyperclip.copy(prompt)
        
        print(f"Scene {i+1} [{label}]: {GREEN}COPIED!{RESET}")
        
        # Determine preview length based on mode
        if mode == '2':
             # Show a bit more structure for the complex prompt
            print(f"{YELLOW}--- Content ---{RESET}")
            lines = prompt.split('\n')
            # Show the headers and first line of content for each section
            for line in lines:
                if line.startswith('[') or (len(line) > 0 and len(line) < 60):
                    print(line)
        else:
            print(f"Content: {prompt[:60]}...")
        
        if i < len(sequence) - 1:
            input(f"Press ENTER for Scene {i+2}...")
        else:
            print("\nSequence Complete.")

if __name__ == "__main__":
    # Path to your JSON file
    json_file = r"C:\Users\delva\.gemini\antigravity\brain\ce580ca4-cc37-4963-ba82-c49251293810\video_scene_sequence.json"
    
    if not os.path.exists(json_file):
        print(f"Error: JSON file not found at {json_file}")
        sys.exit(1)
        
    run_bridge(json_file)
