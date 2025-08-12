# ChatGPT CLI with User Profile Learning

An intelligent command-line interface for ChatGPT that learns from your chat history to provide personalized responses.

## Features

🧠 **Intelligent User Profiling**: Automatically extracts and learns from your chat history including:
- Personal information and preferences
- Communication style patterns
- Technical skills and interests
- Common topics and discussion themes

💬 **Persistent Chat History**: All conversations are saved with timestamps for context building

🎯 **Personalized Responses**: Uses learned profile data to provide more relevant and personalized assistance

📝 **Clean Interface**: Simple terminal-based chat interface with multiline input support

## Installation

1. Clone this repository:
```bash
git clone https://github.com/YOUR_USERNAME/chatgpt-cli-repo.git
cd chatgpt-cli-repo
```

2. Install required dependencies:
```bash
pip install openai
```

3. Set up your OpenAI API key:
```bash
export OPENAI_API_KEY="your-api-key-here"
```

## Usage

Run the CLI:
```bash
python chatgpt_cli.py
```

### Chat Interface
- Type your message and press Enter twice to send
- Press Enter with no text to exit
- All conversations are automatically saved to `chat_history/` folder
- The system learns from your previous 3 most recent chat sessions

## How It Works

### User Profile Extraction
The system analyzes your chat history and extracts key information in these categories:

1. **Personal Information** (Highest Priority)
   - Name and preferred names/nicknames
   - Time zone or location mentions
   - Role or occupation
   - Native language preferences

2. **Interests and Preferences** (High Priority)
   - Personal interests and hobbies
   - Professional interests
   - Learning goals and aspirations
   - Preferred tools and technologies

3. **Communication Style** (High Priority)
   - Writing style (formal/casual)
   - Preferred response length
   - Language patterns
   - Question-asking patterns

4. **Common Topics** (Medium Priority)
   - Frequently discussed subjects
   - Recurring questions or concerns
   - Project themes

5. **Technical Skills** (Medium Priority)
   - Programming languages known
   - Tools and frameworks used
   - Experience level indicators

### Privacy & Data Handling
- All chat history is stored locally in the `chat_history/` folder
- Only the most recent 3 chat sessions are analyzed for profile building
- Profile data is used only to enhance your chat experience
- No data is sent anywhere except to OpenAI's API for chat functionality

## File Structure
```
chatgpt-cli-repo/
├── chatgpt_cli.py          # Main CLI application
├── README.md               # This file
└── chat_history/           # Created automatically
    ├── chat_YYYYMMDD_HHMMSS.txt  # Individual chat sessions
    └── ...
```

## Configuration

The system uses GPT-3.5-turbo by default. You can modify the model in the code:

```python
model="gpt-3.5-turbo"  # Change to "gpt-4" or other models
```

## Requirements

- Python 3.6+
- OpenAI Python library (`pip install openai`)
- Valid OpenAI API key

## License

This project is open source and available under the [MIT License](LICENSE).

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

## Troubleshooting

**API Key Issues**: Make sure your `OPENAI_API_KEY` environment variable is set correctly.

**Permission Errors**: Ensure the script has write permissions for creating the `chat_history` folder.

**JSON Parsing Errors**: The profile extraction might occasionally fail if the AI response format is unexpected. The system gracefully handles these errors and continues functioning.
