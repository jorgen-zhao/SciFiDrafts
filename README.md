# Sci-Fi Drafts Automation

An AI-powered workflow to transform raw sci-fi story ideas into fully structured creative assets, managed entirely through GitHub Issues and Actions.

## Introduction
This repository hosts a pipeline of 4 specialized AI Agents designed to automate the pre-production phase of sci-fi storytelling. By submitting a simple background draft as a GitHub Issue, the system automatically expands it into a comprehensive project bible containing stories, scripts, character designs, and visual prompts for generative video tools (Nano Banana Pro / Veo3.1).

### The Agents
1.  **The Novelist (Story Agent)**: Expands a brief background into a full narrative arc.
2.  **The Screenwriter (Script Agent)**: Converts the narrative into a formatted screenplay (Scenes, Dialogue, Action).
3.  **The Character Designer (Concept Agent)**: Generates detailed visual descriptions for characters (Face, Costume, 3-View).
4.  **The Cinematographer (Prompter Agent)**: Creates specific prompt directives for image/video generation models based on the script and character designs.

## Repository Structure

```text
SciFiDrafts/
├── .github/
│   ├── workflows/
│   │   └── scifi-draft-pipeline.yml  # The automation pipeline definition
│   └── STYLE_GUIDE.md               # Guidelines for article generation (Legacy)
├── scripts/
│   ├── finalist.py                  # (New) Story expansion agent
│   ├── screenwriter.py              # (New) Script formatting agent
│   ├── character_designer.py        # (New) Character visual agent
│   ├── cinematographer.py           # (New) Scene prompting agent
│   ├── common.py                    # Shared utilities
│   └── requirements.txt             # Python dependencies
└── project_data/                    # Output directory for generated drafts
    └── story_{issue_number}/
        ├── 01_story/                # Full story markdown
        ├── 02_scripts/              # Screenplay scenes
        ├── 03_character_sheets/     # Character design prompts
        └── 04_scene_images/         # Video generation prompts
```

## Operation Steps

### 1. Setup
Ensure the following Secrets are configured in your GitHub Repository settings:
- `ZHIPUAI_API_KEY`: Your Zhipu AI API key for LLM access.
- `ACCESS_TOKEN` (Optional): If strictly required for specific GitHub API calls, though standard `GITHUB_TOKEN` is often sufficient.

### 2. Triggering the Workflow
1.  Go to the **Issues** tab in this repository.
2.  Click **New Issue**.
3.  Write your story idea or background context in the **Description** (Body) field.
4.  **Important**: Apply the label `scifi-draft` to the issue.
5.  Submit the issue.

### 3. Execution & Output
- The GitHub Action `Sci-Fi Draft Pipeline` will automatically start.
- It executes the agents sequentially:
    1.  Novelist generates the story.
    2.  Screenwriter formats the script (requires Story).
    3.  Character Designer creates sheets (requires Story).
    4.  Cinematographer generates prompts (requires Script + Sheets).
- **Result**: Once complete, a new **Pull Request** will be automatically created.
- The PR will contain all the generated files organized in `project_data/story_{issue_number}/`. You can review, edit, and merge them into the repository.
