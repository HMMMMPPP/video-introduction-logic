import json
import sys

# Color codes for terminal output (The "Galactic Command" aesthetic in CLI)
CYAN = '\033[96m'
BLUE = '\033[94m'
GREEN = '\033[92m'
RED = '\033[91m'
BOLD = '\033[1m'
RESET = '\033[0m'

def load_sequence(file_path):
    try:
        with open(file_path, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"{RED}Error: Sequence file not found at {file_path}{RESET}")
        sys.exit(1)

def render_manifesto(data):
    """Renders the JSON into a readable Director's Manifesto."""
    meta = data.get('meta_data', {})
    
    print(f"\n{BLUE}{'='*60}{RESET}")
    print(f"{CYAN}{BOLD}   GALACTIC COMMAND: PRODUCTION MANIFESTO {RESET}")
    print(f"{BLUE}{'='*60}{RESET}\n")
    
    print(f"{BOLD}PROJECT:{RESET} {meta.get('project_name')}")
    print(f"{BOLD}MODEL:{RESET}   {meta.get('target_model')}")
    print(f"{BOLD}TOTAL:{RESET}   {meta.get('total_duration')}")
    print(f"\n{BLUE}{'-'*60}{RESET}\n")
    
    for scene in data.get('sequence', []):
        sid = scene.get('id')
        dur = scene.get('duration')
        nar = scene.get('narrative')
        vis = scene.get('visuals', {})
        aud = scene.get('audio_layers', {})
        prm = scene.get('prompts', {})
        
        print(f"{CYAN}🎬 SCENE {sid}  [{dur}s]{RESET}")
        print(f"{BOLD}NARRATIVE:{RESET} {nar}")
        
        print(f"\n   {GREEN}👁️  VISUAL DIRECTIVES:{RESET}")
        print(f"   • Subject: {vis.get('subject')}")
        print(f"   • Action:  {vis.get('action')}")
        print(f"   • Camera:  {vis.get('camera_movement')}")
        print(f"   • Light:   {vis.get('lighting')}")
        
        print(f"\n   {RED}🔊 AUDIO LAYERS:{RESET}")
        print(f"   • SFX:     {aud.get('sfx')}")
        print(f"   • Amb:     {aud.get('ambience')}")
        print(f"   • VO:      \"{aud.get('voiceover')}\"")
        
        print(f"\n   {BLUE}🤖 AI PROMPTS:{RESET}")
        print(f"   • {BOLD}IMG:{RESET} {prm.get('text_to_image')}")
        print(f"   • {BOLD}VEO:{RESET} {prm.get('image_to_video')}")
        
        print(f"\n{BLUE}{'-'*60}{RESET}\n")

    print(f"{CYAN}✨ END OF LINE.{RESET}\n")

if __name__ == "__main__":
    # Point this to the JSON file location
    # In a real scenario, this would be an argument
    json_path = r"C:\Users\delva\.gemini\antigravity\brain\ce580ca4-cc37-4963-ba82-c49251293810\video_scene_sequence.json"
    
    scene_data = load_sequence(json_path)
    render_manifesto(scene_data)
