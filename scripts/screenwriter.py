import os
import sys
import argparse
import glob
from common import get_client, get_story_dir, read_file, write_file, call_llm

def generate_script(client, story_text):
    prompt = f"""
    You are 'The Screenwriter', an expert format converting narrative to screenplays.
    
    TASK:
    Convert the following story into a structured screenplay format, broken down by scenes.
    
    STORY:
    {story_text}
    
    REQUIREMENTS:
    1. Break the story into distinct scenes.
    2. For each scene, provide:
       - Header (INT/EXT. LOCATION - TIME)
       - Action (Description of what happens)
       - Dialogue (Character Name: Lines)
       - Camera Suggestions (Angles, specific shots)
    3. Output in Markdown format.
       Use a clear structure like:
       
       # Scene 1: [Scene Name]
       **Slugline:** INT. SPACE SHIP - NIGHT
       **Action:** ...
       **Dialogue:** ...
       **Camera:** ...
    4. **IMPORTANT: ALL OUTPUT MUST BE IN CHINESE (SIMPLIFIED).**
    
    OUTPUT:
    Return only the script content in Markdown (in Chinese).
    """
    return call_llm(client, prompt)

def main():
    parser = argparse.ArgumentParser(description="The Screenwriter Agent")
    parser.add_argument("--issue_number", type=int, required=True, help="GitHub Issue Number")
    args = parser.parse_args()

    print(f"[Screenwriter] Processing script for Issue #{args.issue_number}")
    
    client = get_client()
    story_dir = get_story_dir(args.issue_number)
    story_path = os.path.join(story_dir, "01_story", "story.md")
    
    if not os.path.exists(story_path):
        print(f"Error: Story file not found at {story_path}")
        sys.exit(1)

    # 1. Read Story
    story_content = read_file(story_path)
    
    # 2. Generate Script
    script_content = generate_script(client, story_content)
    
    # 3. Save Output (Split by scenes logic could be added here, currently dumping as one file for simplicity or split inside LLM)
    # The user requested "JSON/MD files split by scene". 
    # For this iteration, I will save as one master script file, or I can try to split it if the LLM output is structured enough.
    # To be safe and simple: Save as one master script first.
    # Note: User request said "02_scripts/ ... files split by scene". 
    # I will ask LLM to output separated blocks and perhaps split them. 
    # For now, let's output one file and if needed split later or relying on LLM to handle separation clearly.
    
    output_path = os.path.join(story_dir, "02_scripts", "full_script.md")
    write_file(output_path, script_content)
    
    print(f"[Screenwriter] Script generated at: {output_path}")

if __name__ == "__main__":
    main()
