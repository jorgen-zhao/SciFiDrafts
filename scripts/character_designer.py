import os
import sys
import argparse
from common import get_client, get_story_dir, read_file, write_file, call_llm

def generate_character_sheets(client, story_text):
    prompt = f"""
    You are 'The Character Designer', a concept artist agent.
    
    TASK:
    Analyze the story and generate detailed character design prompts for the main characters.
    
    STORY:
    {story_text}
    
    REQUIREMENTS:
    1. Identify key characters.
    2. For each character, produce a "Character Sheet" description suitable for an image generator (like Midjourney/DALL-E).
    3. Include details on:
       - Face (Features, expression)
       - Costume (Clothing, accessories, colors)
       - 3 Views (Front, Side, Back - mention this in the prompt to generate a character sheet style image)
    4. **IMPORTANT: ALL OUTPUT MUST BE IN CHINESE (SIMPLIFIED).**
    
    OUTPUT:
    Return a Markdown list of characters in Chinese.
    Format:
    ## Character: [Name]
    **Visual Prompt:** [The specific prompt string to generate the image]
    **Description:** [Brief explanation of design choices]
    """
    return call_llm(client, prompt)

def main():
    parser = argparse.ArgumentParser(description="The Character Designer Agent")
    parser.add_argument("--issue_number", type=int, required=True, help="GitHub Issue Number")
    args = parser.parse_args()

    print(f"[Character Designer] Designing characters for Issue #{args.issue_number}")
    
    client = get_client()
    story_dir = get_story_dir(args.issue_number)
    story_path = os.path.join(story_dir, "01_story", "story.md")
    
    if not os.path.exists(story_path):
        print(f"Error: Story file not found at {story_path}")
        sys.exit(1)

    # 1. Read Story
    story_content = read_file(story_path)
    
    # 2. Generate Character Sheets
    sheets_content = generate_character_sheets(client, story_content)
    
    # 3. Save Output
    output_path = os.path.join(story_dir, "03_character_sheets", "characters.md")
    write_file(output_path, sheets_content)
    
    print(f"[Character Designer] Character sheets generated at: {output_path}")

if __name__ == "__main__":
    main()
