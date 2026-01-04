import os
import sys
import argparse
from common import get_client, get_story_dir, write_file, call_llm

def generate_story(client, background_text):
    prompt = f"""
    You are 'The Novelist', a creative AI writing assistant specializing in Sci-Fi.
    
    TASK:
    Expand the following background/synopsis into a full, engaging science fiction story.
    
    BACKGROUND:
    {background_text}
    
    REQUIREMENTS:
    1. Create a compelling narrative arc with clear beginning, middle, and end.
    2. Develop interesting characters and setting.
    3. Maintain a consistent tone appropriate for the sub-genre (e.g., Cyberpunk, Space Opera).
    4. Output the result in Markdown format.
    5. **IMPORTANT: ALL OUTPUT MUST BE IN CHINESE (SIMPLIFIED).**
    
    OUTPUT:
    Return only the story content in Markdown (in Chinese).
    """
    return call_llm(client, prompt)

def main():
    parser = argparse.ArgumentParser(description="The Novelist Agent")
    parser.add_argument("--issue_number", type=int, required=True, help="GitHub Issue Number")
    parser.add_argument("--background", type=str, required=True, help="Background story text")
    args = parser.parse_args()

    print(f"[Novelist] Processing story for Issue #{args.issue_number}")
    
    client = get_client()
    
    # 1. Generate Story
    story_content = generate_story(client, args.background)
    
    # 2. Save Output
    story_dir = get_story_dir(args.issue_number)
    output_path = os.path.join(story_dir, "01_story", "story.md")
    write_file(output_path, story_content)
    
    print(f"[Novelist] Story generated at: {output_path}")

if __name__ == "__main__":
    main()
