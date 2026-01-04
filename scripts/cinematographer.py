import os
import sys
import argparse
from common import get_client, get_story_dir, read_file, write_file, call_llm

def generate_scene_prompts(client, script_text, character_sheets_text):
    prompt = f"""
    You are 'The Cinematographer', a visual director agent.
    
    TASK:
    Generate specific image generation prompts for every scene in the script, using the allocated Character Sheets as reference.
    
    INPUTS:
    1. SCRIPT:
    {script_text}
    
    2. CHARACTER SHEETS:
    {character_sheets_text}
    
    REQUIREMENTS:
    1. For each scene in the script, create a high-quality image prompt.
    2. Incorporate specific character visual details from the Character Sheets (e.g., "Use Character A's design: [description]").
    3. Specify camera angles, lighting, and mood (Cinematic, Wide Shot, adjust to scene context).
    4. Target text-to-image models like Nano Banana Pro / Veo3.1.
    5. **IMPORTANT: The "Prompt" content itself can be in English (for better image gen model understanding) OR Chinese, but the Notes/Scene headers should be Chinese. If the model accepts English best, keep prompts English. If it understands Chinese, use Chinese. DEFAULT TO CHINESE for general descriptions.**
    
    OUTPUT:
    Return a Markdown list of prompts.
    Format:
    ## Scene [Number]
    **Prompt:** [The full prompt]
    **Notes:** [Any composition notes]
    """
    return call_llm(client, prompt)

def main():
    parser = argparse.ArgumentParser(description="The Cinematographer Agent")
    parser.add_argument("--issue_number", type=int, required=True, help="GitHub Issue Number")
    args = parser.parse_args()

    print(f"[Cinematographer] Creating prompts for Issue #{args.issue_number}")
    
    client = get_client()
    story_dir = get_story_dir(args.issue_number)
    
    script_path = os.path.join(story_dir, "02_scripts", "full_script.md")
    char_sheet_path = os.path.join(story_dir, "03_character_sheets", "characters.md")
    
    if not os.path.exists(script_path) or not os.path.exists(char_sheet_path):
        print(f"Error: Missing input files. Script: {os.path.exists(script_path)}, CharSheets: {os.path.exists(char_sheet_path)}")
        sys.exit(1)

    # 1. Read Inputs
    script_content = read_file(script_path)
    char_sheet_content = read_file(char_sheet_path)
    
    # 2. Generate Scene Prompts
    prompts_content = generate_scene_prompts(client, script_content, char_sheet_content)
    
    # 3. Save Output
    output_path = os.path.join(story_dir, "04_scene_images", "scene_prompts.md")
    write_file(output_path, prompts_content)
    
    print(f"[Cinematographer] Scene prompts generated at: {output_path}")

if __name__ == "__main__":
    main()
